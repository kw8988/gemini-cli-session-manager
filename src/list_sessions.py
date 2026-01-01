#!/usr/bin/env python3
import glob
import json
import hashlib
import os
import sys
from datetime import datetime, timedelta

# ==========================================
# USER CONFIGURATION
# ==========================================
KNOWN_PATHS = [
    "/",
    os.path.expanduser("~"),
]
# ==========================================

def get_project_map():
    hash_to_path = {}
    for path in KNOWN_PATHS:
        p = path
        if len(p) > 1 and p.endswith("/"):
            p = p[:-1]
        hash_object = hashlib.sha256(p.encode())
        hex_dig = hash_object.hexdigest()
        hash_to_path[hex_dig] = path
    return hash_to_path

def get_session_files():
    gemini_tmp_dir = os.path.expanduser("~/.gemini/tmp")
    search_pattern = os.path.join(gemini_tmp_dir, "*", "chats", "*.json")
    files = glob.glob(search_pattern)
    files.sort(key=os.path.getmtime, reverse=True)
    return files

def parse_session(file_path, project_map):
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
            
        session_id = data.get("sessionId", "")
        if not session_id:
            filename = os.path.basename(file_path)
            parts = filename.replace(".json", "").split("-")
            session_id = parts[-1]

        timestamp_str = data.get("startTime", "")
        try:
            dt_utc = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
            dt_local = dt_utc.astimezone() 
            date_display = dt_local.strftime("%Y-%m-%d %H:%M")
        except:
            date_display = timestamp_str[:16]

        project_hash = data.get("projectHash", "")
        full_path = project_map.get(project_hash, "")
        
        if full_path:
            parts = full_path.split(os.sep)
            if len(parts) > 3:
                project_display = ".../" + parts[-1]
            else:
                project_display = full_path
        else:
            project_display = project_hash[:8] + "..."

        # --- EXTRACT SUMMARY ---
        # 1. Try the official 'summary' field first (matches built-in CLI)
        summary = data.get("summary", "")
        
        # 2. Fallback: Find first user message (Initial Query)
        initial_query = ""
        messages = data.get("messages", [])
        for msg in messages:
            if msg.get("type") == "user":
                content = msg.get("content", "")
                if isinstance(content, str) and content.strip():
                    initial_query = content.replace("\n", " ").strip()
                    break
        
        # If no official summary, use the initial query
        if not summary:
            summary = initial_query
        
        # Truncate summary for table display
        if len(summary) > 60:
            summary = summary[:57] + "..."
            
        return {
            "date": date_display,
            "project": project_display,
            "id": session_id,
            "summary": summary
        }

    except Exception:
        return None

def main():
    show_all = "--all" in sys.argv
    project_map = get_project_map()
    files = get_session_files()
    
    if not files:
        print("No Gemini CLI sessions found in ~/.gemini/tmp")
        return

    # Header
    print(f"{ 'DATE':<18} | { 'PROJECT':<25} | { 'ID':<38} | { 'SUMMARY'}")
    print("-" * 140)
    
    count = 0
    for file_path in files:
        session = parse_session(file_path, project_map)
        if session:
            print(f"{session['date']:<18} | {session['project']:<25} | {session['id']:<38} | {session['summary']}")
            count += 1
            if not show_all and count >= 20: 
                break
    
    if not show_all and count >= 20:
        print("-" * 140)
        print(f"Showing 20 of {len(files)} sessions. Use '--all' to see the full list.")

if __name__ == "__main__":
    main()