#!/usr/bin/env bash
# Reuse the validated remote skill without exposing another SKILL.md on main.
set -euo pipefail

out=${1:?Pass an empty directory for the Claude plugin}
mkdir -p "$out"
mkdir "$out/.claude-plugin"
archive=$(python3 openai/build.py)
unzip -q "$archive" 'skills/*' assets/logo.png LICENSE -d "$out"
cp .github/claude-plugin/README.md "$out/"

# Only portable metadata and the endpoint belong in Claude's manifests.
jq -s '(.[0] | {
  name, displayName: .interface.displayName, description, author, homepage,
  repository, license, keywords,
  icon: .interface.logo,
  supportUrl: .interface.supportURL,
  privacyPolicyUrl: .interface.privacyPolicyURL,
  termsOfServiceUrl: .interface.termsOfServiceURL
}) + .[1]' openai/plugin.json .github/claude-plugin/listing.json > "$out/.claude-plugin/plugin.json"
jq '{mcpServers: {cookiy: {type: "http", url: .mcpServers.cookiy.url}}}' openai/mcp.json > "$out/.mcp.json"

test -s "$out/skills/$(jq -er .name "$out/.claude-plugin/plugin.json")/SKILL.md"
test -s "$out/$(jq -er .icon "$out/.claude-plugin/plugin.json")"
jq -e '.version | test("^[0-9]+[.][0-9]+[.][0-9]+$")' "$out/.claude-plugin/plugin.json"
jq -e '.mcpServers.cookiy.url | startswith("https://")' "$out/.mcp.json"
