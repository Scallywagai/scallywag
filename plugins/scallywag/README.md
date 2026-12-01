# Scallywag

Personalities for your coding agent, from [scallywagai.com](https://scallywagai.com): a stern reviewer, a calm incident lead, a theatrical tutor and more. Ask for one ("grab a stern personality from Scallywag") and your agent adopts that character's voice for the session. A character changes how your agent talks, never what it's allowed to do.

## What it installs

- **The Scallywag MCP server** at `https://scallywagai.com/mcp`, with three read-only tools: `list_personas` (search the characters), `get_persona` (fetch one character's prompt) and `random_persona` (pick one at random).
- **A skill** that tells your agent when and how to use those tools.

## Signing in

The server uses OAuth. The first time a tool is used, your agent tool opens a browser so you can sign in to Scallywag. Accounts are free.

## What gets sent

The plugin runs no local code. Your agent calls the MCP server over HTTPS, sending the tool arguments (search words, filters, a character's name) with your sign-in token. Scallywag records which tools were called and which characters were served, to see what people use; it never receives your code or conversation. See the [Privacy Policy](https://scallywagai.com/privacy) and [Terms](https://scallywagai.com/terms).

## Support

Open an issue at [github.com/Scallywagai/scallywag](https://github.com/Scallywagai/scallywag/issues) or email support@scallywagai.com.
