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
license_source="$playbook/LICENSE"
if [[ -L $license_source || ! -f $license_source ]]; then
  echo "Cannot sync: the playbook LICENSE is missing or not a regular file: $license_source" >&2
  exit 1
fi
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
# Each target records "skill<TAB>sha256" for the skills sync installed; sync-skills.ps1 shares it.
manifest_file=.playbook-sync-manifest
name_pattern='^[A-Za-z0-9][A-Za-z0-9._-]*$'
record_pattern=$'^([A-Za-z0-9][A-Za-z0-9._-]*)\t([0123456789abcdef]{64})$'
if command -v sha256sum > /dev/null; then
  hash_command=(sha256sum)
elif command -v shasum > /dev/null; then
  hash_command=(shasum -a 256)
else
  echo 'Cannot sync: sha256sum or shasum is required.' >&2
  exit 1
fi

contains() {
  local item=$1 entry
  shift
  for entry in "$@"; do
    if [[ $entry == "$item" ]]; then
      return 0
    fi
  done
  return 1
}

# Prints why a path cannot be digested or replaced safely; prints nothing for a plain directory tree.
unsafe_reason() {
  if [[ -L $1 ]]; then
    echo 'is a link'
  elif [[ ! -d $1 ]]; then
    echo 'is not a directory'
  elif [[ -n $(find "$1" ! -type f ! -type d -print -quit) ]]; then
    echo 'contains a link or special file'
  fi
}

# Hashes the sorted "<file sha256>  ./<relative path>" lines, as sync-skills.ps1 does,
# so edited, added, and deleted files all change the digest.
tree_digest() {
  (
    cd -- "$1" || exit 1
    find . -type f -print0 | LC_ALL=C sort -z | xargs -0 -r "${hash_command[@]}" |
      sed 's/^\([0123456789abcdef]\{64\}\) [ *]/\1  /'
  ) | "${hash_command[@]}" | cut -c1-64
}

digest_of() {
  local digest
  if ! digest=$(tree_digest "$1") || [[ ! $digest =~ ^[0123456789abcdef]{64}$ ]]; then
    echo "Cannot sync: cannot read $1" >&2
    exit 1
  fi
  printf '%s\n' "$digest"
}

skills=()
source_digests=()
for skill in "$source_dir"/*; do
  [[ -d $skill ]] || continue
  name=${skill##*/}
  reason=$(unsafe_reason "$skill")
  if [[ ! $name =~ $name_pattern ]]; then
    reason='has an invalid name'
  fi
  if [[ -n $reason ]]; then
    echo "Cannot sync: the playbook skill $reason: $skill" >&2
    exit 1
  fi
  digest=$(digest_of "$skill")
  skills+=("$name")
  source_digests+=("$digest")
done
if (( ${#skills[@]} == 0 )); then
  echo 'Cannot sync: the playbook has no skills.' >&2
  exit 1
fi
for name in ${RETIRED_SKILLS[@]+"${RETIRED_SKILLS[@]}"}; do
  if [[ ! $name =~ $name_pattern ]] || contains "$name" "${skills[@]}"; then
    echo "Cannot sync: invalid retired skill name: $name" >&2
    exit 1
  fi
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

recorded_digest() {
  local i
  for i in ${recorded_names[@]+"${!recorded_names[@]}"}; do
    if [[ ${recorded_names[$i]} == "$1" ]]; then
      printf '%s\n' "${recorded_digests[$i]}"
      return 0
    fi
  done
}

# Plan every target before changing any: replace only absent or unchanged recorded copies.
problems=()
warnings=()
replacements=()
retirements=()
manifests=()
for index in "${!targets[@]}"; do
  target=${targets[$index]}
  license_dest=$target/PLAYBOOK_LICENSE
  if [[ -L $license_dest || ( -e $license_dest && ! -f $license_dest ) ]]; then
    problems+=("$license_dest: is not a regular file")
  elif [[ -f $license_dest ]] && ! cmp -s -- "$license_source" "$license_dest"; then
    problems+=("$license_dest: differs from the playbook LICENSE")
  fi
  manifest=$target/$manifest_file
  recorded_names=()
  recorded_digests=()
  if [[ -L $manifest || ( -e $manifest && ! -f $manifest ) ]]; then
    problems+=("$manifest: is not a regular file")
  elif [[ -f $manifest ]]; then
    line_number=0
    while IFS= read -r line || [[ -n $line ]]; do
      line_number=$((line_number + 1))
      if [[ ! $line =~ $record_pattern ]]; then
        problems+=("$manifest:$line_number: is not a skill<TAB>sha256 record")
      elif contains "${BASH_REMATCH[1]}" ${recorded_names[@]+"${recorded_names[@]}"}; then
        problems+=("$manifest:$line_number: repeats ${BASH_REMATCH[1]}")
      else
        recorded_names+=("${BASH_REMATCH[1]}")
        recorded_digests+=("${BASH_REMATCH[2]}")
      fi
    done < "$manifest"
  fi

  records=()
  for i in "${!skills[@]}"; do
    name=${skills[$i]}
    destination=$target/$name
    records+=("$name"$'\t'"${source_digests[$i]}")
    if [[ ! -e $destination && ! -L $destination ]]; then
      replacements+=("$index/$name")
      continue
    fi
    reason=$(unsafe_reason "$destination")
    if [[ -n $reason ]]; then
      problems+=("$destination: $reason")
      continue
    fi
    current=$(digest_of "$destination")
    recorded=$(recorded_digest "$name")
    if [[ $current == "${source_digests[$i]}" ]]; then
      continue # An identical copy, recorded or not, is adopted as is.
    elif [[ $current == "$recorded" ]]; then
      replacements+=("$index/$name")
    elif [[ -n $recorded ]]; then
      problems+=("$destination: has local changes since the last sync")
    else
      problems+=("$destination: differs from the playbook and was not installed by sync")
    fi
  done

  for name in ${RETIRED_SKILLS[@]+"${RETIRED_SKILLS[@]}"}; do
    destination=$target/$name
    [[ -e $destination || -L $destination ]] || continue
    recorded=$(recorded_digest "$name")
    if [[ -n $recorded && -z $(unsafe_reason "$destination") ]] &&
      [[ $(tree_digest "$destination") == "$recorded" ]]; then
      retirements+=("$index/$name")
    else
      warnings+=("$destination: kept retired skill with local or unrecorded content")
    fi
  done

  # Keep records of names this playbook neither ships nor retires.
  for i in ${recorded_names[@]+"${!recorded_names[@]}"}; do
    name=${recorded_names[$i]}
    if ! contains "$name" "${skills[@]}" ${RETIRED_SKILLS[@]+"${RETIRED_SKILLS[@]}"}; then
      records+=("$name"$'\t'"${recorded_digests[$i]}")
    fi
  done
  manifests[$index]=$(printf '%s\n' "${records[@]}" | LC_ALL=C sort)
done

if [[ -n $project ]]; then
  stamp=${targets[0]}/PLAYBOOK_VERSION
  if [[ -L $stamp || ( -e $stamp && ! -f $stamp ) ]]; then
    problems+=("$stamp: is not a regular file")
  fi
fi

for warning in ${warnings[@]+"${warnings[@]}"}; do
  echo "Warning: $warning" >&2
done
if (( ${#problems[@]} )); then
  {
    echo 'Cannot sync: nothing was changed because these paths need attention:'
    printf '  %s\n' "${problems[@]}"
    echo 'Move a local skill or conflicting file aside, reconcile its changes, or repair the manifest, then retry.'
  } >&2
  exit 1
fi

for index in "${!targets[@]}"; do
  target=${targets[$index]}
  for entry in ${retirements[@]+"${retirements[@]}"}; do
    if [[ ${entry%%/*} == "$index" ]]; then
      rm -rf -- "$target/${entry#*/}"
    fi
  done
  for entry in ${replacements[@]+"${replacements[@]}"}; do
    if [[ ${entry%%/*} == "$index" ]]; then
      rm -rf -- "$target/${entry#*/}"
      cp -R -- "$source_dir/${entry#*/}" "$target/${entry#*/}"
    fi
  done
  if [[ ! -f $target/PLAYBOOK_LICENSE ]] || ! cmp -s -- "$license_source" "$target/PLAYBOOK_LICENSE"; then
    cp -- "$license_source" "$target/PLAYBOOK_LICENSE"
  fi
  printf '%s\n' "${manifests[$index]}" > "$target/$manifest_file"
  echo "Synced ${#skills[@]} skills to $target"
done

if [[ -n $project ]]; then
  printf '%s\n' "$version" > "$stamp"
fi
