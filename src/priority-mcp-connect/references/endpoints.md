# Priority MCP endpoints and OAuth Client IDs

Source: Priority Developer Portal, MCP Setup & Configuration (https://prioritysoftware.github.io/mcp/setup/). If a connection fails with a correct-looking setup, re-check this page — values may change.

| Environment | Priority web URL host | MCP URL | OAuth Client ID |
|---|---|---|---|
| Production — Europe & Middle East | `p.priority-connect.online` | `https://p.priority-connect.online/mcp/erp/<tenant>` | `7a99d127-66f7-49a8-9d35-44a9ecc194b4` |
| Production — US | `us.priority-connect.online` | `https://us.priority-connect.online/mcp/erp/<tenant>` | `73614aa6-3888-4f81-b76d-9fc90f2199c8` |
| Testing — Europe & Middle East | `t.eu.priority-connect.online` | `https://t.eu.priority-connect.online/mcp/erp/<tenant>` | `3d7498cd-bc97-44fb-8067-1bb34d109cdd` |
| Testing — US | `t.us.priority-connect.online` | `https://t.us.priority-connect.online/mcp/erp/<tenant>` | `95703909-7aea-410e-a97e-f598b9e17b51` |

Tenant = the path segment after `/webui/` in the user's Priority URL.

## Prerequisites (official)
- Priority Cloud (MCP is cloud-only)
- Priority ERP 26.0 or above
- API module enabled, with available transaction buckets
- User with appropriate permissions and an assigned API license
- OAuth2 (Claude) or a Personal Access Token (other clients)

## Claude Code CLI alternative (EU production example)
```
claude mcp add-json priority-mcp '{
  "type": "http",
  "url": "https://p.priority-connect.online/mcp/erp/<tenant>",
  "oauth": {
    "clientId": "7a99d127-66f7-49a8-9d35-44a9ecc194b4",
    "callbackPort": 53708,
    "authServerMetadataUrl": "https://p.priority-connect.online/mcp/erp/.well-known/oauth-authorization-server"
  }
}'
```
For other environments, swap both the host and the Client ID.

## The 12 tools
Discovery: `companies`, `entity_search`, `form_columns`, `form_tree`
Data: `form_fetch`, `form_update` (writes to live data)
Procedures: `procedure_start`, `procedure_continue`
Search: `enterprise_search`
Reference: `help`, `skill_list`, `skill_fetch`
