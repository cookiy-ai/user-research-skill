"""Refresh the self-contained Cursor plugin on main. Run from the repo root."""

import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def write_json(path, data):
    write(path, (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode())


# Reuse the same validated remote skill and references as Claude and OpenAI.
archive = subprocess.check_output([sys.executable, "openai/build.py"], text=True).strip()
with ZipFile(archive) as package:
    source = json.loads(package.read(".codex-plugin/plugin.json"))
    name = source["name"]
    plugin = Path("plugins") / name
    write(plugin / "LICENSE", package.read("LICENSE").rstrip() + b"\n")
    for path in package.namelist():
        if path != "assets/logo.png" and not path.startswith("skills/"):
            continue
        data = package.read(path)
        if path == f"skills/{name}/SKILL.md":
            # Keep this plugin-only skill out of 'skills add --full-depth'.
            data = data.replace(b"---\n", b'---\nmetadata:\n  internal: "true"\n', 1)
        write(plugin / path, data)

write_json(Path(".cursor-plugin/marketplace.json"), {
    "name": "cookiy-ai",
    "owner": source["author"],
    "plugins": [{"name": name, "source": f"./{plugin}"}],
})
manifest = {key: source[key] for key in (
    "name", "version", "description", "author", "homepage", "repository", "license", "keywords"
)}
write_json(plugin / ".cursor-plugin/plugin.json", {
    **manifest,
    "displayName": source["interface"]["displayName"],
    "logo": source["interface"]["logo"],
    "skills": "./skills/",
    "mcpServers": "./mcp.json",
})
# Cursor and Claude use the HTTP 401 challenge for workspace OAuth.
server = json.loads(Path(".github/claude-plugin/mcp.json").read_text())["mcpServers"]["cookiy"]
write_json(plugin / "mcp.json", {"mcpServers": {"cookiy": {"url": server["url"]}}})
