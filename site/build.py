#!/usr/bin/env python3
"""
Static Site Generator for Obsidian Cours Portal
Parses markdown files and generates a zero-dependency, ultra-fast web application.
"""

import os
import re
import json

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE_DIR = os.path.join(ROOT_DIR, "site")

def extract_metadata(text, fallback_title):
    title = fallback_title
    prof = ""
    semester = ""
    credits = ""
    
    lines = text.splitlines()
    for line in lines:
        line_s = line.strip()
        if line_s.startswith("# ") and title == fallback_title:
            title = line_s[2:].strip()
            # Clean up title if it contains em-dash
            if "—" in title:
                parts = title.split("—", 1)
                title = parts[1].strip() if len(parts) > 1 else title
        elif line_s.startswith(">") and "Professeur" in line_s:
            # Extract professor if present: > Professeur : MASSOUD | ...
            m = re.search(r"Professeur\s*:\s*([^\|>]+)", line_s)
            if m and m.group(1).strip():
                prof = m.group(1).strip()
            m_sem = re.search(r"Semestre\s*([0-9])", line_s)
            if m_sem:
                semester = "Semestre " + m_sem.group(1).strip()

    return title, prof, semester

def parse_courses(level_dir, level_label):
    courses = []
    dir_path = os.path.join(ROOT_DIR, "Cours", level_dir)
    if not os.path.exists(dir_path):
        return courses

    for item in sorted(os.listdir(dir_path)):
        item_path = os.path.join(dir_path, item)
        if os.path.isdir(item_path):
            course_code = item
            notes = []
            main_note = None

            for f in sorted(os.listdir(item_path)):
                if f.endswith(".md"):
                    fp = os.path.join(item_path, f)
                    with open(fp, "r", encoding="utf-8") as fo:
                        content = fo.read()
                    
                    title, prof, sem = extract_metadata(content, f[:-3])
                    note_info = {
                        "filename": f,
                        "slug": f[:-3],
                        "title": title,
                        "content": content,
                        "size": len(content)
                    }
                    notes.append(note_info)
                    if f == course_code + ".md":
                        main_note = note_info

            if notes:
                if not main_note:
                    main_note = notes[0]
                
                # Determine course instructor / title
                c_title, c_prof, c_sem = extract_metadata(main_note["content"], course_code)
                
                courses.append({
                    "code": course_code,
                    "title": c_title if c_title != course_code else (main_note["title"] if main_note["title"] != course_code else course_code),
                    "prof": c_prof,
                    "level": level_label,
                    "notes_count": len(notes),
                    "notes": notes
                })

    return courses

def parse_timetables():
    timetables = []
    edt_dir = os.path.join(ROOT_DIR, "Emploi du temps")
    if os.path.exists(edt_dir):
        for f in ["EDT-S1.md", "EDT-S2.md"]:
            fp = os.path.join(edt_dir, f)
            if os.path.exists(fp):
                with open(fp, "r", encoding="utf-8") as fo:
                    content = fo.read()
                title, _, _ = extract_metadata(content, f[:-3])
                timetables.append({
                    "id": f[:-3],
                    "title": title,
                    "content": content
                })
    return timetables

def build_data():
    l3_courses = parse_courses("L3", "L3")
    l2_courses = parse_courses("L2", "L2")
    timetables = parse_timetables()
    
    return {
        "l3": l3_courses,
        "l2": l2_courses,
        "timetables": timetables,
        "built_at": "2026-2027"
    }

def generate_html(data):
    data_json = json.dumps(data, ensure_ascii=False)
    
    html = """<!DOCTYPE html>
<html lang="fr" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portail des Cours • ICT Yaoundé I</title>
  <meta name="description" content="Portail des cours et emploi du temps pour la Licence en Informatique - Université de Yaoundé I">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #0b0f19;
      --bg-surface: #111827;
      --bg-card: #1f2937;
      --bg-card-hover: #283548;
      --border: #374151;
      --border-focus: #6366f1;
      --text-main: #f9fafb;
      --text-muted: #9ca3af;
      --text-sub: #6b7280;
      --primary: #4f46e5;
      --primary-hover: #4338ca;
      --primary-light: rgba(99, 102, 241, 0.15);
      --accent: #10b981;
      --accent-light: rgba(16, 185, 129, 0.15);
      --warning: #f59e0b;
      --warning-light: rgba(245, 158, 11, 0.15);
      --font-sans: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
      --radius: 12px;
      --radius-sm: 8px;
    }

    html.light {
      --bg: #f8fafc;
      --bg-surface: #ffffff;
      --bg-card: #ffffff;
      --bg-card-hover: #f1f5f9;
      --border: #e2e8f0;
      --border-focus: #4f46e5;
      --text-main: #0f172a;
      --text-muted: #475569;
      --text-sub: #94a3b8;
      --primary: #4f46e5;
      --primary-hover: #4338ca;
      --primary-light: rgba(79, 70, 229, 0.08);
      --accent: #059669;
      --accent-light: rgba(5, 150, 105, 0.1);
      --warning: #d97706;
      --warning-light: rgba(217, 119, 6, 0.1);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: var(--font-sans);
      background: var(--bg);
      color: var(--text-main);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }

    /* Navbar */
    .navbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: var(--bg-surface);
      border-bottom: 1px solid var(--border);
      backdrop-filter: blur(12px);
    }
    .navbar-container {
      max-width: 1280px;
      margin: 0 auto;
      padding: 0.85rem 1.25rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      cursor: pointer;
      text-decoration: none;
      color: var(--text-main);
    }
    .brand-icon {
      width: 40px;
      height: 40px;
      border-radius: var(--radius-sm);
      background: linear-gradient(135deg, var(--primary), #818cf8);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.25rem;
      color: #fff;
      box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
    }
    .brand-text h1 {
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: -0.02em;
    }
    .brand-text p {
      font-size: 0.75rem;
      color: var(--text-muted);
    }

    .nav-search {
      flex: 1;
      max-width: 400px;
      position: relative;
    }
    .nav-search input {
      width: 100%;
      padding: 0.6rem 1rem 0.6rem 2.4rem;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      color: var(--text-main);
      font-size: 0.875rem;
      outline: none;
      transition: all 0.2s;
    }
    .nav-search input:focus {
      border-color: var(--border-focus);
      box-shadow: 0 0 0 3px var(--primary-light);
    }
    .search-icon {
      position: absolute;
      left: 0.8rem;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      pointer-events: none;
    }

    .nav-actions {
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .btn-icon {
      width: 38px;
      height: 38px;
      border-radius: var(--radius-sm);
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-main);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      font-size: 1.1rem;
      transition: all 0.2s;
    }
    .btn-icon:hover {
      background: var(--bg-card-hover);
      border-color: var(--text-sub);
    }

    /* Main Container */
    .main-content {
      flex: 1;
      max-width: 1280px;
      width: 100%;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 4rem;
    }

    /* Navigation Pills / Tabs */
    .view-tabs {
      display: flex;
      gap: 0.5rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.75rem;
      margin-bottom: 1.5rem;
      overflow-x: auto;
    }
    .tab-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.55rem 1.1rem;
      border-radius: var(--radius-sm);
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      font-size: 0.875rem;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s;
    }
    .tab-pill:hover {
      color: var(--text-main);
      background: var(--primary-light);
    }
    .tab-pill.active {
      background: var(--primary);
      color: #fff;
      border-color: var(--primary);
      box-shadow: 0 4px 12px rgba(79, 70, 229, 0.25);
    }
    .tab-pill .badge {
      font-size: 0.7rem;
      padding: 0.15rem 0.5rem;
      border-radius: 9999px;
      background: rgba(255, 255, 255, 0.2);
    }

    /* Hero / Status Banner */
    .hero-banner {
      background: linear-gradient(135deg, rgba(79, 70, 229, 0.12), rgba(16, 185, 129, 0.08));
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.5rem;
      margin-bottom: 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .hero-title h2 {
      font-size: 1.5rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 0.25rem;
    }
    .hero-title p {
      color: var(--text-muted);
      font-size: 0.9rem;
    }
    .hero-stats {
      display: flex;
      gap: 1rem;
    }
    .stat-chip {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      padding: 0.6rem 1rem;
      text-align: center;
    }
    .stat-chip .stat-num {
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--primary);
    }
    .stat-chip .stat-label {
      font-size: 0.72rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
    }

    /* Today's Schedule Card */
    .today-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.25rem;
      margin-bottom: 2rem;
    }
    .today-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
    }
    .today-header h3 {
      font-size: 1.1rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .today-classes {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 1rem;
    }
    .class-item {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-left: 4px solid var(--primary);
      border-radius: var(--radius-sm);
      padding: 1rem;
      transition: transform 0.15s, border-color 0.15s;
      cursor: pointer;
    }
    .class-item:hover {
      transform: translateY(-2px);
      border-color: var(--primary);
    }
    .class-time {
      display: inline-block;
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--primary);
      background: var(--primary-light);
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      margin-bottom: 0.5rem;
    }
    .class-code {
      font-size: 1.1rem;
      font-weight: 700;
      margin-bottom: 0.25rem;
    }
    .class-info {
      font-size: 0.8rem;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
    }

    /* Course Grid */
    .section-title {
      font-size: 1.25rem;
      font-weight: 700;
      margin-bottom: 1rem;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .course-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 1.25rem;
    }
    .course-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: all 0.2s;
      cursor: pointer;
      position: relative;
      overflow: hidden;
    }
    .course-card:hover {
      background: var(--bg-card-hover);
      transform: translateY(-3px);
      border-color: var(--border-focus);
      box-shadow: 0 10px 20px -5px rgba(0, 0, 0, 0.3);
    }
    .card-top {
      margin-bottom: 1rem;
    }
    .card-badges {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.75rem;
    }
    .code-badge {
      font-size: 0.85rem;
      font-weight: 800;
      letter-spacing: 0.05em;
      color: #fff;
      background: var(--primary);
      padding: 0.25rem 0.65rem;
      border-radius: 6px;
    }
    .count-badge {
      font-size: 0.75rem;
      color: var(--text-muted);
      background: var(--bg);
      border: 1px solid var(--border);
      padding: 0.2rem 0.55rem;
      border-radius: 9999px;
    }
    .course-title {
      font-size: 1.1rem;
      font-weight: 700;
      line-height: 1.4;
      margin-bottom: 0.5rem;
    }
    .course-prof {
      font-size: 0.825rem;
      color: var(--text-muted);
    }
    .card-footer {
      border-top: 1px solid var(--border);
      padding-top: 0.85rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.825rem;
      font-weight: 600;
      color: var(--primary);
    }

    /* Timetable Grid View */
    .timetable-controls {
      display: flex;
      gap: 0.75rem;
      flex-wrap: wrap;
      margin-bottom: 1.5rem;
      align-items: center;
    }
    .filter-btn {
      padding: 0.45rem 0.85rem;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background: var(--bg-card);
      color: var(--text-muted);
      font-size: 0.825rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }
    .filter-btn:hover {
      color: var(--text-main);
      background: var(--bg-card-hover);
    }
    .filter-btn.active {
      background: var(--accent);
      color: #fff;
      border-color: var(--accent);
    }
    .edt-table-wrap {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow-x: auto;
      margin-bottom: 2rem;
    }
    .edt-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-size: 0.875rem;
    }
    .edt-table th, .edt-table td {
      padding: 1rem 1.25rem;
      border-bottom: 1px solid var(--border);
    }
    .edt-table th {
      background: var(--bg-card);
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      font-size: 0.75rem;
      letter-spacing: 0.05em;
    }
    .edt-table tr:hover td {
      background: var(--bg-card-hover);
    }
    .edt-course-chip {
      display: inline-block;
      font-weight: 700;
      color: var(--primary);
      background: var(--primary-light);
      padding: 0.25rem 0.6rem;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.15s;
      margin-right: 0.25rem;
    }
    .edt-course-chip:hover {
      background: var(--primary);
      color: #fff;
    }

    /* Note Reader View */
    .reader-view {
      display: none;
    }
    .reader-header {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.25rem;
      margin-bottom: 1.5rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }
    .reader-title-area {
      display: flex;
      align-items: center;
      gap: 1rem;
    }
    .btn-back {
      padding: 0.5rem 0.9rem;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      color: var(--text-main);
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      transition: all 0.15s;
    }
    .btn-back:hover {
      background: var(--bg-card-hover);
      border-color: var(--text-sub);
    }
    .reader-course-meta h2 {
      font-size: 1.35rem;
      font-weight: 800;
    }
    .reader-course-meta p {
      font-size: 0.8rem;
      color: var(--text-muted);
    }

    .reader-layout {
      display: grid;
      grid-template-columns: 280px 1fr;
      gap: 1.5rem;
      align-items: start;
    }
    @media (max-width: 860px) {
      .reader-layout {
        grid-template-columns: 1fr;
      }
    }
    .chapter-sidebar {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1rem;
      position: sticky;
      top: 5rem;
    }
    .chapter-sidebar h4 {
      font-size: 0.8rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-sub);
      margin-bottom: 0.75rem;
      padding-bottom: 0.5rem;
      border-bottom: 1px solid var(--border);
    }
    .chapter-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
    }
    .chapter-link {
      padding: 0.55rem 0.75rem;
      border-radius: var(--radius-sm);
      color: var(--text-muted);
      font-size: 0.85rem;
      font-weight: 500;
      cursor: pointer;
      display: block;
      transition: all 0.15s;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .chapter-link:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
    }
    .chapter-link.active {
      background: var(--primary-light);
      color: var(--primary);
      font-weight: 700;
    }

    .markdown-card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 2rem;
      font-size: 0.95rem;
      overflow-x: auto;
    }

    /* Markdown Render Styles */
    .md-content h1 { font-size: 1.85rem; font-weight: 800; margin: 1.5rem 0 1rem; border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; }
    .md-content h2 { font-size: 1.4rem; font-weight: 700; margin: 1.4rem 0 0.8rem; color: var(--text-main); }
    .md-content h3 { font-size: 1.15rem; font-weight: 700; margin: 1.2rem 0 0.6rem; color: var(--text-main); }
    .md-content h4 { font-size: 1rem; font-weight: 600; margin: 1rem 0 0.5rem; }
    .md-content p { margin-bottom: 1rem; color: var(--text-muted); line-height: 1.7; }
    .md-content ul, .md-content ol { margin: 0 0 1rem 1.5rem; color: var(--text-muted); }
    .md-content li { margin-bottom: 0.35rem; }
    .md-content blockquote {
      border-left: 4px solid var(--primary);
      background: var(--primary-light);
      padding: 0.75rem 1rem;
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      margin-bottom: 1rem;
      color: var(--text-main);
      font-style: italic;
    }
    .md-content pre {
      background: #0d1117;
      color: #e6edf3;
      padding: 1.25rem;
      border-radius: var(--radius-sm);
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.875rem;
      margin-bottom: 1.25rem;
      border: 1px solid var(--border);
      position: relative;
    }
    .md-content code {
      font-family: var(--font-mono);
      font-size: 0.85em;
      background: var(--bg-card);
      padding: 0.2rem 0.4rem;
      border-radius: 4px;
      border: 1px solid var(--border);
      color: #f43f5e;
    }
    .md-content pre code {
      background: transparent;
      padding: 0;
      border: none;
      color: inherit;
    }
    .md-content table {
      width: 100%;
      border-collapse: collapse;
      margin: 1.25rem 0;
    }
    .md-content table th, .md-content table td {
      border: 1px solid var(--border);
      padding: 0.75rem 1rem;
      text-align: left;
    }
    .md-content table th {
      background: var(--bg-card);
      font-weight: 700;
    }
    .md-content a.wikilink {
      color: var(--primary);
      text-decoration: underline;
      text-underline-offset: 3px;
      font-weight: 600;
      cursor: pointer;
    }
    .md-content hr {
      border: none;
      border-top: 1px solid var(--border);
      margin: 1.75rem 0;
    }

    /* Callouts */
    .callout {
      border-left: 4px solid var(--primary);
      background: var(--primary-light);
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      padding: 0.85rem 1rem;
      margin: 1rem 0;
    }
    .callout-title {
      font-weight: 700;
      font-size: 0.9rem;
      margin-bottom: 0.35rem;
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }
    .callout.tip { border-color: var(--accent); background: var(--accent-light); }
    .callout.warning { border-color: var(--warning); background: var(--warning-light); }

    /* Footer */
    footer {
      border-top: 1px solid var(--border);
      padding: 1.5rem;
      text-align: center;
      color: var(--text-sub);
      font-size: 0.8rem;
      margin-top: auto;
    }

    /* Copy Button on Pre */
    .copy-btn {
      position: absolute;
      top: 0.5rem;
      right: 0.5rem;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: #fff;
      font-size: 0.72rem;
      padding: 0.25rem 0.6rem;
      border-radius: 4px;
      cursor: pointer;
      opacity: 0;
      transition: opacity 0.2s;
    }
    pre:hover .copy-btn { opacity: 1; }
    .copy-btn:hover { background: rgba(255, 255, 255, 0.25); }
  </style>
</head>
<body>

  <!-- Navbar -->
  <header class="navbar">
    <div class="navbar-container">
      <div class="brand" onclick="app.showHome()">
        <div class="brand-icon">🎓</div>
        <div class="brand-text">
          <h1>ICT Hub Yaoundé I</h1>
          <p>Licence Informatique • 2026-2027</p>
        </div>
      </div>

      <div class="nav-search">
        <span class="search-icon">🔍</span>
        <input type="text" id="globalSearch" placeholder="Rechercher un cours, chapitre, matière..." oninput="app.search(this.value)">
      </div>

      <div class="nav-actions">
        <button class="btn-icon" id="themeToggle" onclick="app.toggleTheme()" title="Basculer thème sombre / clair">🌓</button>
      </div>
    </div>
  </header>

  <!-- Main Content Area -->
  <main class="main-content">

    <!-- View Navigation Tabs -->
    <div class="view-tabs" id="tabBar">
      <button class="tab-pill active" onclick="app.setView('l3')">
        📚 Licence 3 (L3) <span class="badge" id="badgeL3">0</span>
      </button>
      <button class="tab-pill" onclick="app.setView('edt')">
        📅 Emploi du Temps <span class="badge">S107</span>
      </button>
      <button class="tab-pill" onclick="app.setView('l2')">
        🗄️ Archives L2 <span class="badge" id="badgeL2">0</span>
      </button>
    </div>

    <!-- Container for Views -->
    <div id="viewContainer">
      <!-- Injected by JavaScript -->
    </div>

    <!-- Reader View -->
    <div id="readerView" class="reader-view">
      <div class="reader-header">
        <div class="reader-title-area">
          <button class="btn-back" onclick="app.closeReader()">← Retour aux cours</button>
          <div class="reader-course-meta">
            <h2 id="readerCourseTitle">Code</h2>
            <p id="readerCourseSub">Enseignant</p>
          </div>
        </div>
      </div>

      <div class="reader-layout">
        <aside class="chapter-sidebar">
          <h4>Notes & Chapitres</h4>
          <ul class="chapter-list" id="chapterList"></ul>
        </aside>

        <article class="markdown-card">
          <div id="mdOutput" class="md-content"></div>
        </article>
      </div>
    </div>

  </main>

  <footer>
    <p>🎓 Plateforme de révision • Filière ICT4D • Département d'Informatique • Université de Yaoundé I</p>
  </footer>

  <script>
    const DATA = """ + data_json + """;

    // Lightweight markdown parser with Obsidian support
    function renderMarkdown(md) {
      if (!md) return "";
      let html = md;

      // Escape raw HTML tags for safety
      html = html.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

      // Obsidian Callouts: > [!NOTE], > [!TIP], > [!WARNING], etc.
      html = html.replace(/^&gt;\\s*\\[!(NOTE|INFO|TIP|WARNING|IMPORTANT|CAUTION)\\]\\s*(.*)$/gim, (match, type, title) => {
        const cls = type.toLowerCase() === 'tip' ? 'tip' : (type.toLowerCase() === 'warning' || type.toLowerCase() === 'caution' ? 'warning' : 'note');
        const icon = cls === 'tip' ? '💡' : (cls === 'warning' ? '⚠️' : 'ℹ️');
        return `<div class="callout ${cls}"><div class="callout-title">${icon} ${title || type}</div>`;
      });

      // Regular blockquotes
      html = html.replace(/^&gt;\\s*(.*)$/gim, '<blockquote>$1</blockquote>');

      // Close callouts if opened
      html = html.replace(/<div class="callout ([^"]+)">([\\s\\S]*?)(?=(<div class="callout|<h[1-6]|<hr|$))/gi, (m) => m + '</div>');

      // Fenced code blocks ```lang ... ```
      html = html.replace(/```([a-z0-9_-]*)\\n([\\s\\S]*?)```/gim, (match, lang, code) => {
        return `<pre><button class="copy-btn" onclick="app.copyCode(this)">Copier</button><code>${code.trim()}</code></pre>`;
      });

      // Inline code
      html = html.replace(/`([^`]+)`/g, '<code>$1</code>');

      // Headers (# H1 to ###### H6)
      html = html.replace(/^###### (.*$)/gim, '<h6>$1</h6>');
      html = html.replace(/^##### (.*$)/gim, '<h5>$1</h5>');
      html = html.replace(/^#### (.*$)/gim, '<h4>$1</h4>');
      html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
      html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
      html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');

      // Horizontal Rules
      html = html.replace(/^---$/gim, '<hr>');

      // Bold & Italic
      html = html.replace(/\\*\\*([^\\*]+)\\*\\*/g, '<strong>$1</strong>');
      html = html.replace(/\\*([^\\*]+)\\*/g, '<em>$1</em>');

      // Wikilinks: [[Target|Label]] or [[Target]]
      html = html.replace(/\\[\\[([^\\]\\|]+)\\|([^\\]]+)\\]\\]/g, (match, target, label) => {
        return `<a class="wikilink" onclick="app.openWikilink('${target.trim()}')">${label.trim()}</a>`;
      });
      html = html.replace(/\\[\\[([^\\]]+)\\]\\]/g, (match, target) => {
        return `<a class="wikilink" onclick="app.openWikilink('${target.trim()}')">${target.trim()}</a>`;
      });

      // Markdown Tables
      html = html.replace(/^\\|(.+)\\|\\s*\\n\\|([\\s\\-:|]+)\\|\\s*\\n((\\|.*\\|\\s*\\n?)*)/gim, (match, header, divider, rows) => {
        const headers = header.split('|').filter(c => c.trim().length > 0).map(c => `<th>${c.trim()}</th>`).join('');
        const rowLines = rows.trim().split('\\n');
        const bodyRows = rowLines.map(r => {
          const cells = r.split('|').filter(c => c.trim().length > 0).map(c => `<td>${c.trim()}</td>`).join('');
          return `<tr>${cells}</tr>`;
        }).join('');
        return `<table><thead><tr>${headers}</tr></thead><tbody>${bodyRows}</tbody></table>`;
      });

      // Unordered lists
      html = html.replace(/^\\s*-\\s+(.*)$/gim, '<li>$1</li>');
      html = html.replace(/(<li>.*<\\/li>)/gim, '<ul>$1</ul>');
      html = html.replace(/<\\/ul>\\s*<ul>/gim, '');

      // Paragraphs
      html = html.split('\\n\\n').map(p => {
        p = p.trim();
        if (!p) return '';
        if (p.startsWith('<h') || p.startsWith('<pre') || p.startsWith('<blockquote') || p.startsWith('<table') || p.startsWith('<ul') || p.startsWith('<div class="callout')) {
          return p;
        }
        return `<p>${p.replace(/\\n/g, '<br>')}</p>`;
      }).join('\\n');

      return html;
    }

    class App {
      constructor() {
        this.currentView = 'l3';
        this.activeCourse = null;
        this.activeNoteIndex = 0;
        this.edtFilter = { day: 'Tous', group: 'Tous' };
        this.searchQuery = '';
        this.init();
      }

      init() {
        document.getElementById('badgeL3').innerText = DATA.l3.length;
        document.getElementById('badgeL2').innerText = DATA.l2.length;
        this.render();
      }

      toggleTheme() {
        document.documentElement.classList.toggle('light');
        const isLight = document.documentElement.classList.contains('light');
        localStorage.setItem('theme', isLight ? 'light' : 'dark');
      }

      setView(view) {
        this.currentView = view;
        this.closeReader();
        const tabs = document.querySelectorAll('.tab-pill');
        tabs.forEach(t => t.classList.remove('active'));
        if (view === 'l3') tabs[0].classList.add('active');
        if (view === 'edt') tabs[1].classList.add('active');
        if (view === 'l2') tabs[2].classList.add('active');
        this.render();
      }

      showHome() {
        this.setView('l3');
      }

      render() {
        const container = document.getElementById('viewContainer');
        document.getElementById('readerView').style.display = 'none';
        container.style.display = 'block';

        if (this.currentView === 'l3') {
          container.innerHTML = this.renderCourseView(DATA.l3, 'Licence 3 (Semestre 1)', true);
        } else if (this.currentView === 'l2') {
          container.innerHTML = this.renderCourseView(DATA.l2, 'Archives Licence 2 (L2)', false);
        } else if (this.currentView === 'edt') {
          container.innerHTML = this.renderTimetableView();
        }
      }

      renderCourseView(courses, title, isL3) {
        let filtered = courses;
        if (this.searchQuery) {
          const q = this.searchQuery.toLowerCase();
          filtered = courses.filter(c => c.code.toLowerCase().includes(q) || c.title.toLowerCase().includes(q) || (c.prof && c.prof.toLowerCase().includes(q)));
        }

        let todayHtml = '';
        if (isL3) {
          todayHtml = this.renderTodayWidget();
        }

        const cards = filtered.map(c => `
          <div class="course-card" onclick="app.openCourse('${c.code}', '${c.level}')">
            <div class="card-top">
              <div class="card-badges">
                <span class="code-badge">${c.code}</span>
                <span class="count-badge">📄 ${c.notes_count} note${c.notes_count > 1 ? 's' : ''}</span>
              </div>
              <h3 class="course-title">${c.title}</h3>
              ${c.prof ? `<p class="course-prof">👨‍🏫 Prof. ${c.prof}</p>` : ''}
            </div>
            <div class="card-footer">
              <span>Consulter le cours</span>
              <span>→</span>
            </div>
          </div>
        `).join('');

        return `
          <div class="hero-banner">
            <div class="hero-title">
              <h2>${title}</h2>
              <p>${isL3 ? 'Année académique 2026-2027 • Département d\'Informatique' : 'Notes archivées de la 2ème année'}</p>
            </div>
            <div class="hero-stats">
              <div class="stat-chip">
                <div class="stat-num">${filtered.length}</div>
                <div class="stat-label">Matières</div>
              </div>
            </div>
          </div>

          ${todayHtml}

          <h3 class="section-title">📚 Toutes les matières</h3>
          <div class="course-grid">
            ${cards || '<p style="color:var(--text-muted); grid-column:1/-1;">Aucun cours trouvé pour cette recherche.</p>'}
          </div>
        `;
      }

      renderTodayWidget() {
        const days = ['Dimanche', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'];
        const today = days[new Date().getDay()];
        
        // Schedule data for L3
        const schedule = {
          'Lundi': [
            { time: '08h00 – 11h00', code: 'ENG303 / FRA303', group: 'G1', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT307', group: 'G1', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ICT305', group: 'G2', room: 'S107' }
          ],
          'Mardi': [
            { time: '08h00 – 11h00', code: 'ICT313 / ICT315', group: 'G2', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT301', group: 'G1', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ICT317', group: 'G1', room: 'S107' }
          ],
          'Mercredi': [
            { time: '08h00 – 11h00', code: 'ICT317', group: 'G2', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT303', group: 'G2', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ICT303', group: 'G1', room: 'S107' }
          ],
          'Jeudi': [
            { time: '08h00 – 11h00', code: 'ICT300', group: 'G1', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT307', group: 'G2', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ENG303 / FRA303', group: 'G2', room: 'S107' }
          ],
          'Vendredi': [
            { time: '08h00 – 11h00', code: 'ICT305', group: 'G1', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT313 / ICT315', group: 'G1', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ICT300', group: 'G2', room: 'S107' }
          ],
          'Samedi': [
            { time: '08h00 – 11h00', code: 'ICT301', group: 'G2', room: 'S107' },
            { time: '12h00 – 15h00', code: 'ICT300', group: 'G3', room: 'S107' },
            { time: '15h00 – 18h00', code: 'ICT300', group: 'G4', room: 'S107' }
          ]
        };

        const todayCourses = schedule[today] || [];
        const items = todayCourses.map(item => `
          <div class="class-item" onclick="app.openWikilink('${item.code.split('/')[0].trim()}')">
            <span class="class-time">⏰ ${item.time}</span>
            <div class="class-code">${item.code}</div>
            <div class="class-info">
              <span>Groupe: <strong>${item.group}</strong></span>
              <span>Salle: <strong>${item.room}</strong></span>
            </div>
          </div>
        `).join('');

        return `
          <div class="today-card">
            <div class="today-header">
              <h3>📅 Planning d'Aujourd'hui (${today})</h3>
              <span style="font-size:0.8rem; color:var(--text-muted);">Salle S107</span>
            </div>
            ${items ? `<div class="today-classes">${items}</div>` : '<p style="color:var(--text-muted); font-size:0.9rem;">Pas de cours prévu aujourd\'hui. Bonnes révisions !</p>'}
          </div>
        `;
      }

      renderTimetableView() {
        const scheduleData = [
          { time: '8h00 – 11h00', day: 'Lundi', code: 'ENG303 / FRA303', group: 'G1', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Lundi', code: 'ICT307', group: 'G1', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Lundi', code: 'ICT305', group: 'G2', room: 'S107' },

          { time: '8h00 – 11h00', day: 'Mardi', code: 'ICT313 / ICT315', group: 'G2', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Mardi', code: 'ICT301', group: 'G1', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Mardi', code: 'ICT317', group: 'G1', room: 'S107' },

          { time: '8h00 – 11h00', day: 'Mercredi', code: 'ICT317', group: 'G2', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Mercredi', code: 'ICT303', group: 'G2', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Mercredi', code: 'ICT303', group: 'G1', room: 'S107' },

          { time: '8h00 – 11h00', day: 'Jeudi', code: 'ICT300', group: 'G1', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Jeudi', code: 'ICT307', group: 'G2', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Jeudi', code: 'ENG303 / FRA303', group: 'G2', room: 'S107' },

          { time: '8h00 – 11h00', day: 'Vendredi', code: 'ICT305', group: 'G1', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Vendredi', code: 'ICT313 / ICT315', group: 'G1', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Vendredi', code: 'ICT300', group: 'G2', room: 'S107' },

          { time: '8h00 – 11h00', day: 'Samedi', code: 'ICT301', group: 'G2', room: 'S107' },
          { time: '12h00 – 15h00', day: 'Samedi', code: 'ICT300', group: 'G3', room: 'S107' },
          { time: '15h00 – 18h00', day: 'Samedi', code: 'ICT300', group: 'G4', room: 'S107' }
        ];

        let filtered = scheduleData;
        if (this.edtFilter.day !== 'Tous') {
          filtered = filtered.filter(s => s.day === this.edtFilter.day);
        }
        if (this.edtFilter.group !== 'Tous') {
          filtered = filtered.filter(s => s.group === this.edtFilter.group);
        }

        const days = ['Tous', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'];
        const dayPills = days.map(d => `
          <button class="filter-btn ${this.edtFilter.day === d ? 'active' : ''}" onclick="app.setDayFilter('${d}')">${d}</button>
        `).join('');

        const groups = ['Tous', 'G1', 'G2', 'G3', 'G4'];
        const groupPills = groups.map(g => `
          <button class="filter-btn ${this.edtFilter.group === g ? 'active' : ''}" onclick="app.setGroupFilter('${g}')">${g}</button>
        `).join('');

        const rows = filtered.map(item => `
          <tr>
            <td><strong>${item.day}</strong></td>
            <td><span style="font-family:var(--font-mono); font-weight:600; color:var(--text-muted);">${item.time}</span></td>
            <td>
              ${item.code.split('/').map(c => `<span class="edt-course-chip" onclick="app.openWikilink('${c.trim()}')">${c.trim()}</span>`).join(' / ')}
            </td>
            <td><span style="font-weight:700;">${item.group}</span></td>
            <td><span style="color:var(--accent); font-weight:600;">${item.room}</span></td>
          </tr>
        `).join('');

        return `
          <div class="hero-banner">
            <div class="hero-title">
              <h2>📅 Emploi du Temps Semestre 1 (L3)</h2>
              <p>Filière ICT4D • Salle S107 • Année Académique 2026-2027</p>
            </div>
          </div>

          <div class="timetable-controls">
            <span style="font-size:0.85rem; font-weight:700; color:var(--text-sub);">Jour :</span>
            ${dayPills}
          </div>

          <div class="timetable-controls">
            <span style="font-size:0.85rem; font-weight:700; color:var(--text-sub);">Groupe :</span>
            ${groupPills}
          </div>

          <div class="edt-table-wrap">
            <table class="edt-table">
              <thead>
                <tr>
                  <th>Jour</th>
                  <th>Horaire</th>
                  <th>Cours</th>
                  <th>Groupe</th>
                  <th>Salle</th>
                </tr>
              </thead>
              <tbody>
                ${rows || '<tr><td colspan="5" style="text-align:center; color:var(--text-muted);">Aucun cours pour ce filtre.</td></tr>'}
              </tbody>
            </table>
          </div>
        `;
      }

      setDayFilter(day) {
        this.edtFilter.day = day;
        this.render();
      }

      setGroupFilter(group) {
        this.edtFilter.group = group;
        this.render();
      }

      openCourse(code, level) {
        const pool = level === 'L3' ? DATA.l3 : DATA.l2;
        const course = pool.find(c => c.code === code);
        if (!course) return;

        this.activeCourse = course;
        this.activeNoteIndex = 0;
        this.showReader();
      }

      openWikilink(target) {
        target = target.trim();
        // Check L3
        let found = DATA.l3.find(c => c.code === target);
        let level = 'L3';
        if (!found) {
          found = DATA.l2.find(c => c.code === target);
          level = 'L2';
        }
        if (found) {
          this.openCourse(found.code, level);
          return;
        }

        // Check inside current course notes
        if (this.activeCourse) {
          const noteIdx = this.activeCourse.notes.findIndex(n => n.slug === target || n.filename === target + '.md');
          if (noteIdx !== -1) {
            this.selectNote(noteIdx);
            return;
          }
        }

        // Global search note
        for (const c of [...DATA.l3, ...DATA.l2]) {
          const nIdx = c.notes.findIndex(n => n.slug === target || n.filename === target + '.md');
          if (nIdx !== -1) {
            this.activeCourse = c;
            this.activeNoteIndex = nIdx;
            this.showReader();
            return;
          }
        }
      }

      showReader() {
        document.getElementById('viewContainer').style.display = 'none';
        const reader = document.getElementById('readerView');
        reader.style.display = 'block';

        const c = this.activeCourse;
        document.getElementById('readerCourseTitle').innerText = `${c.code} — ${c.title}`;
        document.getElementById('readerCourseSub').innerText = `${c.level} • ${c.prof ? 'Prof. ' + c.prof + ' • ' : ''}${c.notes.length} note(s)`;

        // Chapters list
        const list = document.getElementById('chapterList');
        list.innerHTML = c.notes.map((n, idx) => `
          <li class="chapter-link ${idx === this.activeNoteIndex ? 'active' : ''}" onclick="app.selectNote(${idx})">
            📄 ${n.slug}
          </li>
        `).join('');

        this.renderNoteContent();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      selectNote(idx) {
        this.activeNoteIndex = idx;
        const links = document.querySelectorAll('.chapter-link');
        links.forEach((l, i) => l.classList.toggle('active', i === idx));
        this.renderNoteContent();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      renderNoteContent() {
        const note = this.activeCourse.notes[this.activeNoteIndex];
        const out = document.getElementById('mdOutput');
        out.innerHTML = renderMarkdown(note.content);
      }

      closeReader() {
        document.getElementById('readerView').style.display = 'none';
        document.getElementById('viewContainer').style.display = 'block';
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      search(val) {
        this.searchQuery = val.trim();
        if (document.getElementById('readerView').style.display === 'block') {
          this.closeReader();
        }
        this.render();
      }

      copyCode(btn) {
        const pre = btn.parentElement;
        const code = pre.querySelector('code');
        if (code) {
          navigator.clipboard.writeText(code.innerText).then(() => {
            btn.innerText = 'Copié !';
            setTimeout(() => btn.innerText = 'Copier', 2000);
          });
        }
      }
    }

    const app = new App();

    // Check saved theme
    if (localStorage.getItem('theme') === 'light') {
      document.documentElement.classList.add('light');
    }
  </script>
</body>
</html>"""
    return html

def main():
    os.makedirs(SITE_DIR, exist_ok=True)
    data = build_data()
    html_content = generate_html(data)
    
    out_file = os.path.join(SITE_DIR, "index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {out_file} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
