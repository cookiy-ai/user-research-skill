"""Build the OpenAI upload ZIP without adding a second discoverable SKILL.md."""

import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

source = Path(__file__).resolve().parent
root = source.parent
manifest = json.loads((source / "plugin.json").read_text())
server = json.loads((source / "mcp.json").read_text())["mcpServers"]["cookiy"]
auth = server["extensions"]["com.openai"]["auth"]
if auth["type"] != "mixed":
    raise ValueError("Public and workspace tools require the mixed remote connection")
if auth["client"] != {"mode": "dcr"} or not all(
    url.startswith("https://") for url in (
        server["url"], auth["authorizationUrl"], auth["tokenUrl"], auth["registrationUrl"]
    )
):
    raise ValueError("Check the OAuth discovery endpoints")

ui = manifest["interface"]
for field in ("displayName", "shortDescription"):
    if not 0 < len(ui[field]) <= 30:
        raise ValueError(f"Check {field} length")
name = manifest["name"]
skill = f"skills/{name}"
planner = root / "references/qualitative-research-planner/qualitative-research-planner.md"
# Reuse the methodology without the standalone skill's trigger instructions.
body = planner.read_text().split("\n---\n", 1)[1].lstrip()
files = {
    ".codex-plugin/plugin.json": (source / "plugin.json").read_bytes(),
    ".mcp.json": (source / "mcp.json").read_bytes(),
    "assets/logo.png": (root / "plugins/user-research/assets/logo.png").read_bytes(),
    "LICENSE": (root / "LICENSE").read_bytes(),
    f"{skill}/SKILL.md": (source / "research-skill.md").read_bytes(),
    f"{skill}/references/one-million-voices.md": (source / "references/one-million-voices.md").read_bytes(),
    f"{skill}/references/research-planner.md": body.encode(),
}
instructions = files[f"{skill}/SKILL.md"].decode()
if not instructions.startswith(f"---\nname: {name}\n"):
    raise ValueError("The skill name must match its directory")
for ref in re.findall(r"\]\((references/[^)]+)\)", instructions):
    if f"{skill}/{ref}" not in files:
        raise ValueError(f"Missing reference {ref}")
for path, data in files.items():
    if not data or (path.endswith(".md") and re.search(
        rb"\b(npm|npx|curl|save-token)\b|cookiy[- ]cli|checkout_url", data, re.I
    )):
        raise ValueError(f"Check empty file or local execution instructions in {path}")

output = root / "dist" / f"{name}-openai.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w") as archive:
    for path, data in files.items():
        archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)
print(output)
