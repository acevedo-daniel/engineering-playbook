import os
import re
import subprocess
import sys
from pathlib import Path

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

evidence_files = [root / "README.md", root / "AGENTS.md", root / "SOURCES.md"]
evidence_files.extend(sorted((root / ".agents" / "skills").glob("*/SKILL.md")))
evidence_files.extend(sorted((root / ".agents" / "skills").glob("*/references/*.md")))
link_pattern = re.compile(r"\[[^\]]+\]\((?P<target><[^>]+>|[^)\s]+)")
for source in evidence_files:
    text = source.read_text(encoding="utf-8")
    for match in link_pattern.finditer(text):
        target = match.group("target").strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if "<FILL" in target or "<OPTIONAL" in target:
            continue
        path = target.split("#", 1)[0]
        if not path:
            continue
        resolved = root / path.lstrip("/") if path.startswith("/") else source.parent / path
        if not resolved.exists():
            errors.append(f"broken internal link in {source.relative_to(root)}: {target}")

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

def frontmatter_value(lines, field):
    field_pattern = re.compile(rf"^{re.escape(field)}:\s*(.*)$")
    for index, line in enumerate(lines):
        match = field_pattern.match(line)
        if not match:
            continue
        value = match.group(1).strip()
        if value in {"|", "|-", "|+", ">", ">-", ">+"}:
            continuation = []
            for next_line in lines[index + 1:]:
                if next_line and not next_line[0].isspace():
                    break
                continuation.append(next_line.strip())
            value = " ".join(part for part in continuation if part)
        return value.strip().strip("\"'").strip()
    return ""

for skill_path in sorted((root / ".agents" / "skills").glob("*/SKILL.md")):
    relative = skill_path.relative_to(root).as_posix()
    lines = skill_path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        errors.append(f"{relative}: frontmatter must start with ---")
        frontmatter = []
    else:
        closing = next((index for index in range(1, len(lines)) if lines[index] == "---"), None)
        if closing is None:
            errors.append(f"{relative}: frontmatter is missing closing ---")
            frontmatter = lines[1:]
        else:
            frontmatter = lines[1:closing]

    name = frontmatter_value(frontmatter, "name")
    expected_name = skill_path.parent.name
    if name != expected_name:
        errors.append(f"{relative}: name must match skill directory {expected_name!r} (found {name!r})")
    if not frontmatter_value(frontmatter, "description"):
        errors.append(f"{relative}: description must be non-empty")
    if len(lines) > 220:
        errors.append(f"{relative}: {len(lines)} lines exceeds the 220-line limit")
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{relative}: name must be at most 64 characters of a-z, 0-9, and single hyphens")
    description = frontmatter_value(frontmatter, "description")
    if len(description) > 1024:
        errors.append(f"{relative}: description has {len(description)} characters; the limit is 1024")

def count_h1_outside_fenced_code(text):
    count = 0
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
        if line.startswith("# "):
            count += 1
    return count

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

ascii_suffixes = {".py", ".sh", ".ps1", ".yml", ".yaml", ".json"}
ascii_names = {".editorconfig", ".gitattributes", ".gitignore"}

tracked_paths = subprocess.run(
    ["git", "ls-files", "-z"], check=True, capture_output=True
).stdout.split(b"\0")
forbidden_quotes = ("\u201c", "\u201d", "\u2018", "\u2019")
for raw_path in tracked_paths:
    if not raw_path:
        continue
    relative = Path(os.fsdecode(raw_path))
    relative_text = relative.as_posix()

    path = root / relative
    data = path.read_bytes()
    if relative.suffix == ".md" and not relative_text.startswith("local-docs/"):
        title_count = count_h1_outside_fenced_code(data.decode("utf-8", errors="replace"))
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

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
