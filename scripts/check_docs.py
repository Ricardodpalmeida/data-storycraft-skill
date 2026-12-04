#!/usr/bin/env python3
"""Local checks for this text-only skill; no network or third-party packages."""
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skill/data-storycraft")


def frontmatter_errors(text):
    """Check the package's three plain-scalar fields, not arbitrary YAML."""
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return ["missing exact frontmatter boundaries"]
    fields = {}
    for line in lines[1:lines.index("---", 1)]:
        match = re.fullmatch(r"(name|license|description): (.+)", line)
        if not match:
            return ["expected name, license, description as plain scalar fields"]
        key, value = match.groups()
        if key in fields or ": " in value or " #" in value or value[0] in "[]{}&*!|>'\"%@`":
            return ["duplicate field or unsupported plain scalar"]
        if key == "description" and (not value.strip() or value.strip().lower() in {"true", "false"}):
            return ["description must be nonempty text, not a boolean"]
        fields[key] = value
    if set(fields) != {"name", "license", "description"}:
        return ["missing frontmatter field"]
    if fields["name"] != "data-storycraft" or fields["license"] != "MIT-0":
        return ["package name/license changed"]
    return []


def without_fences(text):
    return re.sub(r"^```.*?^```[^\n]*$", "", text, flags=re.M | re.S)


def anchors(text):
    # GitHub-style slugs for the simple headings used in current documentation.
    found = set()
    for title in re.findall(r"^#{1,6} (.+)$", without_fences(text), re.M):
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        found.add(slug)
    return found


def link_errors(path, root=ROOT):
    text = without_fences(path.read_text(encoding="utf-8"))
    targets = re.findall(r"!?\[[^\]\n]*\]\(([^\s)]+)\)", text)
    targets += re.findall(r'(?:href|src|srcset)="([^" ]+)"', text)
    errors = []
    for target in targets:
        url = urlsplit(target)
        if url.scheme or url.netloc:
            continue  # External availability is not a local link check.
        dest = (path.parent / unquote(url.path)).resolve() if url.path else path.resolve()
        if not dest.is_relative_to(root.resolve()) or not dest.exists():
            errors.append(f"{path.relative_to(root)}: broken local link {target}")
        elif url.fragment and dest.suffix == ".md":
            if unquote(url.fragment) not in anchors(dest.read_text(encoding="utf-8")):
                errors.append(f"{path.relative_to(root)}: missing anchor {target}")
    return errors


def check(root=ROOT):
    core = (root / SKILL / "SKILL.md").read_text(encoding="utf-8")
    errors = frontmatter_errors(core)
    paths = [root / "README.md", root / "CHANGELOG.md"]
    paths += sorted((root / "documentation").glob("*.md"))
    paths += sorted((root / SKILL).rglob("*.md"))
    paths += sorted((root / "evals/heldout").glob("*.md"))
    for path in paths:
        errors.extend(link_errors(path, root))
    for reference in (root / SKILL / "reference").glob("*.md"):
        if f"(reference/{reference.name})" not in core:
            errors.append(f"unmapped reference: {reference.name}")
    return errors


if __name__ == "__main__":
    errors = check()
    print("\n".join(errors) if errors else "Documentation checks passed")
    raise SystemExit(bool(errors))
