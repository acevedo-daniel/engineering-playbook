#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
check="$PWD/.agents/skills/apply-playbook/scripts/check_local_docs.py"
fixture=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/local-docs-check.XXXXXX")
trap 'rm -rf "$fixture"' EXIT
: > "$fixture/gitconfig"
export GIT_CONFIG_GLOBAL="$fixture/gitconfig"
export GIT_CONFIG_NOSYSTEM=1
git init -q "$fixture/repo"
repo="$fixture/repo"
printf 'local-docs/\n' > "$repo/.gitignore"
mkdir -p "$repo/local-docs/"{execution,issues,keep,tmp/old}
printf 'stray\n' > "$repo/local-docs/stray.txt"
printf 'private\n' > "$repo/local-docs/keep/data.csv"
printf 'old\n' > "$repo/local-docs/tmp/old/file.txt"
touch -d '10 days ago' "$repo/local-docs/tmp/old/file.txt" "$repo/local-docs/tmp/old"
printf 'fresh\n' > "$repo/local-docs/tmp/new.txt"
printf '%s\n' '- **Plan status:** complete' > "$repo/local-docs/execution/invalid.md"
expect_exit() {
  local expected="$1"
  shift
  local actual=0
  "$@" > "$fixture/output.txt" || actual=$?
  cat "$fixture/output.txt"
  test "$actual" -eq "$expected"
}
expect_exit 1 python "$check" "$repo"
grep -F 'FINDING local-docs/stray.txt:' "$fixture/output.txt"
grep -F 'FINDING local-docs/execution/invalid.md: invalid Plan status' "$fixture/output.txt"
test -f "$repo/local-docs/tmp/old/file.txt"
expect_exit 1 python "$check" "$repo" --fix
test ! -e "$repo/local-docs/tmp/old"
test -f "$repo/local-docs/stray.txt"
test -f "$repo/local-docs/keep/data.csv"
test -f "$repo/local-docs/tmp/new.txt"
git init -q "$fixture/not-ignored"
mkdir -p "$fixture/not-ignored/local-docs/tmp"
printf 'old\n' > "$fixture/not-ignored/local-docs/tmp/old.txt"
touch -d '10 days ago' "$fixture/not-ignored/local-docs/tmp/old.txt"
expect_exit 2 python "$check" "$fixture/not-ignored" --fix
test -f "$fixture/not-ignored/local-docs/tmp/old.txt"
expect_exit 2 python "$check" "$fixture/not-ignored" --fix --plan-path local-docs/execution/first.md
test -f "$fixture/not-ignored/local-docs/tmp/old.txt"
git init -q "$fixture/empty"
expect_exit 0 python "$check" "$fixture/empty"
expect_exit 2 python "$check" "$fixture/empty" --plan-path local-docs/execution/first.md
expect_exit 2 python "$check" "$fixture/empty" --fix --plan-path local-docs/execution/first.md
test ! -e "$fixture/empty/local-docs"
printf 'local-docs/\n' > "$fixture/empty/.gitignore"
git -C "$fixture/empty" add .gitignore
git -C "$fixture/empty" -c user.name=ci -c user.email=ci@example.invalid commit -qm gitignore
expect_exit 0 python "$check" "$fixture/empty" --plan-path local-docs/execution/first.md
expect_exit 2 python "$check" "$fixture/empty" --fix --plan-path local-docs/execution/first.md
test ! -e "$fixture/empty/local-docs"
mkdir -p "$fixture/empty/local-docs/execution"
printf '%s\n' '- **Plan status:** draft' > "$fixture/empty/local-docs/execution/first.md"
test -z "$(git -C "$fixture/empty" status --short --untracked-files=all)"
git init -q "$fixture/tracked"
printf 'local-docs/\n' > "$fixture/tracked/.gitignore"
mkdir -p "$fixture/tracked/local-docs/execution"
printf '%s\n' '- **Plan status:** draft' > "$fixture/tracked/local-docs/execution/tracked.md"
git -C "$fixture/tracked" add .gitignore
git -C "$fixture/tracked" add -f local-docs/execution/tracked.md
git -C "$fixture/tracked" -c user.name=ci -c user.email=ci@example.invalid commit -qm tracked
expect_exit 2 python "$check" "$fixture/tracked" --plan-path local-docs/execution/tracked.md
grep -F 'tracked by Git' "$fixture/output.txt"
expect_exit 2 python "$check" "$fixture/tracked" --fix --plan-path local-docs/execution/tracked.md
git init -q "$fixture/exception"
printf '%s\n' 'local-docs/**' '!local-docs/execution/' '!local-docs/execution/unignored.md' > "$fixture/exception/.gitignore"
expect_exit 0 python "$check" "$fixture/exception" --plan-path local-docs/execution/other.md
expect_exit 2 python "$check" "$fixture/exception" --plan-path local-docs/execution/unignored.md
expect_exit 2 python "$check" "$fixture/exception" --fix --plan-path local-docs/execution/unignored.md
git init -q --bare "$fixture/not-worktree"
expect_exit 2 python "$check" "$fixture/not-worktree" --fix

# Control GitHub results at the process boundary; never query real PRs or issues.
mkdir -p "$fixture/bin"
cat > "$fixture/bin/fake_gh.py" <<'PY'
import json
import sys

args = sys.argv[1:]
if args[:3] == ["pr", "view", "1"]:
    print(json.dumps({"number": 1, "state": "MERGED", "url": "https://github.com/acme/app/pull/1",
                      "headRefName": "merged-branch", "headRefOid": "a" * 40, "baseRefName": "main"}))
elif args[:3] == ["issue", "view", "5"]:
    print(json.dumps({"number": 5, "url": "https://github.com/acme/app/issues/5",
                      "title": "Posted draft", "body": "Posted body", "projectItems": []}))
else:
    sys.exit(1)
PY
printf '%s\n' '#!/bin/sh' 'exec python "$(dirname "$0")/fake_gh.py" "$@"' > "$fixture/bin/gh"
chmod +x "$fixture/bin/gh"
if [ "${OS:-}" = Windows_NT ]; then
  printf '%s\r\n' '@python "%~dp0fake_gh.py" %*' > "$fixture/bin/gh.cmd"
fi
export PATH="$fixture/bin:$PATH"
head_sha=$(printf 'a%.0s' $(seq 40))
plan() {
  printf '%s\n' '- **Plan status:** done' '## Deliveries' \
    '| Delivery | Branch | PR title | Tasks | PR identity |' '| --- | --- | --- | --- | --- |' \
    "| 1 | \`merged-branch\` | title | 1 | acme/app#$2@$head_sha -> main |" > "$repo/local-docs/execution/$1.md"
}
plan merged 1
plan pending 1
printf '%s\n' '| 2 | pending-other | title | 2 | |' >> "$repo/local-docs/execution/pending.md"
plan failed 3
printf '%s\n' '<!-- title: Posted draft -->' 'Posted body' > "$repo/local-docs/issues/posted.md"
digest=$(python "$check" --draft-digest "$repo/local-docs/issues/posted.md" | tr -d '\r')
printf '%s\n' '<!-- title: Posted draft -->' "<!-- issue: acme/app#5 sha256=$digest tracker=none -->" \
  'Posted body' > "$repo/local-docs/issues/posted.md"
printf '%s\n' '<!-- title: Posted draft -->' 'New work that reuses an old title' > "$repo/local-docs/issues/unposted.md"
printf 'invalid\n' > "$repo/local-docs/execution/body.txt"
mkdir -p "$repo/local-docs/tmp/recent-child"
printf 'fresh\n' > "$repo/local-docs/tmp/recent-child/new.txt"
touch -d '10 days ago' "$repo/local-docs/tmp/recent-child"
if [ "${OS:-}" = Windows_NT ]; then
  python - "$repo/local-docs/tmp/private-link" "$repo/local-docs/keep" <<'PY'
import subprocess
import sys
from pathlib import Path

command = subprocess.list2cmdline(["mklink", "/J", *(str(Path(p).resolve()) for p in sys.argv[1:])])
subprocess.run(command, shell=True, check=True)
PY
else
  ln -s "$repo/local-docs/keep" "$repo/local-docs/tmp/private-link"
fi
expect_exit 1 python "$check" "$repo" --fix
grep -F 'UNVERIFIED local-docs/execution/failed.md:' "$fixture/output.txt"
grep -F 'UNVERIFIED local-docs/execution/pending.md: no recorded PR identity for delivery 2' "$fixture/output.txt"
test ! -e "$repo/local-docs/execution/merged.md"
test ! -e "$repo/local-docs/issues/posted.md"
test -f "$repo/local-docs/execution/pending.md"
test -f "$repo/local-docs/execution/failed.md"
test -f "$repo/local-docs/issues/unposted.md"
test -f "$repo/local-docs/execution/body.txt"
test -f "$repo/local-docs/tmp/recent-child/new.txt"
test -d "$repo/local-docs/tmp/private-link"
test -f "$repo/local-docs/keep/data.csv"
