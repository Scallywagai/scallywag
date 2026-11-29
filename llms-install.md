# Installing Scallywag (for AI agents)

Scallywag is a remote MCP server. There is nothing to download or build.

1. Add a streamable HTTP MCP server named `scallywag` at `https://scallywagai.com/mcp`. For Cline, add this to `cline_mcp_settings.json`:

   ```json
   {
     "mcpServers": {
       "scallywag": {
         "type": "streamableHttp",
         "url": "https://scallywagai.com/mcp"
       }
     }
   }
   ```

2. The first request returns 401 with an OAuth challenge. Let the client open the browser so the user can sign in or create a free account. No API key is needed. If the client can't do OAuth, the user can create a key at https://scallywagai.com/account/keys and send it as an `Authorization: Bearer sw_live_…` header.
3. Check it works by calling `list_personas` with `{"query": "stern reviewer"}`. You should get a list of characters.

The tools are `list_personas` (search), `get_persona` (fetch a character's prompt by slug) and `random_persona`. A character changes how the agent talks, never what it's allowed to do. For a new character every session, use `https://scallywagai.com/mcp/random` instead.
