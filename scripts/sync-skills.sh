#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: sync-skills.sh [--project <path> | --allow-branch]" >&2
  exit 1
}

project=''
allow_branch=0
if (( $# == 0 )); then
  :
elif [[ $# == 1 && $1 == --allow-branch ]]; then
  allow_branch=1
elif [[ $# == 2 && $1 == --project && -n $2 ]]; then
  project=$2
else
  usage
fi

playbook=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
source_dir="$playbook/.agents/skills"
changes=$(git -C "$playbook" status --porcelain --untracked-files=all -- .agents/skills/)
if [[ -n $changes ]]; then
  echo 'Cannot sync: the playbook has uncommitted skill changes.' >&2
  exit 1
fi
branch=$(git -C "$playbook" symbolic-ref --quiet --short HEAD || true)
if [[ $branch != main ]]; then
  ref=${branch:-a detached HEAD}
  if [[ -n $project ]]; then
    echo "Cannot sync into a project from $ref: check out main in the playbook." >&2
    exit 1
  elif (( ! allow_branch )); then
    echo "Cannot sync from $ref: check out main or pass --allow-branch." >&2
    exit 1
  fi
fi
version=$(git -C "$playbook" rev-parse --short HEAD)

# Add old playbook skill names here when retiring or renaming a skill.
RETIRED_SKILLS=()
skills=()
for skill in "$source_dir"/*; do
  [[ -d $skill ]] || continue
  skills+=("${skill##*/}")
done

if [[ -n $project ]]; then
  targets=("$project/.agents/skills" "$project/.claude/skills")
else
  targets=("${HOME:?HOME must be set}/.claude/skills" "$HOME/.agents/skills")
fi

# Resolve all targets before copying so syncing into the playbook cannot delete it.
for index in "${!targets[@]}"; do
  mkdir -p -- "${targets[$index]}"
  targets[$index]=$(cd -- "${targets[$index]}" && pwd -P)
  case "${targets[$index]}/" in
    "$source_dir/"*)
      echo "Cannot sync into the playbook skill source: ${targets[$index]}" >&2
      exit 1
      ;;
  esac
done

for target in "${targets[@]}"; do
  for name in "${skills[@]}" ${RETIRED_SKILLS[@]+"${RETIRED_SKILLS[@]}"}; do
    # Symlinks are removed themselves; rm never traverses their destinations.
    rm -rf -- "$target/$name"
  done
  for name in "${skills[@]}"; do
    cp -R -- "$source_dir/$name" "$target/$name"
  done
  echo "Synced ${#skills[@]} skills to $target"
done

if [[ -n $project ]]; then
  printf '%s\n' "$version" > "${targets[0]}/PLAYBOOK_VERSION"
fi
