#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
runner_temp=${RUNNER_TEMP:-${TMPDIR:-/tmp}}
if command -v cygpath > /dev/null; then runner_temp=$(cygpath -u "$runner_temp"); fi

# Without arguments, run the independent parts at the same time, each in its own fixture.
if [ "$#" -eq 0 ]; then
  logs=$(mktemp -d "$runner_temp/sync-skills-logs.XXXXXX")
  trap 'rm -rf "$logs"' EXIT
  names=()
  pids=()
  for part in install update invalid; do
    for first_runner in bash pwsh; do
      bash scripts/tests/test_sync_skills.sh "$part" "$first_runner" > "$logs/$part-$first_runner" 2>&1 &
      pids+=("$!")
      names+=("$part-$first_runner")
    done
  done
  status=0
  for index in "${!pids[@]}"; do
    if wait "${pids[$index]}"; then
      echo "ok: ${names[$index]}"
    else
      status=1
      echo "FAILED: ${names[$index]}"
      cat "$logs/${names[$index]}"
    fi
  done
  exit "$status"
fi
case "$#:$1:${2:-}" in
  2:install:bash | 2:install:pwsh | 2:update:bash | 2:update:pwsh | 2:invalid:bash | 2:invalid:pwsh) ;;
  *)
    echo 'Usage: test_sync_skills.sh [install|update|invalid bash|pwsh]' >&2
    exit 2
    ;;
esac
part=$1
first_runner=$2

fixture=$(mktemp -d "$runner_temp/sync-skills.XXXXXX")
trap 'rm -rf "$fixture"' EXIT
# pwsh is a native Windows program there: hand it Windows paths.
native() {
  if command -v cygpath > /dev/null; then cygpath -w "$1"; else printf '%s\n' "$1"; fi
}
playbook="$fixture/playbook"
mkdir -p "$playbook"
cp -R scripts .agents LICENSE "$playbook/"
printf 'tracked\n' > "$playbook/.agents/skills/write-tests/.tracked-dotfile"
git -C "$playbook" init -q -b main
git -C "$playbook" config core.autocrlf false
git -C "$playbook" add -A
git -C "$playbook" -c user.name=ci -c user.email=ci@example.invalid commit -qm fixture
version=$(git -C "$playbook" rev-parse --short HEAD)
# Ignored source files must never reach an installation or the manifest.
printf '.env\ncache/\n/.agents/skills/fake-ignored-skill/\n' >> "$playbook/.git/info/exclude"
printf 'SECRET=dummy\n' > "$playbook/.agents/skills/write-tests/.env"
mkdir -p "$playbook/.agents/skills/write-tests/nested/cache" "$playbook/.agents/skills/fake-ignored-skill"
printf 'ignored\n' > "$playbook/.agents/skills/write-tests/nested/cache/data.txt"
printf -- '---\nname: fake-ignored-skill\n---\n' > "$playbook/.agents/skills/fake-ignored-skill/SKILL.md"
test -z "$(git -C "$playbook" status --porcelain --untracked-files=all)"
# Each runner stages under this directory and must remove only its own staging directory.
stage="$fixture/tmp"
mkdir -p "$stage"
printf 'keep\n' > "$stage/keep"
sync() {
  local status=0
  TMPDIR="$stage" TEMP=$(native "$stage") TMP=$(native "$stage") run_sync "$@" || status=$?
  if [ "$(ls -A "$stage")" != keep ]; then
    ls -A "$stage"
    echo "sync left staging files behind: $*"
    exit 1
  fi
  return "$status"
}
run_sync() {
  local runner=$1 home=$2 mode=$3
  if [ "$runner" = bash ]; then
    case $mode in
      machine) HOME="$home" bash "$playbook/scripts/sync-skills.sh" ;;
      allow) HOME="$home" bash "$playbook/scripts/sync-skills.sh" --allow-branch ;;
      project) HOME="$home" bash "$playbook/scripts/sync-skills.sh" --project "$4" ;;
    esac
  else
    local script project=''
    script=$(native "$playbook/scripts/sync-skills.ps1")
    if [ "$mode" = project ]; then project=$(native "$4"); fi
    # Assert the exception message independently of terminal line wrapping.
    HOME=$(native "$home") PLAYBOOK_TEST_SYNC_SCRIPT="$script" \
      PLAYBOOK_TEST_SYNC_MODE="$mode" PLAYBOOK_TEST_SYNC_PROJECT="$project" \
      pwsh -NoProfile -NonInteractive -Command '
        try {
          switch ($env:PLAYBOOK_TEST_SYNC_MODE) {
            machine { & $env:PLAYBOOK_TEST_SYNC_SCRIPT }
            allow { & $env:PLAYBOOK_TEST_SYNC_SCRIPT -AllowBranch }
            project { & $env:PLAYBOOK_TEST_SYNC_SCRIPT -Project $env:PLAYBOOK_TEST_SYNC_PROJECT }
          }
        } catch {
          [Console]::Error.WriteLine($_.Exception.Message)
          exit 1
        }
      '
  fi
}
expect_fail() {
  if "$@" > "$fixture/output.txt" 2>&1; then
    cat "$fixture/output.txt"
    echo "expected failure: $*"
    return 1
  fi
}
# Compare installations with the committed tree, obtained apart from the runners.
expected="$fixture/expected"
expected_tree() {
  rm -rf "$expected"
  mkdir -p "$expected"
  git -C "$playbook" archive --format=tar HEAD -- .agents/skills LICENSE | tar -xf - -C "$expected"
}
shipped() {
  git -C "$playbook" ls-tree -d --name-only HEAD:.agents/skills
}
expected_manifest() {
  {
    printf 'PLAYBOOK_LICENSE\t%s\n' "$(sha256sum < "$expected/LICENSE" | cut -c1-64)"
  for skill in $(shipped); do
    digest=$(cd "$expected/.agents/skills/$skill" && find . -type f -print0 | LC_ALL=C sort -z |
      xargs -0 sha256sum | sed 's/^\([0-9a-f]\{64\}\) [ *]/\1  /' | sha256sum | cut -c1-64)
    printf '%s\t%s\n' "$skill" "$digest"
  done
  } | LC_ALL=C sort
}
installed() {
  expected_tree
  for destination in "$1/.claude/skills" "$1/.agents/skills"; do
    for skill in $(shipped); do
      diff -r "$expected/.agents/skills/$skill" "$destination/$skill"
    done
    cmp "$expected/LICENSE" "$destination/PLAYBOOK_LICENSE"
    expected_manifest | cmp - "$destination/.playbook-sync-manifest"
    test ! -e "$destination/fake-ignored-skill"
    if [ -d "$destination/write-tests" ] && [ -e "$expected/.agents/skills/write-tests" ]; then
      test -f "$destination/write-tests/.tracked-dotfile"
      test ! -e "$destination/write-tests/.env"
      test ! -e "$destination/write-tests/nested"
    fi
  done
}
install_runners=()
if [ "$part" = install ]; then install_runners=("$first_runner"); fi
for runner in ${install_runners[@]+"${install_runners[@]}"}; do
  echo "--- $runner"
  home="$fixture/home-$runner"
  project="$fixture/project-$runner"
  stamp="$project/.agents/skills/PLAYBOOK_VERSION"
  mkdir -p "$home" "$project/.agents/skills/local-skill"
  printf 'local\n' > "$project/.agents/skills/local-skill/SKILL.md"

  sync "$runner" "$home" machine
  installed "$home"
  sync "$runner" "$home" machine
  installed "$home"
  sync "$runner" "$home" project "$project"
  installed "$project"
  test "$(cat "$stamp")" = "$version"
  test -f "$project/.agents/skills/local-skill/SKILL.md"

  git -C "$playbook" switch -qc "feat/$runner"
  printf 'previous\n' > "$stamp"
  expect_fail sync "$runner" "$home" project "$project"
  grep -F "Cannot sync into a project from feat/$runner" "$fixture/output.txt"
  test "$(cat "$stamp")" = previous
  expect_fail sync "$runner" "$home" machine
  grep -F "Cannot sync from feat/$runner" "$fixture/output.txt"
  rm -rf "$home"
  sync "$runner" "$home" allow
  installed "$home"

  git -C "$playbook" switch -q --detach
  expect_fail sync "$runner" "$home" machine
  grep -F "Cannot sync from a detached HEAD" "$fixture/output.txt"

  git -C "$playbook" switch -q main
  printf 'draft\n' > "$playbook/.agents/skills/uncommitted.md"
  expect_fail sync "$runner" "$home" machine
  grep -F "uncommitted skill or LICENSE changes" "$fixture/output.txt"
  rm "$playbook/.agents/skills/uncommitted.md"
  printf 'edit\n' >> "$playbook/LICENSE"
  expect_fail sync "$runner" "$home" machine
  grep -F "uncommitted skill or LICENSE changes" "$fixture/output.txt"
  git -C "$playbook" checkout -q -- LICENSE
  installed "$home"
done

# Local skills survive; the shared manifest lets either runner update the other's install.
base=$(git -C "$playbook" rev-parse HEAD)
commit() {
  git -C "$playbook" add -A
  git -C "$playbook" -c user.name=ci -c user.email=ci@example.invalid commit -qm "$1"
}
snapshot() {
  (cd "$1" && find . | LC_ALL=C sort && find . -type f -print0 | LC_ALL=C sort -z | xargs -0 -r sha256sum)
}
matches_source() {
  test "$(cat "$1/.agents/skills/PLAYBOOK_VERSION")" = "$(git -C "$playbook" rev-parse --short HEAD)"
  installed "$1"
  cmp "$1/.agents/skills/.playbook-sync-manifest" "$1/.claude/skills/.playbook-sync-manifest"
}
pairs=()
case "$part-$first_runner" in
  update-bash) pairs=('bash pwsh') ;;
  update-pwsh) pairs=('pwsh bash') ;;
esac
for pair in ${pairs[@]+"${pairs[@]}"}; do
  read -r first second <<< "$pair"
  echo "--- $first then $second"
  home="$fixture/home-manifest"
  project="$fixture/manifest-$first"
  agents="$project/.agents/skills"
  claude="$project/.claude/skills"
  mkdir -p "$agents/local-skill" "$claude/write-tests"
  expected_tree
  cp -R "$expected/.agents/skills/." "$agents/"
  printf 'local\n' > "$agents/local-skill/SKILL.md"
  printf 'previous\n' > "$agents/PLAYBOOK_VERSION"
  printf 'custom\n' > "$claude/write-tests/SKILL.md"

  # A custom skill in the second destination stops sync before the first changes.
  before=$(snapshot "$project")
  expect_fail sync "$first" "$home" project "$project"
  cat "$fixture/output.txt"
  grep -E '\.claude[\\/]skills[\\/]write-tests: differs from the playbook' "$fixture/output.txt"
  test "$(snapshot "$project")" = "$before"

  # Identical copies from an earlier install are adopted.
  rm -rf "$claude/write-tests"
  sync "$first" "$home" project "$project"
  matches_source "$project"
  test "$(grep -c . "$agents/.playbook-sync-manifest")" = "$(( $(shipped | grep -c .) + 1 ))"

  # Ignored-looking content added to an installation is still a local change.
  printf 'SECRET=local\n' > "$claude/write-tests/.env"
  before=$(snapshot "$project")
  expect_fail sync "$second" "$home" project "$project"
  grep -E '\.claude[\\/]skills[\\/]write-tests: has local changes' "$fixture/output.txt"
  test "$(snapshot "$project")" = "$before"
  rm "$claude/write-tests/.env"

  # Each runner updates the other's recorded install, including added and deleted files.
  printf 'update\n' >> "$playbook/.agents/skills/write-tests/SKILL.md"
  printf 'added\n' > "$playbook/.agents/skills/write-tests/added.md"
  commit update
  sync "$second" "$home" project "$project"
  matches_source "$project"
  rm "$playbook/.agents/skills/write-tests/added.md"
  commit delete
  sync "$first" "$home" project "$project"
  matches_source "$project"
  test ! -e "$claude/write-tests/added.md"

  # A changed playbook LICENSE replaces the unchanged recorded copies.
  printf 'license update\n' >> "$playbook/LICENSE"
  commit license-update
  sync "$second" "$home" project "$project"
  matches_source "$project"

  # A local edit in the second destination stops sync before the first changes.
  printf 'mine\n' >> "$claude/write-tests/SKILL.md"
  before=$(snapshot "$project")
  printf 'again\n' >> "$playbook/.agents/skills/write-tests/SKILL.md"
  commit again
  expect_fail sync "$second" "$home" project "$project"
  cat "$fixture/output.txt"
  grep -E '\.claude[\\/]skills[\\/]write-tests: has local changes' "$fixture/output.txt"
  test "$(snapshot "$project")" = "$before"

  # Retiring removes the unchanged copy and keeps the edited one.
  git -C "$playbook" rm -qr .agents/skills/write-tests
  sed -i 's/^RETIRED_SKILLS=()/RETIRED_SKILLS=(write-tests)/' "$playbook/scripts/sync-skills.sh"
  sed -i "s/^\\\$RETIRED_SKILLS = @()/\\\$RETIRED_SKILLS = @('write-tests')/" "$playbook/scripts/sync-skills.ps1"
  grep -F 'RETIRED_SKILLS=(write-tests)' "$playbook/scripts/sync-skills.sh"
  grep -F "\$RETIRED_SKILLS = @('write-tests')" "$playbook/scripts/sync-skills.ps1"
  commit retire
  sync "$second" "$home" project "$project" > "$fixture/output.txt" 2>&1
  cat "$fixture/output.txt"
  grep -E '\.claude[\\/]skills[\\/]write-tests: kept retired skill' "$fixture/output.txt"
  test ! -e "$agents/write-tests"
  grep -F mine "$claude/write-tests/SKILL.md"
  if grep -F write-tests "$agents/.playbook-sync-manifest"; then exit 1; fi
  matches_source "$project"

  # A repeated sync keeps managed skills identical and unrelated skills in place.
  sync "$first" "$home" project "$project"
  matches_source "$project"
  before=$(snapshot "$project")
  sync "$second" "$home" project "$project"
  test "$(snapshot "$project")" = "$before"
  test "$(cat "$agents/local-skill/SKILL.md")" = local

  # A conflicting or non-file PLAYBOOK_LICENSE in the second destination leaves both targets unchanged.
  printf 'custom license\n' > "$claude/PLAYBOOK_LICENSE"
  printf 'sentinel\n' > "$agents/PLAYBOOK_VERSION"
  before=$(snapshot "$project")
  expect_fail sync "$first" "$home" project "$project"
  cat "$fixture/output.txt"
  grep -E '\.claude[\\/]skills[\\/]PLAYBOOK_LICENSE: has local changes since the last sync' "$fixture/output.txt"
  test "$(snapshot "$project")" = "$before"
  test "$(cat "$claude/PLAYBOOK_LICENSE")" = 'custom license'
  # Without a record, the same file is not known to be sync's own copy.
  cp "$claude/.playbook-sync-manifest" "$fixture/manifest-backup"
  sed -i '/^PLAYBOOK_LICENSE\t/d' "$claude/.playbook-sync-manifest"
  expect_fail sync "$second" "$home" project "$project"
  grep -E '\.claude[\\/]skills[\\/]PLAYBOOK_LICENSE: differs from the playbook LICENSE and was not installed by sync' "$fixture/output.txt"
  cp "$fixture/manifest-backup" "$claude/.playbook-sync-manifest"
  test "$(cat "$agents/PLAYBOOK_VERSION")" = sentinel
  test "$(cat "$agents/local-skill/SKILL.md")" = local
  cmp "$playbook/LICENSE" "$agents/PLAYBOOK_LICENSE"
  rm "$claude/PLAYBOOK_LICENSE"
  mkdir "$claude/PLAYBOOK_LICENSE"
  expect_fail sync "$second" "$home" project "$project"
  grep -E '\.claude[\\/]skills[\\/]PLAYBOOK_LICENSE: is not a regular file' "$fixture/output.txt"
  test -d "$claude/PLAYBOOK_LICENSE"
  test "$(cat "$agents/PLAYBOOK_VERSION")" = sentinel
  git -C "$playbook" reset -q --hard "$base"
done

# An unsafe or incomplete commit fails before either destination or the stamp changes.
# Entries are committed without a checkout so the source worktree stays clean.
commit_entry() {
  local mode=$1 path=$2 oid
  if [ "$mode" = 160000 ]; then
    oid=$base
  else
    oid=$(printf 'fixture\n' | git -C "$playbook" hash-object -w --stdin)
  fi
  git -C "$playbook" update-index --add --cacheinfo "$mode,$oid,$path"
  git -C "$playbook" update-index --skip-worktree "$path"
  git -C "$playbook" -c user.name=ci -c user.email=ci@example.invalid commit -qm "$path"
}
invalid_source() {
  case $1 in
    link) commit_entry 120000 .agents/skills/write-tests/link ;;
    submodule) commit_entry 160000 .agents/skills/write-tests/module ;;
    case)
      commit_entry 100644 .agents/skills/write-tests/Notes.md
      commit_entry 100644 .agents/skills/write-tests/notes.md
      ;;
    unsafe) commit_entry 100644 "$(printf '.agents/skills/write-tests/caf\303\251.md')" ;;
    skill) commit_entry 100644 .agents/skills/no-skill-file/notes.md ;;
    license)
      printf '/LICENSE\n' >> "$playbook/.git/info/exclude"
      git -C "$playbook" rm -q --cached LICENSE
      git -C "$playbook" -c user.name=ci -c user.email=ci@example.invalid commit -qm license
      ;;
  esac
}
home="$fixture/home-invalid"
invalid_runners=()
if [ "$part" = invalid ]; then invalid_runners=("$first_runner"); fi
for runner in ${invalid_runners[@]+"${invalid_runners[@]}"}; do
  echo "--- $runner invalid source"
  project="$fixture/invalid-$runner"
  sync "$runner" "$home" project "$project"
  installed "$project"
  printf 'sentinel\n' > "$project/.agents/skills/PLAYBOOK_VERSION"
  for scenario in 'link:has a link' 'submodule:has a submodule' 'case:differ only by case' \
    'unsafe:has an unsafe path' 'skill:has a skill without SKILL.md' 'license:has no regular LICENSE'; do
    invalid_source "${scenario%%:*}"
    test -z "$(git -C "$playbook" status --porcelain --untracked-files=all)"
    before=$(snapshot "$project")
    expect_fail sync "$runner" "$home" project "$project"
    if ! grep -F "${scenario#*:}" "$fixture/output.txt"; then
      cat "$fixture/output.txt"
      exit 1
    fi
    test "$(snapshot "$project")" = "$before"
    sed -i '/^\/LICENSE$/d' "$playbook/.git/info/exclude"
    git -C "$playbook" reset -q --hard "$base"
  done
  test "$(cat "$project/.agents/skills/PLAYBOOK_VERSION")" = sentinel
done
