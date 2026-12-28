"""Build the WorkBuddy upload package with Python 3 and PyYAML."""

import posixpath
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml


source = Path(__file__).resolve().parent
root = source.parent
metadata = (source / "metadata.yaml").read_text(encoding="utf-8").strip()
listing = yaml.safe_load(metadata)
for key in (
    "name", "display_name", "display_name_en", "description", "description_zh",
    "description_en", "author", "version",
):
    if not isinstance(listing.get(key), str) or not listing[key].strip():
        raise ValueError(f"Missing WorkBuddy field: {key}")

name = listing["name"]
if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
    raise ValueError("Expected a lowercase, hyphen-separated skill name")

# Use the original instructions with the WorkBuddy listing fields.
skill = (root / "SKILL.md").read_bytes()
header = re.match(rb"---\r?\n.*?\r?\n---\r?\n", skill, re.DOTALL)
if not header or not skill[header.end():].strip():
    raise ValueError("Expected frontmatter and a body in SKILL.md")
documents = {
    "SKILL.md": f"---\n{metadata}\n---\n".encode() + skill[header.end():],
    "LICENSE": (root / "LICENSE").read_bytes(),
}
for guide in (root / "references").rglob("*.md"):
    if guide.is_symlink():
        raise ValueError(f"Expected a regular reference file: {guide}")
    documents[guide.relative_to(root).as_posix()] = guide.read_bytes()


# WorkBuddy permits only <skill>/references/<file>. Resolve links against
# their source location before moving the guides, preserving optional anchors.
def packaged_path(path):
    return f"references/{posixpath.basename(path)}" if path.startswith("references/") else path


def rewrite_links(path, content):
    def replace(match):
        link = match.group(1)
        if "://" in link:
            return link
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
        if not documents.get(target, b"").strip():
            raise ValueError(f"Missing reference in {path}: {link}")
        return posixpath.relpath(packaged_path(target), posixpath.dirname(packaged_path(path)))

    return re.sub(r"(?<=\]\()([^)#\n]+\.md)(?=[)#])", replace, content.decode()).encode()


files = {}
for path, content in documents.items():
    dest = packaged_path(path)
    if dest in files:
        raise ValueError(f"Duplicate WorkBuddy filename: {dest}")
    files[dest] = rewrite_links(path, content) if path.endswith(".md") else content

output = root / "dist" / f"{name}-workbuddy.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w") as archive:
    for path, content in sorted(files.items()):
        archive.writestr(ZipInfo(f"{name}/{path}"), content, compress_type=ZIP_DEFLATED)
if output.stat().st_size > 3_000_000:
    raise ValueError("WorkBuddy accepts ZIPs up to 3 MB")
print(output)
