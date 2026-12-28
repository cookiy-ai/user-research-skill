#!/usr/bin/env bash
# Package the shared MCP skill directly for the Claude directory.
set -euo pipefail

out=${1:?Pass an empty directory for the Claude plugin}
mkdir -p "$out"
mkdir "$out/.claude-plugin"
python3 plugins/remote_skill.py "$out"
cp .github/claude-plugin/README.md "$out/"

# Only portable metadata belongs in Claude's plugin manifest.
jq -s '(.[0] | {
  name, displayName: .interface.displayName, description, author, homepage,
  repository, license, keywords,
  icon: .interface.logo,
  supportUrl: .interface.supportURL,
  privacyPolicyUrl: .interface.privacyPolicyURL,
  termsOfServiceUrl: .interface.termsOfServiceURL
}) + .[1]' openai/plugin.json .github/claude-plugin/listing.json > "$out/.claude-plugin/plugin.json"
# Claude uses an HTTP 401 challenge for sign-in. Keep OpenAI's tool-level challenge on /mcp.
cp .github/claude-plugin/mcp.json "$out/.mcp.json"

test -s "$out/skills/$(jq -er .name "$out/.claude-plugin/plugin.json")/SKILL.md"
test -s "$out/$(jq -er .icon "$out/.claude-plugin/plugin.json")"
jq -e '.version | test("^[0-9]+[.][0-9]+[.][0-9]+$")' "$out/.claude-plugin/plugin.json"
jq -e '.mcpServers.cookiy.url | startswith("https://") and endswith("/mcp/claude")' "$out/.mcp.json"
