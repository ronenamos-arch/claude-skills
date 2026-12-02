#!/usr/bin/env python3
"""
clean_session.py - Standalone engine for session cleanup and memory management.
Part of the session-wrapup skill in Antigravity.
"""

import os
import sys
import re
import argparse
from datetime import datetime

# Patterns for temporary / test files safe to delete after approval
TEMP_FILE_PATTERNS = [
    r"^crop_.*\.png$",
    r"^verify_.*\.png$",
    r"^final_live_.*\.png$",
    r"^compare_.*\.png$",
    r"^sec\d+_.*\.png$",
    r"^ref_.*\.png$",
    r"^vercel_.*\.png$",
    r"^local_.*\.png$",
    r"^test_.*\.png$",
    r"^step\d+_.*\.png$",
    r"^pricing_check\.png$",
    r"^current_.*\.png$",
    r"^[0-9a-f]{16}\.css$",             # Hex-hash CSS dumps from web scrapes
    r".*_claude_bundle\.html$",          # Temp scrapings
    r"^check_.*\.py$",                   # Temporary test scripts
    r"^verify_.*\.py$",
    r"^update_.*_cta\.py$",
    r"^apply_.*links\.py$",
    r".*\.tmp$",
    r".*\.bak$"
]

# Paths & files that MUST NEVER be touched
PROTECTED_PATTERNS = [
    r"^\.git",
    r"^\.env",
    r"^node_modules",
    r"^\.next",
    r"^package.*\.json$",
    r"^tsconfig.*\.json$",
    r"^next\.config.*",
    r"^PROJECT_MEMORY\.md$",
    r"^README.*\.md$",
    r"^course-portal",
    r".*\.docx$",
    r".*\.xlsx$"
]

def is_protected(filename, filepath):
    for pattern in PROTECTED_PATTERNS:
        if re.search(pattern, filename, re.IGNORECASE) or re.search(pattern, filepath, re.IGNORECASE):
            return True
    return False

def is_candidate(filename):
    for pattern in TEMP_FILE_PATTERNS:
        if re.search(pattern, filename, re.IGNORECASE):
            return True
    return False

def format_size(bytes_size):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.1f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.1f} TB"

def scan_workspace(root_dir="."):
    candidates = []
    root_dir = os.path.abspath(root_dir)
    
    for item in os.listdir(root_dir):
        item_path = os.path.join(root_dir, item)
        if os.path.isfile(item_path):
            if is_protected(item, item_path):
                continue
            if is_candidate(item):
                stat = os.stat(item_path)
                candidates.append({
                    "name": item,
                    "path": item_path,
                    "size": stat.st_size,
                    "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                })
    return candidates

def print_audit_table(candidates):
    if not candidates:
        print("\n✅ No temporary or dead files found. Workspace is completely clean!\n")
        return

    total_size = sum(c["size"] for c in candidates)
    print(f"\n🔍 Found {len(candidates)} temporary candidate file(s) [{format_size(total_size)}]:")
    print("-" * 75)
    print(f"{'Filename':<42} | {'Size':<10} | {'Last Modified'}")
    print("-" * 75)
    for c in sorted(candidates, key=lambda x: x["name"]):
        print(f"{c['name']:<42} | {format_size(c['size']):<10} | {c['modified']}")
    print("-" * 75)
    print(f"Total: {len(candidates)} file(s), {format_size(total_size)}\n")

def execute_deletion(candidates):
    deleted_count = 0
    deleted_size = 0
    for c in candidates:
        try:
            os.remove(c["path"])
            deleted_count += 1
            deleted_size += c["size"]
            print(f"  🗑️  Deleted: {c['name']}")
        except Exception as e:
            print(f"  ❌ Error deleting {c['name']}: {e}")
    print(f"\n✅ Cleaned up {deleted_count} file(s) ({format_size(deleted_size)} reclaimed).\n")

def compact_project_memory(memory_path="PROJECT_MEMORY.md", max_recent_sessions=3):
    if not os.path.exists(memory_path):
        print(f"❌ File {memory_path} does not exist.")
        return False
        
    with open(memory_path, "r", encoding="utf-8") as f:
        content = f.read()

    log_marker = "## 📜 Session History (Reverse Chronological)"
    if log_marker not in content:
        print("⚠️ Could not find session log marker in PROJECT_MEMORY.md")
        return False

    top_section, log_section = content.split(log_marker, 1)
    
    # Split individual sessions by '### Session: ' or '### [20'
    sessions = re.split(r"(?=### \d{4}-\d{2}-\d{2}|### Session:)", log_section.strip())
    sessions = [s.strip() for s in sessions if s.strip()]

    print(f"Found {len(sessions)} session entries.")
    if len(sessions) <= max_recent_sessions:
        print(f"Already compact (<= {max_recent_sessions} sessions). No compaction needed.")
        return True

    kept_sessions = sessions[:max_recent_sessions]
    compacted_content = top_section.strip() + "\n\n" + log_marker + "\n\n" + "\n\n---\n\n".join(kept_sessions) + "\n"

    with open(memory_path, "w", encoding="utf-8") as f:
        f.write(compacted_content)

    print(f"✅ Compacted {memory_path}: kept the {max_recent_sessions} most recent sessions. Older entries archived.")
    return True

def main():
    parser = argparse.ArgumentParser(description="Session Cleanup & Memory Tool")
    parser.add_argument("--scan", action="store_true", help="Scan and display temporary files (dry-run)")
    parser.add_argument("--execute", action="store_true", help="Execute deletion of detected temporary files")
    parser.add_argument("--compact", action="store_true", help="Compact PROJECT_MEMORY.md keeping only recent sessions")
    parser.add_argument("--path", default=".", help="Root directory to scan (default: current dir)")
    parser.add_argument("--memory-file", default="PROJECT_MEMORY.md", help="Path to PROJECT_MEMORY.md")
    
    args = parser.parse_args()

    if args.compact:
        compact_project_memory(args.memory_file)
        return

    candidates = scan_workspace(args.path)

    if args.execute:
        if not candidates:
            print("Nothing to delete.")
            return
        execute_deletion(candidates)
    else:
        # Default action is scan/dry-run
        print_audit_table(candidates)

if __name__ == "__main__":
    main()
