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
source_prefix="$playbook/.agents/skills"
# Install from one pinned commit: ignored and untracked source files never reach a target.
if ! commit=$(git -C "$playbook" rev-parse --verify --quiet 'HEAD^{commit}') ||
  [[ ! $commit =~ ^[0123456789abcdef]{40}([0123456789abcdef]{24})?$ ]]; then
  echo 'Cannot sync: cannot resolve the playbook HEAD commit.' >&2
  exit 1
fi
if ! changes=$(git -C "$playbook" status --porcelain --untracked-files=all -- .agents/skills/ LICENSE); then
  echo 'Cannot sync: cannot inspect the playbook Git status.' >&2
  exit 1
fi
if [[ -n $changes ]]; then
  echo 'Cannot sync: the playbook has uncommitted skill or LICENSE changes.' >&2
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
version=$(git -C "$playbook" rev-parse --short "$commit")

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

fail_snapshot() {
  echo "Cannot sync: the playbook commit $version $1" >&2
  exit 1
}

# Accepts printable ASCII names that every supported file system stores as written.
safe_path() {
  local part
  case $1 in
    '' | /* | */ | *//* | *[!ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789\ ._+@=,~#\&\(\)/-]*) return 1 ;;
  esac
  local IFS=/
  for part in $1; do
    case $part in
      . | .. | *. | *' ' | .[Gg][Ii][Tt]) return 1 ;;
    esac
  done
}

lowercase() {
  tr ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz
}

staging=$(mktemp -d "${TMPDIR:-/tmp}/playbook-sync.XXXXXX")
if [[ -z $staging || -L $staging || ! -d $staging || ${staging##*/} != playbook-sync.* ]]; then
  echo "Cannot sync: cannot create a private staging directory: $staging" >&2
  exit 1
fi
cleanup() {
  if [[ -n ${staging:-} && -d $staging && ! -L $staging && ${staging##*/} == playbook-sync.* ]]; then
    rm -rf -- "$staging"
  fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

# Validate the whole blob list before writing any file.
tree_list=$staging/tree
mkdir -- "$staging/skills"
if ! git -C "$playbook" ls-tree -r -z --full-tree "$commit" -- .agents/skills LICENSE > "$tree_list"; then
  fail_snapshot 'cannot be listed.'
fi
blob_paths=()
blob_ids=()
blob_modes=()
skills=()
license_id=''
while IFS= read -r -d '' entry; do
  meta=${entry%%$'\t'*}
  path=${entry#*$'\t'}
  read -r mode type oid <<< "$meta"
  if [[ $entry != *$'\t'* ]] || ! safe_path "$path"; then
    fail_snapshot "has an unsafe path: $path"
  fi
  case $mode in
    100644 | 100755) ;;
    120000) fail_snapshot "has a link: $path" ;;
    160000) fail_snapshot "has a submodule: $path" ;;
    *) fail_snapshot "has a special entry: $path" ;;
  esac
  if [[ $type != blob || ! $oid =~ ^[0123456789abcdef]{40}([0123456789abcdef]{24})?$ ]]; then
    fail_snapshot "has an unreadable entry: $path"
  fi
  if [[ $path == LICENSE ]]; then
    license_id=$oid
    continue
  fi
  relative=${path#.agents/skills/}
  if [[ $relative != */* ]]; then
    continue # Loose files beside the skills are not installed.
  fi
  name=${relative%%/*}
  if [[ ! $name =~ $name_pattern ]]; then
    fail_snapshot "has a skill with an invalid name: $name"
  fi
  if ! contains "$name" ${skills[@]+"${skills[@]}"}; then
    skills+=("$name")
  fi
  blob_paths+=("$relative")
  blob_ids+=("$oid")
  blob_modes+=("$mode")
done < "$tree_list"
if [[ -z $license_id ]]; then
  fail_snapshot 'has no regular LICENSE file.'
fi
if (( ${#skills[@]} == 0 )); then
  echo 'Cannot sync: the playbook has no skills.' >&2
  exit 1
fi
for name in "${skills[@]}"; do
  if ! contains "$name/SKILL.md" "${blob_paths[@]}"; then
    fail_snapshot "has a skill without SKILL.md: $name"
  fi
done
collisions=$(
  for relative in "${blob_paths[@]}"; do
    while [[ $relative == */* ]]; do
      printf '%s\n' "$relative"
      relative=${relative%/*}
    done
    printf '%s\n' "$relative"
  done | LC_ALL=C sort -u | lowercase | LC_ALL=C sort | uniq -d
)
if [[ -n $collisions ]]; then
  fail_snapshot "has paths that differ only by case: ${collisions%%$'\n'*}"
fi

# Write each blob byte for byte; Git applies no checkout filters to cat-file blob.
source_dir=$staging/skills
for i in "${!blob_paths[@]}"; do
  file=$source_dir/${blob_paths[$i]}
  mkdir -p -- "${file%/*}"
  if ! git -C "$playbook" cat-file blob "${blob_ids[$i]}" > "$file"; then
    fail_snapshot "cannot be read: ${blob_paths[$i]}"
  fi
  if [[ ${blob_modes[$i]} == 100755 ]]; then
    chmod +x -- "$file"
  fi
done
license_source=$staging/LICENSE
if ! git -C "$playbook" cat-file blob "$license_id" > "$license_source"; then
  fail_snapshot 'cannot be read: LICENSE'
fi

source_digests=()
for name in "${skills[@]}"; do
  source_digests+=("$(digest_of "$source_dir/$name")")
done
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
    "$source_prefix/"*)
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

file_digest() {
  "${hash_command[@]}" < "$1" | cut -c1-64
}
license_digest=$(file_digest "$license_source")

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

  if [[ -f $license_dest && ! -L $license_dest ]] && ! cmp -s -- "$license_source" "$license_dest"; then
    recorded=$(recorded_digest PLAYBOOK_LICENSE)
    if [[ -z $recorded ]]; then
      problems+=("$license_dest: differs from the playbook LICENSE and was not installed by sync")
    elif [[ $(file_digest "$license_dest") != "$recorded" ]]; then
      problems+=("$license_dest: has local changes since the last sync")
    fi
  fi

  records=("PLAYBOOK_LICENSE"$'\t'"$license_digest")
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
    if ! contains "$name" PLAYBOOK_LICENSE "${skills[@]}" ${RETIRED_SKILLS[@]+"${RETIRED_SKILLS[@]}"}; then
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

# Apply the plan only while the playbook still points at the snapshot commit.
if [[ $(git -C "$playbook" rev-parse --verify --quiet 'HEAD^{commit}') != "$commit" ]]; then
  problems+=("$playbook: HEAD moved from $version while sync was running")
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
