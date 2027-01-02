import os
import re
import subprocess
import sys
from functools import cache
from pathlib import Path
from urllib.parse import unquote

import yaml

root = Path.cwd()
errors = []

placeholder_pattern = re.compile(r"<(?:FILL|OPTIONAL)(?!: )")
inline_template_header = re.compile(r"^[ \t]*<!--[ \t]*TEMPLATE[ \t]+")
plain_optional_marker = re.compile(r"^[ \t]*OPTIONAL(?:[ \t]+|:)")
template_paths = subprocess.run(
    ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
     ":(glob).agents/skills/*/assets/**", "*.template.*"],
    check=True, capture_output=True,
).stdout.split(b"\0")
for relative in sorted(os.fsdecode(path) for path in template_paths if path):
    path = root / relative
    if not path.is_file():
        continue
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if placeholder_pattern.search(line):
            errors.append(f"{relative}:{line_number}: non-canonical placeholder")
        if inline_template_header.match(line):
            errors.append(f"{relative}:{line_number}: non-canonical header; move TEMPLATE to its own line")
        if plain_optional_marker.match(line):
            errors.append(f"{relative}:{line_number}: non-canonical instruction; use <OPTIONAL: ...>")

# Template metadata headers and cross-template invariants, on the same asset list.
# Assets installed verbatim or without a strip-before-use header are excluded.
header_exempt_names = {
    "PULL_REQUEST_TEMPLATE.md", "LICENSE-MIT", ".editorconfig", ".gitattributes",
    "dependabot.yml", "ruleset.json", "ci.template.yml",
}
asset_pattern = re.compile(r"^\.agents/skills/[^/]+/assets/")
header_title = re.compile(r"^(?:# )?TEMPLATE (?:\u2014|-) \S")
header_place = re.compile(r"^(?:# )?Place: \S")
asset_png_screenshot = re.compile(r"docs/screenshots/\S*\.png")
for relative in sorted(os.fsdecode(path) for path in template_paths if path):
    relative = Path(relative).as_posix()
    path = root / relative
    if not asset_pattern.match(relative) or not path.is_file():
        continue
    name = path.name
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    needs_header = name.endswith(".md") or name == "task.yml" or (
        path.parent.name == "ISSUE_TEMPLATE" and name.endswith(".yml")
    )
    if needs_header and name not in header_exempt_names:
        head = lines[:20]
        if not any(header_title.match(line) for line in head):
            errors.append(f"{relative}: missing TEMPLATE header line in the first 20 lines")
        if not any(header_place.match(line) for line in head):
            errors.append(f"{relative}: missing Place: header line in the first 20 lines")
    if lines and lines[0] == "---":
        closing = next((index for index in range(1, len(lines)) if lines[index] == "---"), len(lines))
        for line_number, line in enumerate(lines[1:closing], 2):
            if re.match(r"^mode:\s*decision\s*$", line):
                errors.append(f"{relative}:{line_number}: mode: decision frontmatter is retired; keep only status")
    if name == "UI-SPEC.template.md":
        for line_number, line in enumerate(lines, 1):
            if asset_png_screenshot.search(line):
                errors.append(f"{relative}:{line_number}: README screenshots are .webp, not .png")
    if name == "ARCHITECTURE.template.md":
        for line_number, line in enumerate(lines, 1):
            if re.match(r"^#{2,6} Hosted topology\s*$", line):
                errors.append(f"{relative}:{line_number}: Hosted topology belongs in DEPLOYMENT.template.md")


def lines_outside_fenced_code(text):
    fence_character = None
    fence_length = 0
    for line in text.splitlines():
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence_character is not None:
            if (
                fence is not None
                and fence.group(1)[0] == fence_character
                and len(fence.group(1)) >= fence_length
                and not fence.group(2).strip()
            ):
                fence_character = None
                fence_length = 0
            continue
        if fence is not None:
            fence_character = fence.group(1)[0]
            fence_length = len(fence.group(1))
            continue
        yield line


heading_pattern = re.compile(r"^#{1,6} (.*?)(?: +#+)?$")
heading_link = re.compile(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)")


@cache
def heading_slugs(path):
    slugs = set()
    for line in lines_outside_fenced_code(path.read_text(encoding="utf-8")):
        heading = heading_pattern.match(line)
        if heading is None:
            continue
        text = heading_link.sub(r"\1", heading.group(1)).strip()
        base_slug = re.sub(r"[^\w -]", "", text.lower()).replace(" ", "-")
        slug = base_slug
        suffix = 1
        while slug in slugs:
            slug = f"{base_slug}-{suffix}"
            suffix += 1
        slugs.add(slug)
    return slugs


evidence_files = [root / "README.md", root / "AGENTS.md", root / "SOURCES.md"]
evidence_files.extend(sorted((root / ".agents" / "skills").glob("*/SKILL.md")))
evidence_files.extend(sorted((root / ".agents" / "skills").glob("*/references/**/*.md")))
link_pattern = re.compile(r"\[[^\]]+\]\((?P<target><[^>]+>|[^)\s]+)")
for source in evidence_files:
    text = source.read_text(encoding="utf-8")
    for match in link_pattern.finditer(text):
        target = match.group("target").strip("<>")
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if "<FILL" in target or "<OPTIONAL" in target:
            continue
        path, _, fragment = target.partition("#")
        if not path:
            resolved = source
        elif path.startswith("/"):
            resolved = root / path.lstrip("/")
        else:
            resolved = source.parent / path
        if not resolved.exists():
            errors.append(f"broken internal link in {source.relative_to(root)}: {target}")
        elif fragment and resolved.suffix == ".md" and resolved.is_file():
            if unquote(fragment) not in heading_slugs(resolved.resolve()):
                errors.append(f"broken internal anchor in {source.relative_to(root).as_posix()}: {target}")

for required in (
    ".agents/skills/setup-ci/assets/dependabot.yml",
    ".agents/skills/setup-ci/assets/ci.template.yml",
):
    if not (root / required).exists():
        errors.append(f"missing required playbook file: {required}")

asset_dotfiles = root / ".agents" / "skills" / "apply-playbook" / "assets" / "github"
for dotfile in (".editorconfig", ".gitattributes"):
    root_dotfile = root / dotfile
    asset_dotfile = asset_dotfiles / dotfile
    if not root_dotfile.is_file() or root_dotfile.read_bytes() != asset_dotfile.read_bytes():
        errors.append(f"{dotfile}: differs from its apply-playbook asset")

gitignore_parts = (asset_dotfiles / ".gitignore").read_bytes().split(b"\n\n", 1)
expected_gitignore = gitignore_parts[1] if len(gitignore_parts) == 2 else b""
root_gitignore = root / ".gitignore"
if not root_gitignore.is_file() or root_gitignore.read_bytes() != expected_gitignore:
    errors.append(".gitignore: differs from its apply-playbook asset")

allowed_frontmatter_keys = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}

for skill_path in sorted((root / ".agents" / "skills").glob("*/SKILL.md")):
    relative = skill_path.relative_to(root).as_posix()
    lines = skill_path.read_text(encoding="utf-8").splitlines()
    frontmatter_text = None
    if not lines or lines[0] != "---":
        errors.append(f"{relative}: frontmatter must start with ---")
    else:
        closing = next((index for index in range(1, len(lines)) if lines[index] == "---"), None)
        if closing is None:
            errors.append(f"{relative}: frontmatter is missing closing ---")
        else:
            frontmatter_text = "\n".join(lines[1:closing])

    parsed = None
    if frontmatter_text is not None:
        try:
            parsed = yaml.safe_load(frontmatter_text)
        except yaml.YAMLError as exc:
            errors.append(f"{relative}: invalid YAML frontmatter: {exc}")
        else:
            if not isinstance(parsed, dict):
                errors.append(f"{relative}: frontmatter must be a YAML mapping")
                parsed = None

    if parsed is not None:
        unknown_keys = sorted(str(key) for key in parsed if key not in allowed_frontmatter_keys)
        if unknown_keys:
            errors.append(f"{relative}: disallowed frontmatter key(s): {', '.join(unknown_keys)}")

        raw_name = parsed.get("name")
        name = raw_name.strip() if isinstance(raw_name, str) else ""
        expected_name = skill_path.parent.name
        if name != expected_name:
            errors.append(f"{relative}: name must match skill directory {expected_name!r} (found {name!r})")
        if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"{relative}: name must be at most 64 characters of a-z, 0-9, and single hyphens")

        raw_description = parsed.get("description")
        description = " ".join(raw_description.split()) if isinstance(raw_description, str) else ""
        if not description:
            errors.append(f"{relative}: description must be non-empty")
        elif len(description) > 1024:
            errors.append(f"{relative}: description has {len(description)} characters; the limit is 1024")

    if len(lines) > 220:
        errors.append(f"{relative}: {len(lines)} lines exceeds the 220-line limit")

# Match escapes and complete code spans before looking for table delimiters.
table_tokens = re.compile(r"\\.|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)|`+|\|")


def check_markdown_structure(relative_text, text):
    fence_character = None
    fence_length = 0
    previous_level = 0
    table_start = None
    expected_pipes = None
    for line_number, line in enumerate(text.splitlines(), 1):
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence_character is not None:
            if (
                fence is not None
                and fence.group(1)[0] == fence_character
                and len(fence.group(1)) >= fence_length
                and not fence.group(2).strip()
            ):
                fence_character = None
                fence_length = 0
            continue
        if fence is not None:
            table_start = None
            fence_character = fence.group(1)[0]
            fence_length = len(fence.group(1))
            if not fence.group(2).strip():
                errors.append(f"{relative_text}:{line_number}: code fence must specify a language")
            continue
        if line.lstrip().startswith("|"):
            pipes = tuple(token.start() for token in table_tokens.finditer(line) if token.group() == "|")
            if table_start is None:
                table_start = line_number
                expected_pipes = pipes
            elif expected_pipes is not None and pipes != expected_pipes:
                errors.append(f"{relative_text}:{table_start}: table pipes not aligned")
                expected_pipes = None
            continue
        table_start = None
        heading = re.match(r"^(#{1,6}) ", line)
        if heading:
            level = len(heading.group(1))
            if previous_level and level > previous_level + 1:
                errors.append(
                    f"{relative_text}:{line_number}: heading jumps from level {previous_level} to {level}"
                )
            previous_level = level

ascii_suffixes = {".py", ".sh", ".ps1", ".yml", ".yaml", ".json", ".mjs", ".js", ".toml"}
ascii_names = {".editorconfig", ".gitattributes", ".gitignore"}

deleted_paths = {
    Path(os.fsdecode(raw)).as_posix()
    for raw in subprocess.run(
        ["git", "ls-files", "-z", "--deleted"], check=True, capture_output=True
    ).stdout.split(b"\0")
    if raw
}

safe_path_re = re.compile(r"^[A-Za-z0-9 ._+@=,~#&()/-]+$")
skill_name_re = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def is_safe_source_path(path_text):
    if not path_text or path_text.startswith("/") or path_text.endswith("/") or "//" in path_text:
        return False
    if not safe_path_re.fullmatch(path_text):
        return False
    for part in path_text.split("/"):
        if part in {".", ".."} or part.endswith((".", " ")) or part.lower() == ".git":
            return False
    return True


stage_entries = subprocess.run(
    ["git", "ls-files", "-s", "-z", "--", ".agents/skills", "LICENSE"],
    check=True,
    capture_output=True,
).stdout.split(b"\0")
source_skills = set()
source_skill_paths = set()
has_regular_license = False
for raw_entry in stage_entries:
    if not raw_entry:
        continue
    entry = os.fsdecode(raw_entry)
    meta, sep, path_text = entry.partition("\t")
    if not sep or not is_safe_source_path(path_text):
        errors.append(f"{path_text or entry}: unsafe skill source path")
        continue
    mode = meta.split(" ", 1)[0]
    if mode == "120000":
        errors.append(f"{path_text}: skill source has a link")
        continue
    if mode == "160000":
        errors.append(f"{path_text}: skill source has a submodule")
        continue
    if mode not in {"100644", "100755"}:
        errors.append(f"{path_text}: skill source has a special entry (mode {mode})")
        continue
    if path_text == "LICENSE":
        if path_text not in deleted_paths:
            has_regular_license = True
        continue
    relative_skill = path_text.removeprefix(".agents/skills/")
    if "/" not in relative_skill:
        continue
    skill_name = relative_skill.split("/", 1)[0]
    if not skill_name_re.fullmatch(skill_name):
        errors.append(f"{path_text}: skill has an invalid name: {skill_name}")
        continue
    source_skills.add(skill_name)
    source_skill_paths.add(relative_skill)

case_seen = {}
case_reported = set()
all_skill_nodes = set()
for relative_skill in sorted(source_skill_paths):
    node = relative_skill
    while True:
        all_skill_nodes.add(node)
        if "/" not in node:
            break
        node = node.rsplit("/", 1)[0]
for node in sorted(all_skill_nodes):
    lowered = node.lower()
    if lowered in case_seen and case_seen[lowered] != node and lowered not in case_reported:
        errors.append(f".agents/skills/{node}: paths differ only by case with .agents/skills/{case_seen[lowered]}")
        case_reported.add(lowered)
    else:
        case_seen[lowered] = node

if (root / "pyproject.toml").is_file():
    if not has_regular_license or not (root / "LICENSE").is_file():
        errors.append("LICENSE: missing regular LICENSE file")
    for skill_name in sorted(source_skills):
        if f"{skill_name}/SKILL.md" not in source_skill_paths:
            errors.append(f".agents/skills/{skill_name}: skill is missing SKILL.md")

tracked_paths = subprocess.run(
    ["git", "ls-files", "-z"], check=True, capture_output=True
).stdout.split(b"\0")
forbidden_quotes = ("\u201c", "\u201d", "\u2018", "\u2019")
for raw_path in tracked_paths:
    if not raw_path:
        continue
    relative = Path(os.fsdecode(raw_path))
    relative_text = relative.as_posix()
    if relative_text in deleted_paths:
        continue

    path = root / relative
    if not path.is_file():
        continue
    data = path.read_bytes()
    if relative.suffix in {".yml", ".yaml"}:
        try:
            yaml.safe_load(data.decode("utf-8"))
        except (UnicodeDecodeError, yaml.YAMLError) as exc:
            errors.append(f"{relative_text}: invalid YAML: {exc}")
    if relative.suffix == ".md" and not relative_text.startswith("local-docs/"):
        lines = lines_outside_fenced_code(data.decode("utf-8", errors="replace"))
        title_count = sum(line.startswith("# ") for line in lines)
        if title_count > 1:
            errors.append(
                f"{relative_text}: expected at most one H1 heading outside fenced code blocks, found {title_count}"
            )
        check_markdown_structure(relative_text, data.decode("utf-8", errors="replace"))
    if data.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{relative_text}: starts with a UTF-8 BOM")
    if relative.suffix in ascii_suffixes or relative.name in ascii_names:
        for line_number, line in enumerate(data.splitlines(), 1):
            if any(byte > 127 for byte in line):
                errors.append(f"{relative_text}:{line_number}: non-ASCII character in code or configuration")
    if not data.endswith(b"\n"):
        errors.append(f"{relative_text}: missing final newline")
    if relative.suffix != ".ps1" and b"\r\n" in data:
        errors.append(f"{relative_text}: contains CRLF")
    for line_number, line in enumerate(data.splitlines(), 1):
        if line.endswith((b" ", b"\t")):
            errors.append(f"{relative_text}:{line_number}: trailing whitespace")
    text = data.decode("utf-8", errors="replace")
    for line_number, line in enumerate(text.splitlines(), 1):
        for quote in forbidden_quotes:
            if quote in line:
                errors.append(f"{relative_text}:{line_number}: forbidden curly quote U+{ord(quote):04X}")

# Skill and script risk checks. Scope, on tracked files only:
# 1. Deceptive Unicode (always blocking) in every tracked text file under
#    .agents/skills/ and scripts/, plus AGENTS.md, README.md, and SOURCES.md:
#    bidi overrides and isolates, zero-width characters, and a BOM after
#    byte 0. Other Unicode, such as em dashes and accented trigger phrases,
#    is allowed.
# 2. Bundled scripts (.py, .sh, .ps1, .mjs, .js under .agents/skills/*/scripts/):
#    remote pipe-to-shell, unpinned auto-installing package runners, floating
#    @latest/@next tags, and personal host paths. A runner is pinned when its
#    package names an exact version (pkg@1.2.3, pkg==1.2.3). Shebangs such as
#    #!/usr/bin/env bash never match.
# 3. Shell fences (bash, sh, zsh, shell, console, powershell, pwsh, ps1, cmd,
#    bat) in .agents/skills/*/SKILL.md and .agents/skills/*/references/**/*.md:
#    remote pipe-to-shell and personal host paths. A fence is skipped as a
#    negative example when the nearest non-blank line before it, or a comment
#    inside it, says BAD, Vulnerable, Unsafe, or Invalid.
# scripts/tests/ is outside scans 2 and 3, so its fixtures can build negative
# inputs; it still gets the Unicode scan, so fixtures use \uXXXX escapes.
deceptive_characters = {
    **{code: "bidi control" for code in range(0x202A, 0x202F)},
    **{code: "bidi control" for code in range(0x2066, 0x206A)},
    **{code: "zero-width character" for code in (0x200B, 0x200C, 0x200D, 0x2060)},
    0xFEFF: "byte order mark after the start of the file",
}
pipe_to_shell = re.compile(
    r"\b(?:curl|wget)\b[^|\n]*\|\s*(?:sudo\s+)?(?:ba|z|da|k)?sh\b"
    r"|\b(?:iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b[^|\n]*\|\s*(?:iex|Invoke-Expression)\b"
    r"|\b(?:iex|Invoke-Expression)\b[^\n]*\b(?:DownloadString|iwr|irm|Invoke-WebRequest|Invoke-RestMethod)\b",
    re.IGNORECASE,
)
host_path = re.compile(
    r"(?<![\w.~$/-])/(?:Users|home)/[A-Za-z0-9._-]+|(?<![\w])[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9._-]+"
)
package_runner = re.compile(r"\b(?P<runner>npx|bunx|pnpm\s+dlx|yarn\s+dlx|uvx|pipx\s+run)\b(?P<rest>.*)")
runner_token = re.compile(r"[^\s'\",\[\]()`;]+")
pinned_package = re.compile(r"^(?:@[^/@\s]+/)?[^@=\s]+(?:@|==)v?\d+(?:\.\d+)*$")
floating_tag = re.compile(r"@(?:latest|next)$")
shell_fence_languages = {"bash", "sh", "zsh", "shell", "console", "powershell", "pwsh", "ps1", "cmd", "bat"}
negative_marker = re.compile(r"\b(?:BAD|Vulnerable|Unsafe|Invalid)\b")
negative_comment = re.compile(r"(?:#|//|::|\bREM\b).*\b(?:BAD|Vulnerable|Unsafe|Invalid)\b", re.IGNORECASE)
script_suffixes = {".py", ".sh", ".ps1", ".mjs", ".js"}


def package_runner_problem(line):
    match = package_runner.search(line)
    if not match:
        return None
    runner = match.group("runner").split()[0]
    tokens = runner_token.findall(match.group("rest"))
    auto_yes = runner in {"uvx", "pipx"}
    package = None
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if token in {"-y", "--yes"}:
            auto_yes = True
        elif token in {"-p", "--package", "--from"} and index + 1 < len(tokens):
            package = package or tokens[index + 1]
            index += 1
        elif token.startswith(("--package=", "--from=")):
            package = package or token.split("=", 1)[1]
        elif not token.startswith("-") and package is None:
            package = token
            break
        index += 1
    if package is None:
        return None
    if floating_tag.search(package):
        return f"floating package tag in {runner} {package}"
    if auto_yes and not pinned_package.match(package):
        return f"unpinned auto-installing {runner} {package}"
    return None


def scan_command_line(relative_text, line_number, line, *, packages):
    if pipe_to_shell.search(line):
        errors.append(f"{relative_text}:{line_number}: remote download piped to a shell")
    path_match = host_path.search(line)
    if path_match:
        errors.append(f"{relative_text}:{line_number}: personal host path {path_match.group()}")
    if packages:
        problem = package_runner_problem(line)
        if problem:
            errors.append(f"{relative_text}:{line_number}: {problem}")


def scan_shell_fences(relative_text, text):
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        fence = re.match(r"^\s*(`{3,}|~{3,})\s*([^\s`]*)", lines[index])
        if not fence:
            index += 1
            continue
        marker = fence.group(1)
        language = fence.group(2).lower()
        previous = next((line for line in reversed(lines[:index]) if line.strip()), "")
        end = index + 1
        while end < len(lines):
            closing = re.match(r"^\s*(`{3,}|~{3,})\s*$", lines[end])
            if closing and closing.group(1)[0] == marker[0] and len(closing.group(1)) >= len(marker):
                break
            end += 1
        body = lines[index + 1:end]
        negative = negative_marker.search(previous) or any(negative_comment.search(line) for line in body)
        if language in shell_fence_languages and not negative:
            for offset, line in enumerate(body, index + 2):
                scan_command_line(relative_text, offset, line, packages=False)
        index = end + 1


unicode_roots = (".agents/skills/", "scripts/", "src/", "tests/")
unicode_files = {"AGENTS.md", "README.md", "SOURCES.md"}
fence_pattern = re.compile(r"^\.agents/skills/[^/]+/(?:SKILL\.md|references/.+\.md)$")
script_pattern = re.compile(r"^\.agents/skills/[^/]+/scripts/")
for raw_path in tracked_paths:
    if not raw_path:
        continue
    relative_text = Path(os.fsdecode(raw_path)).as_posix()
    if relative_text in deleted_paths:
        continue
    target_path = root / relative_text
    if not target_path.is_file():
        continue
    if not (relative_text.startswith(unicode_roots) or relative_text in unicode_files):
        continue
    try:
        text = target_path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        continue
    for line_number, line in enumerate(text.splitlines(), 1):
        for column, character in enumerate(line, 1):
            label = deceptive_characters.get(ord(character))
            if label and not (line_number == 1 and column == 1 and character == "\ufeff"):
                errors.append(f"{relative_text}:{line_number}:{column}: {label} U+{ord(character):04X}")
    if script_pattern.match(relative_text) and Path(relative_text).suffix in script_suffixes:
        for line_number, line in enumerate(text.splitlines(), 1):
            scan_command_line(relative_text, line_number, line, packages=True)
    if fence_pattern.match(relative_text):
        scan_shell_fences(relative_text, text)

if errors:
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
