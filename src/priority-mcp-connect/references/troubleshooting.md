# Troubleshooting

## "Connection to server failed" (before any Priority login screen)
1. Diagnose first: have the user open the MCP URL in a normal browser tab.
   - `{"error":"Missing authentication"}` → server is live and knows the tenant. The problem is on the Claude side — almost always the **missing OAuth Client ID** in Advanced settings. Fix per SKILL.md Phase 3.1 step 5.
   - 404 / not found → wrong tenant or host, or MCP not enabled for this tenant. Recheck the URL; if it's correct, contact Priority support (references/support-messages.md, "MCP not enabled").
2. Then check for pop-up blocking, try the browser instead of Desktop (or vice versa), or an incognito window.

## "Add custom connector" button is missing
- Claude Free plan → needs a paid plan.
- Team/Enterprise → admin-only. Ask the workspace admin to add it in **Admin settings** (org-level), or to grant connector permissions.

## Admin added the connector but the user doesn't see it
- Admin added it in their **personal** settings instead of Admin settings → re-add at org level.
- Connector added but not **enabled** for users, or restricted to a group → admin enables it.
- Sync delay → fully quit and reopen Desktop, or log out/in on web.

## Admin "connected" — does that expose data to everyone?
No. Org-level means the connector is available; each person must still log into Priority. The admin's connection applies only to their own Claude account. If the admin connected with a personal high-privilege Priority user, suggest they disconnect and reconnect with the dedicated user.

## OAuth login rejected
- Dedicated user not activated (activation link never used) → resend activation link.
- No API license on that user → assign it (Phase 2.5).
- Test that the user can log into Priority's web UI normally.

## Connected, but user can still edit data
- "Privileges according to" is set to `tabula` or another user → clear it.
- Superuser flags on the user (System Manager, Update in external tools, System/Document design) → uncheck.
- Privileges Explorer icon left on Full rather than Read-only → fix and save.
- Privileges load at login → fully log out and back in before retesting.

## Only one company appears in `companies`
Privileges are per-company. Run the Privileges Explorer for the dedicated user in the missing company, or link the user to it.

## Only "tabula" offered in the privileges field
That field is "privileges according to" (inherit from). Leave it empty; configure screen-level access in the Privileges Explorer instead.

## Numbers look too low
Default fetch limit is 100 records with no warning. Page or set an explicit limit.
