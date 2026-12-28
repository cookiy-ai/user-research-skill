"""Read the Cursor-ready MCP skill for the OpenAI and Claude packages."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "cookiy-user-research"
PLUGIN = ROOT / "plugins" / NAME
SKILL = Path("skills") / NAME


def shared_files():
    # This marker keeps the MCP skill out of standalone skills CLI discovery.
    # Remove only that marker when packaging for other clients.
    instructions = (PLUGIN / SKILL / "SKILL.md").read_bytes()
    header = b'---\nmetadata:\n  internal: "true"\n'
    if not instructions.startswith(header + f"name: {NAME}\n".encode()):
        raise ValueError("Check the MCP skill name and standalone discovery marker")
    files = {
        "assets/logo.png": (PLUGIN / "assets/logo.png").read_bytes(),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
        f"{SKILL}/SKILL.md": b"---\n" + instructions[len(header):],
    }
    for path in sorted((PLUGIN / SKILL / "references").rglob("*.md")):
        files[path.relative_to(PLUGIN).as_posix()] = path.read_bytes()

    for ref in re.findall(r"\]\((references/[^)]+)\)", instructions.decode()):
        if f"{SKILL}/{ref}" not in files:
            raise ValueError(f"Missing reference {ref}")
    for path, data in files.items():
        if not data or (path.endswith(".md") and re.search(
            rb"\b(npm|npx|curl|save-token)\b|cookiy[- ]cli|checkout_url", data, re.I
        )):
            raise ValueError(f"Check empty file or local execution instructions in {path}")
    return files


if __name__ == "__main__":
    output = Path(sys.argv[1])
    for name, content in shared_files().items():
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
