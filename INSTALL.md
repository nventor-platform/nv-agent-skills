# Install a NVENTOR workflow

For web and desktop Claude, follow [Claude setup](CLAUDE-SETUP.md). Install only the connections the user selects. Keep credentials in the client's private configuration. Never copy a key or token into chat, a project or a skill.

## Claude Code

Add the marketplace once.

```text
/plugin marketplace add nventor-platform/nv-agent-skills
```

- For Patent Research use `/plugin install nventor@nventor` with the existing `NVENTOR_API_KEY` environment variable. The research plugin uses the variable in its header. Users without a key can connect via OAuth using the manual setup below.
- For NVENTOR Agent use `/plugin install nventor-agent@nventor` and authorize the server with your NVENTOR account. The Agent connection accepts OAuth only.

## Manual installation in an MCP client

Add a Streamable HTTP server with the selected URL. Use the client's own OAuth sign-in flow. In an Agent Skills client, copy the corresponding folder into the client's skills directory, preserving the references. Check existing files for local changes first.

| Workflow | Server | Skill folder |
| --- | --- | --- |
| Patent Research | `https://api.nventor.io/mcp` | `skills/prior-art` |
| NVENTOR Agent | `https://nventor.io/mcp` | `agent/skills/nventor-agent` |

If the client only supports API keys, use Patent Research with a privately configured `X-API-Key` header. Do not fall back to legacy HTTP search endpoints.

## Verify and remove

Use the [no-search checks](CLAUDE-SETUP.md#check-without-spending-a-search). Patent Research exposes `search_patents`, `lookup_patent`, `fetch_patent_text`, `get_citations` and `validate_query`. Agent exposes `prepare_assessment` and `get_assessment`. No draft, patent search or credit is needed for a connection check.

To remove one workflow, disconnect that server and disable its corresponding plugin or skill. Saved NVENTOR reports remain in your account.

## Build upload files

From the repository root, run `python3 scripts/package-skills.py /path/to/output`. Each ZIP contains only the selected skill folder and its Markdown references. The connector itself is configured separately.
