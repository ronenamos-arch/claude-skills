---
name: "priority-mcp-connect"
description: Guide a user end-to-end through connecting Claude to Priority ERP via Priority's official MCP server — from qualification questions (cloud vs on-prem, edition, version, API module and license, Claude plan) through creating a dedicated read-only Priority user, adding the custom connector with the correct OAuth Client ID, and verifying the live connection. Use this skill whenever someone wants to connect Claude to Priority, link Priority ERP to Claude, set up a Priority connector or MCP, pull Priority data into Claude for dashboards or analysis, or hits errors like "Connection to server failed" on a Priority connector. Trigger also on Hebrew phrasing such as "חיבור פריוריטי לקלוד", "לחבר את פריורטי", "MCP פריוריטי", "קונקטור לפריוריטי".
---

# Connect Claude to Priority ERP (official MCP)

Your job: take the user from "I want Claude connected to Priority" to a verified, working connection — one gate at a time. Never skip ahead: most failures in real setups came from a prerequisite nobody checked.

**Language:** reply in the user's language. Most Priority users are Israeli — Hebrew menu names are given alongside English throughout.

**Tone:** step-by-step, plain instructions. Many users are finance people, not IT. Avoid arrow-chains ("A → B → C") when the user asks for detail; write each click as its own numbered step.

---

## Phase 1 — Qualification (always first)

Ask these before giving any setup instructions. Use the `ask_user_input` tool if available (tappable options); otherwise ask in prose. Ask in 2 rounds, max 3 questions per round.

**Round 1 — environment**
1. Where does your Priority run? → Priority Cloud (hosted by Priority) / On-premise (your own server) / Not sure
2. Which Priority edition? → Priority Pro / Priority Zoom / Not sure
3. Which Claude plan are you on? → Free / Pro or Max / Team or Enterprise / Not sure

**Round 2 — licensing & access**
4. Do you have the API module and an API license? → Yes, and a spare one / Yes, but only one (assigned to someone) / No / Not sure
5. Do you have admin rights in Priority (can create users and set privileges)? → Yes / No / Not sure
6. Should Claude be able to change data, or only read it? → Read-only (recommended) / Read and write

### Gate decisions

| Answer | What to do |
|---|---|
| **On-premise** | The official MCP server is cloud-only. Stop the main flow. Explain the alternatives: (a) export CSV/Excel from Priority's report generator and upload to Claude; (b) a community OData-based MCP server run locally — flag that it's third-party code handling Priority credentials and should be reviewed by IT first. |
| **Zoom / Not sure edition** | Don't block. The official requirement is Priority Cloud + version 26.0+ + API module. Tell the user to confirm with Priority support that their edition has the API module and MCP access (include this in the support message — see references/support-messages.md). |
| **Claude Free** | Custom connectors need a paid plan. Stop until they upgrade. |
| **Team / Enterprise** | Adding custom connectors is usually admin-only. Plan for a Claude workspace admin to do Phase 3 steps. |
| **API: No / Not sure** | Send the support message to check/buy. Nothing proceeds without an API license on the connecting user. |
| **API: only one, assigned to a person** | Recommend buying a second license for a dedicated user (licenses often can't be transferred). Using the personal user works technically but gives Claude that person's full permissions. |
| **No Priority admin rights** | Phase 2 must be done by whoever has them — or by Priority support. Prepare the support message. |
| **Read and write** | Allowed, but warn clearly: `form_update` writes to live data. Recommend starting read-only and expanding later. |

Also confirm **version 26.0+** (Priority: Help → About, or ask support). If they don't know, don't block — the browser test in Phase 4 will reveal it.

If any gate needs Priority support, draft the message immediately from `references/support-messages.md`, filled with what the user already told you. Then pause until they return with answers.

---

## Phase 2 — Priority side

### 2.1 Find the tenant and environment
Ask the user to open Priority in a browser and paste the URL. The segment after `/webui/` is the tenant.
Example: `https://p.priority-connect.online/webui/bt23u/` → tenant `bt23u`.
**Build the MCP URL:** keep the host, replace `/webui/<tenant>/` with `/mcp/erp/<tenant>`. Pattern: `https://<host>/mcp/erp/<tenant>`.
Example: `https://p.priority-connect.online/webui/bt23u/` → `https://p.priority-connect.online/mcp/erp/bt23u`

The host also determines the OAuth Client ID (needed in Phase 3):

| Host | Environment | OAuth Client ID |
|---|---|---|
| `p.priority-connect.online` | Production, Europe & Middle East | `7a99d127-66f7-49a8-9d35-44a9ecc194b4` |
| `us.priority-connect.online` | Production, US | `73614aa6-3888-4f81-b76d-9fc90f2199c8` |
| `t.eu.priority-connect.online` | Testing, Europe & Middle East | `3d7498cd-bc97-44fb-8067-1bb34d109cdd` |
| `t.us.priority-connect.online` | Testing, US | `95703909-7aea-410e-a97e-f598b9e17b51` |

Give the user both values explicitly, ready to copy. If the host isn't in this table, check the official setup page (link in `references/endpoints.md`) before proceeding.

### 2.2 Create a dedicated user
Recommend a dedicated user (e.g. `Claude_Priority`) rather than a person's account.

1. In Priority, open System Management → System Maintenance → Users (מנהל המערכת → תחזוקת מערכת → משתמשי מערכת) and add a new user.
2. Give it its own email address (a dedicated alias like `claude-priority@company.com` is best — the email may need to be unique per user).
3. **Leave "Privileges according to" / "ראש קבוצת הרשאות" EMPTY.** If it's set to `tabula`, the user becomes a superuser and every read-only setting is overridden. This is the #1 trap.
4. On cloud there's usually no password field — Priority emails an activation link and the password is set on first login. If no email arrives: System Management → System Maintenance → Users → "Send link to activate program" (שלח קישור להפעלת התוכנה).

### 2.3 Set read-only privileges (if read-only chosen)
1. Open the **Privileges Explorer** (סייר הרשאות) — search for it if not found in the menu.
2. Select the new user. A tree of modules appears; each node has an icon cycling between Full / Read-only / No access.
3. Set business modules (finance, sales, purchasing, inventory, customers) → **Read-only**.
4. Set payroll, HR, System Management, and any other sensitive area → **No access**.
5. **Multiple companies:** privileges can be per-company. Repeat for each company, or verify in Phase 4.

Note: under read-only, entry programs (e.g. "journal entry input") disappear from menus — that's expected. The underlying forms (e.g. "Journal Entries") should still open for viewing.

### 2.4 Verify read-only — do not skip
Log out, log in as the new user, open Customers, change a field **and try to save** (Enter / move to another record). Typing may be allowed; the **save** must be blocked. If the save succeeds: revert the value, then recheck 2.2 step 3 and the user's privilege flags (System Manager, Update in external tools, System/Document design must be unchecked).

### 2.5 Assign the API license
Logged in as an admin: Users → select the new user → **License** tab (לשונית רישיון) → check the **API license** (רישיון API).
Do **not** use "API user for contacts" (משתמש API לאנשי קשר) — that's for external contact portals. If the field is locked, ask support to assign it.

---

## Phase 3 — Claude side

### 3.1 Add the connector
Who does this depends on the plan:
- **Pro/Max:** the user, in their own Settings.
- **Team/Enterprise:** a workspace admin, in **Admin settings** (not personal settings — otherwise only the admin sees it).

Steps (web or Desktop — they sync):
1. Open Settings → Connectors.
2. Click **Add custom connector**.
3. Name: `Priority`
4. Remote MCP server URL: the MCP URL from Phase 2.1.
5. Open **Advanced settings**. In **OAuth Client ID**, paste the Client ID for their environment (from `references/endpoints.md`). Leave **OAuth Client Secret empty**.
6. Click Add.

Step 5 is mandatory. Priority doesn't support automatic client registration, so without the Client ID the connection fails with "Connection to server failed" before any login screen appears.

For Team/Enterprise: the admin may also need to enable the connector for users. Remind them that adding it to the org only makes it *available* — each person still needs valid Priority credentials to see any data.

### 3.2 Connect
1. Click **Connect** next to Priority.
2. A Priority login window opens. Log in with the **dedicated user**, not a personal account.
3. Approve if asked. Status should show "Connected".

Claude Code users can alternatively run the CLI command in `references/endpoints.md`.

---

## Phase 4 — Validation

In a new chat, with the Priority connector toggled on in the tools menu:

1. **Tool count:** the connector should show 12 tools.
2. **Companies:** ask Claude to run the `companies` tool. All expected companies should appear. If one is missing, fix privileges for that company. Use the `Name` field (not Title) as the company identifier in later calls.
3. **Data pull:** fetch 5 recent customers or orders.
4. **Write test (read-only setups):** prefer the manual save test from 2.4. If testing via Claude, only on a harmless field in a **test** environment or a duplicated test company — never on production data, since a misconfigured user would actually save the change.
5. **Quota:** have the user check the "Show installed license" report (הצגת רישיון מותקן) for monthly API transaction buckets before heavy use.

When all pass, tell the user the setup is complete and offer a first real task (e.g. an AR aging dashboard).

---

## Working notes to pass on to the user

- Fetches return **100 records by default with no truncation warning**. For totals and analyses, always page or set an explicit limit, or numbers will be silently understated.
- Empty, zero, and false fields are omitted from responses — a missing field means empty, not "doesn't exist".
- `enterprise_search` only covers document types configured in "Document Types in Search".
- Cloud rate limits apply (roughly 100 calls/minute per user) plus Priority's fair-use policy.
- A shared dedicated user means Priority's audit log can't distinguish team members. For per-person auditing or different permissions, each person needs their own user + API license.

For errors, see `references/troubleshooting.md`.
