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

# Generate SKILL.md only inside the ZIP so other skill installers find just the original.
body = (source / "instructions.md").read_text(encoding="utf-8")
files = {
    "SKILL.md": f"---\n{metadata}\n---\n\n{body}",
    "LICENSE": (root / "LICENSE").read_text(encoding="utf-8"),
    "references/cookiy/cookiy.md": (source / "cookiy.md").read_text(encoding="utf-8"),
}
# Follow only the skill's referenced guides. Keep the shared documents unchanged.
pending = ["SKILL.md", "references/cookiy/cookiy.md"]
while pending:
    path = pending.pop()
    content = files[path]
    if not content.strip() or "billing checkout" in content:
        raise ValueError(f"Empty file or checkout instructions in {path}")
    targets = re.findall(r"@(references/[\w./-]+\.md)\b", content)
    for link in re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", content):
        if "://" not in link:
            targets.append(posixpath.join(posixpath.dirname(path), link))
    for target in targets:
        target = posixpath.normpath(target)
        if target in files:
            continue
        document = (root / target).resolve()
        if not target.startswith("references/") or not document.is_relative_to(root / "references"):
            raise ValueError(f"Reference outside references/: {target}")
        files[target] = document.read_text(encoding="utf-8")
        pending.append(target)

output = root / "dist" / f"{name}-workbuddy.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w") as archive:
    for path, content in sorted(files.items()):
        archive.writestr(ZipInfo(f"{name}/{path}"), content, compress_type=ZIP_DEFLATED)
if output.stat().st_size > 3_000_000:
    raise ValueError("WorkBuddy accepts ZIPs up to 3 MB")
print(output)
