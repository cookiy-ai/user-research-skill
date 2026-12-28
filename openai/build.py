"""Build the OpenAI upload ZIP with the shared MCP skill."""

import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

source = Path(__file__).resolve().parent
root = source.parent
sys.path.insert(0, str(root / "plugins"))
from remote_skill import NAME, shared_files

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
if name != NAME:
    raise ValueError("The OpenAI plugin name must match the shared skill")
files = {
    ".codex-plugin/plugin.json": (source / "plugin.json").read_bytes(),
    ".mcp.json": (source / "mcp.json").read_bytes(),
    **shared_files(),
}
if any(not data for data in files.values()):
    raise ValueError("Empty file in OpenAI package")

output = root / "dist" / f"{name}-openai.zip"
output.parent.mkdir(exist_ok=True)
with ZipFile(output, "w") as archive:
    for path, data in files.items():
        archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)
print(output)
