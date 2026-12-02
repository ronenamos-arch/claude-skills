# PROJECT_MEMORY.md — Living Architecture & Session Log
> This file is the single source of truth for AI agents and developers across sessions.
> It prevents regressions, saves context tokens, and guarantees zero cold-starts.

---

## 🏛️ Living Source of Truth (Top Section ~20%)

### 1. Project Purpose & Scope
- **Core Mission**: [Brief 1-2 sentence description of the project]
- **Primary Live URLs**:
  - Production: `[https://...]`
  - Staging/Local: `[http://localhost:3000]`

### 2. Core Tech Stack & Architecture
- **Framework**: [e.g., Next.js 16 (Turbopack), React 19, Tailwind CSS v3]
- **Key Integrations**: [e.g., Supabase, SmartBee Checkout, Vercel]
- **Key Directories**:
  - `[path/to/main]`: Description

### 3. Non-Negotiable Rules & Lessons Learned
> Critical invariants that must NEVER be violated or regressed by future AI sessions.
- [Rule 1]: e.g., "Always use SmartBee direct link with target='_blank' on checkout buttons."
- [Rule 2]: e.g., "Do not use Tailwind arbitrary opacity on CSS variables without fallback in CSS."
- [Rule 3]: e.g., "Verify all changes with visual inspection before finalizing."

---

## 📜 Session History (Reverse Chronological)

### [YYYY-MM-DD] Session: [Short Title]
- **Goal**: [What was the objective?]
- **What Was Done**:
  - [Action 1]
  - [Action 2]
- **Key Architectural Decisions & Gotchas**:
  - [Decision / Gotcha discovered]
- **Files Modified / Created**:
  - `[path/to/file]`
- **Next Steps & Pending Items**:
  - [ ] [Next task]
