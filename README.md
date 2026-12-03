# Scallywag

Personalities for your coding agent, from [scallywagai.com](https://scallywagai.com): a stern reviewer, a calm incident lead, a theatrical tutor and more. A character changes how your agent talks, never what it's allowed to do.

This repo holds the plugins and setup for agent tools. The characters themselves live on the site; the plugins fetch them when they run.

## Claude Code

```
/plugin marketplace add Scallywagai/scallywag
/plugin install scallywag@scallywag
```

Then ask for one: "grab a stern personality from Scallywag and review my last commit."

The plugin adds the Scallywag MCP server. The first time it's used, run `/mcp`, pick `scallywag` and authenticate: a browser opens so you can sign in (accounts are free).

### A new character every session

```
/plugin install scallywag-daily@scallywag
```

Draws a character at the start of every session, whatever you're working on. It needs a free account's API key:

| Variable            | What it does                                                                                                   |
| ------------------- | -------------------------------------------------------------------------------------------------------------- |
| `SCALLYWAG_API_KEY` | Required. A key from [your account](https://scallywagai.com/account/keys); a read-only key is enough.          |

Without it, the session starts as normal and Claude Code shows a one-line reminder to set it.

If Scallywag can't be reached, the session starts as normal, without a character.

## Gemini CLI

```
gemini extensions install https://github.com/Scallywagai/scallywag
```

Installs the same skill and MCP server as the Claude Code plugin. The first time it's used, run `/mcp auth scallywag` to sign in.

## Codex

```
codex plugin marketplace add Scallywagai/scallywag
```

Then install **Scallywag** from the plugin directory. Or add just the MCP server: `codex mcp add scallywag --url https://scallywagai.com/mcp`, then `codex mcp login scallywag`.

## Other tools

Scallywag is an MCP server at `https://scallywagai.com/mcp`. The first connection opens a browser to sign in.

| Tool     | Setup                                                                                                  |
| -------- | ------------------------------------------------------------------------------------------------------ |
| Cursor   | In `~/.cursor/mcp.json`: `{ "mcpServers": { "scallywag": { "url": "https://scallywagai.com/mcp" } } }` |
| VS Code  | `code --add-mcp '{"name":"scallywag","type":"http","url":"https://scallywagai.com/mcp"}'`              |
| Anything else | Add a streamable HTTP MCP server at `https://scallywagai.com/mcp`                                  |

Tools that can't sign in can use an API key instead; see [the developer docs](https://scallywagai.com/developers). For a script or report, a read-only key is enough.

## Repo layout

One plugin, `plugins/scallywag`, carries a manifest for each tool:

- `.claude-plugin/plugin.json` and `.mcp.json` for Claude Code
- `plugin.json` and `mcp.json` in the [Agent Plugins](https://agent-plugins.org) format, for Codex
- `.cursor-plugin/plugin.json` for Cursor

The repo root holds the marketplaces (`.claude-plugin/`, `.agents/plugins/`, `.cursor-plugin/`) and the Gemini CLI extension (`gemini-extension.json` and `skills/`), which has to live at the root. CI checks that the root skill matches the plugin's copy and that every manifest has the same version. `scallywag-daily` is a Claude Code SessionStart hook, so it's only in the Claude Code marketplace.

## Problems

Open an [issue](https://github.com/Scallywagai/scallywag/issues).

## License

The plugins and setup in this repo are [MIT](LICENSE). The characters they fetch from scallywagai.com aren't part of this repo and aren't covered by that license.
