---
name: session-wrapup
description: Comprehensive session lifecycle and memory manager for AI pair programming. Handles: (1) Zero cold-start bootstrap at session start via PROJECT_MEMORY.md; (2) End-of-session persistent memory logging (Two-Tier Architecture Decision Record); (3) Safe, dry-run-first cleanup of dead files, temporary screenshots, test scrapings, and scratch scripts; (4) Auto-compaction of session history to prevent token bloat. Trigger whenever the user asks for 'session cleanup', 'clean session', 'wrap up', 'סיום סשן', 'נקה קבצים', 'עדכן זיכרון', or starts a new session in any workspace.
---

# Session Wrapup & Living Memory Manager

> `<SKILL_DIR>` is the folder where this skill is installed (the folder that contains this SKILL.md), for example `~/.claude/skills/session-wrapup` on macOS/Linux or `%USERPROFILE%\.claude\skills\session-wrapup` on Windows. Use `python3` instead of `python` where needed.

This skill bridges the gap between ephemeral LLM sessions and production engineering continuity. It turns every session into a self-documenting, clean, and regression-free development cycle.

```mermaid
graph TD
    A["Start of Session<br/>Read PROJECT_MEMORY.md"] --> B["Active Work & Pair Programming"]
    B --> C["End of Session Trigger<br/>'wrap up' / 'סיום סשן'"]
    C --> D["Phase 1: Update PROJECT_MEMORY.md<br/>Append micro-log + refresh Living Truth"]
    D --> E["Phase 2: Dead File Audit<br/>Run scan (Dry-Run), present candidate table"]
    E --> F["Phase 3: User Approval<br/>Wait for explicit 'yes' before deleting"]
    F --> G["Phase 4: Auto-Compaction Check<br/>If log > 5-10 entries, archive & compact"]
```

---

## 🚀 1. Start of Session: Zero Cold-Start Bootstrap

At the start of **any** new session in a repository:
1. **Check for `PROJECT_MEMORY.md`** at the project root.
2. If it exists:
   - Read the **Living Source of Truth (Top Section)**: Tech stack, production URLs, and non-negotiable rules.
   - Read the **Latest Session Entry** from the Session History.
   - Ground your plan in these rules to prevent regressions (e.g., don't re-introduce removed forms, don't violate Tailwind v3 vs v4 CSS patterns).
3. If it does not exist:
   - Propose initializing `PROJECT_MEMORY.md` from the template in `<SKILL_DIR>/templates/PROJECT_MEMORY.template.md`.

---

## 🏁 2. End of Session Protocol (Step-by-Step)

When the user says *"אנחנו מסיימים"*, *"wrap up"*, *"run cleanup"*, or *"סיום סשן"*:

### Phase 1: Update `PROJECT_MEMORY.md`
1. Locate or create `PROJECT_MEMORY.md` at the workspace root.
2. **Prepend a new micro-entry** under `## 📜 Session History (Reverse Chronological)`:
   ```markdown
   ### [YYYY-MM-DD] Session: [Concise Title]
   - **Goal**: [1 sentence goal]
   - **What Was Done**:
     - [Key achievement 1]
     - [Key achievement 2]
   - **Architectural Decisions & Gotchas**:
     - [Important decision made or bug fixed]
   - **Key Files Modified**:
     - `path/to/file`
   - **Next Steps / Pending**:
     - [ ] [Remaining task]
   ```
3. **Review Top Section (Living Source of Truth)**:
   - If a permanent lesson or architectural rule was learned today (e.g., "SmartBee checkout buttons must route directly with `target='_blank'`"), add it to **Section 3: Non-Negotiable Rules & Lessons Learned**.

---

### Phase 2: Dead & Temporary File Audit (Dry-Run First)

**Rule: NEVER delete files without explicit user approval.**

1. Run the scan command via Python helper:
   ```powershell
   python "<SKILL_DIR>/scripts/clean_session.py" --scan
   ```
   Or scan the directory for patterns:
   - Visual test screenshots (`crop_*.png`, `verify_*.png`, `compare_*.png`, `sec*_*.png`, `final_live_*.png`, `vercel_*.png`, `ref_*.png`).
   - Temporary debug scripts (`check_*.py`, `verify_*.py`, `test_*.js`, `update_*.py`).
   - Web scrapes & hash dumps (`*.css` hex dumps, `*.html` scrape dumps, `*.tmp`, `*.bak`).
2. **Present a clean Markdown table** to the user:
   - File name, size, and category.
   - Total files and total disk space.
   - Explicit confirmation of protected files (Source code, Git repos, `.env`, `.docx`, `.xlsx` are untouched).
3. **Ask the user for explicit confirmation**:
   > *"האם לאשר מחיקה של [X] הקבצים הזמניים הללו? ענה 'yes' כדי לבצע."*

---

### Phase 3: Non-Destructive Execution

Once the user approves:
1. Run the deletion:
   ```powershell
   python "<SKILL_DIR>/scripts/clean_session.py" --execute
   ```
2. Confirm the number of files deleted and space reclaimed.

---

### Phase 4: Auto-Compaction Trigger (Every 5–10 Sessions)

If `PROJECT_MEMORY.md` has accumulated more than 5–8 session entries:
1. Promote all reusable decisions and rules into the **Top Section**.
2. Run compaction to keep only the **3 most recent sessions** in the active log:
   ```powershell
   python "<SKILL_DIR>/scripts/clean_session.py" --compact
   ```
3. This prevents token bloat and keeps the file lightweight (~100–150 lines), costing minimal tokens while retaining 100% of the project's institutional memory.
