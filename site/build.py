#!/usr/bin/env python3
"""
Static Site Generator for Obsidian Cours Portal
High-end, modern design with Notion/Linear aesthetics.
"""

import os
import re
import json

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE_DIR = os.path.join(ROOT_DIR, "site")

COURSE_META = {
    # L3
    "ICT300": {"name": "Bases de Données Avancées", "icon": "database", "color": "indigo", "tag": "Data & Backend"},
    "ICT301": {"name": "Architecture logicielle et conception", "icon": "layers", "color": "violet", "tag": "Architecture"},
    "ICT303": {"name": "Réseaux & Télécommunications", "icon": "globe", "color": "cyan", "tag": "Réseaux"},
    "ICT304": {"name": "Architecture des Ordinateurs & Systèmes", "icon": "cpu", "color": "blue", "tag": "Architecture"},
    "ICT305": {"name": "Développement d'Applications Web", "icon": "globe", "color": "emerald", "tag": "Web Dev"},
    "ICT307": {"name": "Génie Logiciel & Conception", "icon": "layers", "color": "amber", "tag": "Software Eng."},
    "ICT313": {"name": "Systèmes & Architectures Distribuées", "icon": "network", "color": "blue", "tag": "Distributed Sys"},
    "ICT315": {"name": "Gestion des Systèmes d'Information", "icon": "bar-chart", "color": "teal", "tag": "Systèmes d'Info"},
    "ICT317": {"name": "Développement Web Fullstack", "icon": "code", "color": "violet", "tag": "Web Dev"},
    "ENG303": {"name": "English for Professional Communication", "icon": "languages", "color": "purple", "tag": "Langues"},
    "FRA303": {"name": "Français & Expression Professionnelle", "icon": "book", "color": "pink", "tag": "Langues"},

    # L2
    "ICT202": {"name": "Développement Mobile Hybride", "icon": "smartphone", "color": "emerald", "tag": "Mobile"},
    "ICT204": {"name": "Systèmes d'Exploitation", "icon": "terminal", "color": "amber", "tag": "Systèmes"},
    "ICT206": {"name": "Programmation Orientée Objet", "icon": "box", "color": "blue", "tag": "Programmation"},
    "ICT208": {"name": "Architecture des Ordinateurs", "icon": "cpu", "color": "indigo", "tag": "Hardware"},
    "ICT210": {"name": "Conception de Bases de Données", "icon": "database", "color": "teal", "tag": "Data"},
    "ICT214": {"name": "Algorithmique & Structures de Données", "icon": "git-branch", "color": "cyan", "tag": "Algorithmes"},
    "ICT216": {"name": "Réseaux Locaux & Protocoles", "icon": "radio", "color": "violet", "tag": "Réseaux"},
    "ICT218": {"name": "Développement d'Applications Flutter", "icon": "sparkles", "color": "rose", "tag": "Flutter / Dart"}
}

def extract_metadata(text, fallback_title):
    title = fallback_title
    prof = ""
    semester = ""

    lines = text.splitlines()
    for line in lines:
        line_s = line.strip()
        if line_s.startswith("# ") and title == fallback_title:
            title = line_s[2:].strip()
            if "—" in title:
                parts = title.split("—", 1)
                title = parts[1].strip() if len(parts) > 1 else title
        elif line_s.startswith(">") and "Professeur" in line_s:
            clean_line = line_s.replace("**", "")
            m = re.search(r"Professeur\s*:\s*([^\|>]+)", clean_line)
            if m and m.group(1).strip():
                prof = m.group(1).strip()
            m_sem = re.search(r"Semestre\s*([0-9])", clean_line)
            if m_sem:
                semester = "Semestre " + m_sem.group(1).strip()

    return title, prof, semester


def parse_timetable():
    edt_path = os.path.join(ROOT_DIR, "Emploi du temps", "EDT-S1.md")
    if not os.path.exists(edt_path):
        return []

    with open(edt_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    slots = []
    current_time = ""
    for line in lines:
        s = line.strip()
        if s.startswith("## "):
            # Remove leading emoji/symbols and keep time range
            t = re.sub(r"^##\s*[^\w\d]*", "", s).strip()
            current_time = t
        elif s.startswith("|") and not s.startswith("| Jour") and not s.startswith("| :---") and not s.startswith("|---"):
            parts = [p.strip() for p in s.strip("|").split("|")]
            if len(parts) >= 4 and current_time:
                day = parts[0].replace("**", "").strip()
                raw_course = parts[1]
                codes = re.findall(r"\[\[([^\]]+)\]\]", raw_course)
                display_code = re.sub(r"\[\[([^\]]+)\]\]", r"\1", raw_course).strip()
                group = parts[2].replace("**", "").strip()
                room = parts[3].replace("**", "").strip()
                slots.append({
                    "time": current_time,
                    "day": day,
                    "code": display_code,
                    "codes": codes if codes else [display_code],
                    "group": group,
                    "room": room
                })
    return slots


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

            md_files = []
            for root, dirs, files in os.walk(item_path):
                dirs.sort()
                for f in sorted(files):
                    if f.endswith(".md"):
                        md_files.append((os.path.join(root, f), f))

            for fp, f in md_files:
                with open(fp, "r", encoding="utf-8") as fo:
                    content = fo.read()

                rel_path = os.path.relpath(fp, item_path).replace("\\", "/")
                folder = os.path.dirname(rel_path)
                if folder == ".":
                    folder = ""

                title, prof, sem = extract_metadata(content, f[:-3])
                words = len(re.findall(r"\w+", content))
                read_time = max(1, round(words / 200))

                note_info = {
                    "filename": f,
                    "slug": f[:-3],
                    "rel_path": rel_path,
                    "folder": folder,
                    "title": title,
                    "content": content,
                    "size": len(content),
                    "read_time": read_time
                }
                notes.append(note_info)
                if f == course_code + ".md":
                    main_note = note_info

            if notes:
                if main_note and notes and notes[0] != main_note:
                    notes.remove(main_note)
                    notes.insert(0, main_note)
                elif not main_note:
                    main_note = notes[0]

                c_title, c_prof, c_sem = extract_metadata(main_note["content"], course_code)
                meta = COURSE_META.get(course_code, {"name": c_title, "icon": "book", "color": "indigo", "tag": "Cours"})

                final_title = meta["name"]
                if c_title and c_title != course_code and c_title != "Nom du cours":
                    final_title = c_title

                # Determine if course has real notes beyond the empty template
                has_content = len(notes) > 1 or (
                    len(main_note["content"].strip()) > 320 and "#### Notes\n\n\n" not in main_note["content"]
                )

                folders = []
                for n in notes:
                    if n["folder"] and n["folder"] not in folders:
                        folders.append(n["folder"])

                courses.append({
                    "code": course_code,
                    "title": final_title,
                    "prof": c_prof,
                    "level": level_label,
                    "icon": meta["icon"],
                    "color": meta["color"],
                    "tag": meta["tag"],
                    "notes_count": len(notes),
                    "chapters_count": len(folders),
                    "has_content": has_content,
                    "notes": notes
                })

    return courses


def build_data():
    return {
        "l3": parse_courses("L3", "L3"),
        "l2": parse_courses("L2", "L2"),
        "timetable": parse_timetable()
    }

def generate_html(data):
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    
    html = """<!DOCTYPE html>
<html lang="fr" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ICT4D · L3 — Université de Yaoundé I</title>
  <meta name="description" content="Portail universitaire de cours, fiches de révision et emploi du temps — Filière ICT4D, Salle S107">
  <meta name="theme-color" content="#09090b">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <link rel="manifest" href="manifest.json">
  <link rel="icon" href="icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="icon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/mermaid@10.9.3/dist/mermaid.min.js" crossorigin="anonymous"></script>
  <script>
    try {
      if (localStorage.getItem('theme') === 'light') {
        document.documentElement.classList.add('light');
        document.documentElement.classList.remove('dark');
      }
    } catch (e) {}
  </script>
  <style>
    :root {
      --bg: #09090b;
      --bg-surface: #111114;
      --bg-card: #16161a;
      --bg-card-hover: #1d1d22;
      --border: rgba(255, 255, 255, 0.08);
      --border-strong: rgba(255, 255, 255, 0.14);
      --text-main: #fafafa;
      --text-muted: #a1a1aa;
      --text-sub: #71717a;
      --primary: #818cf8;
      --primary-solid: #6366f1;
      --primary-light: rgba(99, 102, 241, 0.12);
      --accent: #34d399;
      --accent-light: rgba(16, 185, 129, 0.12);
      --warning: #fbbf24;
      --danger: #f87171;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
      --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, monospace;
      --radius-xl: 14px;
      --radius: 10px;
      --radius-sm: 7px;
      --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.35);
      --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.45);
    }

    html.light {
      --bg: #fafafa;
      --bg-surface: #ffffff;
      --bg-card: #ffffff;
      --bg-card-hover: #f4f4f5;
      --border: #e4e4e7;
      --border-strong: #d4d4d8;
      --text-main: #09090b;
      --text-muted: #52525b;
      --text-sub: #71717a;
      --primary: #4f46e5;
      --primary-solid: #4f46e5;
      --primary-light: rgba(79, 70, 229, 0.08);
      --accent: #059669;
      --accent-light: rgba(5, 150, 105, 0.09);
      --warning: #d97706;
      --danger: #dc2626;
      --shadow-sm: 0 1px 2px rgba(9, 9, 11, 0.04);
      --shadow-md: 0 8px 24px rgba(9, 9, 11, 0.08);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }
    body {
      font-family: var(--font-sans);
      background: var(--bg);
      background-image: radial-gradient(ellipse 80% 35% at 50% -10%, rgba(99, 102, 241, 0.09), transparent);
      background-repeat: no-repeat;
      color: var(--text-main);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      line-height: 1.6;
      font-size: 15px;
    }

    .svg-icon {
      display: inline-block;
      vertical-align: middle;
      flex-shrink: 0;
    }

    /* Header */
    .header {
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(9, 9, 11, 0.8);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }
    html.light .header {
      background: rgba(250, 250, 250, 0.85);
    }
    .header-inner {
      max-width: 1180px;
      margin: 0 auto;
      height: 58px;
      padding: 0 1.5rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 0.7rem;
      cursor: pointer;
      user-select: none;
      flex-shrink: 0;
    }
    .brand-mark {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      background: var(--text-main);
      color: var(--bg);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: var(--font-mono);
      font-weight: 700;
      font-size: 0.78rem;
      letter-spacing: -0.04em;
    }
    .brand-info {
      display: flex;
      align-items: baseline;
      gap: 0.5rem;
    }
    .brand-info h1 {
      font-size: 0.925rem;
      font-weight: 600;
      letter-spacing: -0.02em;
    }
    .brand-info span {
      font-size: 0.75rem;
      color: var(--text-sub);
      font-weight: 500;
    }

    /* Command-style Search */
    .search-wrapper {
      flex: 1;
      max-width: 400px;
      position: relative;
    }
    .search-icon {
      position: absolute;
      left: 0.8rem;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-sub);
      pointer-events: none;
      display: flex;
    }
    .search-input {
      width: 100%;
      height: 36px;
      padding: 0 2.4rem 0 2.25rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      color: var(--text-main);
      font-family: var(--font-sans);
      font-size: 0.835rem;
      outline: none;
      transition: border-color 0.15s, box-shadow 0.15s;
    }
    .search-input::placeholder {
      color: var(--text-sub);
    }
    .search-input:focus {
      border-color: var(--border-strong);
      box-shadow: 0 0 0 3px var(--primary-light);
    }
    .search-kbd {
      position: absolute;
      right: 0.55rem;
      top: 50%;
      transform: translateY(-50%);
      font-family: var(--font-mono);
      font-size: 0.7rem;
      color: var(--text-sub);
      background: var(--bg-card);
      border: 1px solid var(--border);
      padding: 0.1rem 0.38rem;
      border-radius: 4px;
      pointer-events: none;
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .btn-icon {
      width: 34px;
      height: 34px;
      border-radius: var(--radius-sm);
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-muted);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }
    .btn-icon:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
      border-color: var(--border-strong);
    }

    /* Main Container */
    .main-body {
      flex: 1;
      max-width: 1180px;
      width: 100%;
      margin: 0 auto;
      padding: 1.75rem 1.5rem 4rem;
    }

    /* Segmented Tabs */
    .nav-tabs {
      display: inline-flex;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 3px;
      gap: 2px;
      margin-bottom: 1.75rem;
    }
    .nav-tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      padding: 0.45rem 0.9rem;
      border-radius: var(--radius-sm);
      border: none;
      background: transparent;
      color: var(--text-muted);
      font-family: var(--font-sans);
      font-size: 0.835rem;
      font-weight: 500;
      cursor: pointer;
      white-space: nowrap;
      transition: color 0.15s, background 0.15s;
    }
    .nav-tab-btn:hover {
      color: var(--text-main);
    }
    .nav-tab-btn.active {
      background: var(--bg-card-hover);
      color: var(--text-main);
      font-weight: 600;
      box-shadow: var(--shadow-sm);
    }
    .nav-tab-btn .pill-count {
      font-family: var(--font-mono);
      font-size: 0.7rem;
      font-variant-numeric: tabular-nums;
      color: var(--text-sub);
      background: var(--bg);
      border: 1px solid var(--border);
      padding: 0.05rem 0.4rem;
      border-radius: 9999px;
    }
    .nav-tab-btn.active .pill-count {
      color: var(--primary);
      border-color: rgba(99, 102, 241, 0.25);
    }

    /* Compact Overview Bar */
    .overview-bar {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      flex-wrap: wrap;
      gap: 1rem;
      padding-bottom: 1.35rem;
      margin-bottom: 1.75rem;
      border-bottom: 1px solid var(--border);
    }
    .overview-title h2 {
      font-size: 1.5rem;
      font-weight: 700;
      letter-spacing: -0.025em;
      line-height: 1.25;
    }
    .overview-title p {
      color: var(--text-muted);
      font-size: 0.875rem;
      margin-top: 0.25rem;
    }
    .overview-stats {
      display: flex;
      align-items: center;
      gap: 0.65rem;
      flex-wrap: wrap;
    }
    .stat-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      padding: 0.4rem 0.75rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      font-size: 0.8rem;
      color: var(--text-muted);
      font-variant-numeric: tabular-nums;
    }
    .stat-pill strong {
      color: var(--text-main);
      font-weight: 600;
    }

    /* Today's Schedule */
    .today-section {
      margin-bottom: 2.25rem;
    }
    .section-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.85rem;
    }
    .section-title {
      font-size: 0.8rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-sub);
      display: flex;
      align-items: center;
      gap: 0.45rem;
    }
    .room-tag {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      color: var(--text-muted);
      background: var(--bg-surface);
      border: 1px solid var(--border);
      padding: 0.2rem 0.55rem;
      border-radius: 6px;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }
    .today-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 0.85rem;
    }
    .today-item {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1rem 1.1rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 0.65rem;
      cursor: pointer;
      transition: border-color 0.15s, background 0.15s;
    }
    .today-item:hover {
      background: var(--bg-card-hover);
      border-color: var(--border-strong);
    }
    .today-time {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-variant-numeric: tabular-nums;
      color: var(--primary);
      font-weight: 500;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }
    .today-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.78rem;
      color: var(--text-sub);
    }
    .today-empty {
      background: var(--bg-surface);
      border: 1px dashed var(--border);
      border-radius: var(--radius);
      padding: 1rem 1.25rem;
      color: var(--text-muted);
      font-size: 0.875rem;
    }
    .today-controls {
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    .group-select {
      font-family: var(--font-sans);
      font-size: 0.75rem;
      font-weight: 500;
      color: var(--text-main);
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.22rem 0.5rem;
      cursor: pointer;
      outline: none;
    }
    .today-item.is-live {
      border-color: var(--primary);
      background: var(--primary-light);
    }
    .today-item.is-dimmed {
      opacity: 0.45;
    }
    .today-item.is-dimmed:hover {
      opacity: 1;
    }
    .live-badge {
      font-size: 0.68rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      padding: 0.12rem 0.45rem;
      border-radius: 9999px;
      background: var(--accent-light);
      color: var(--accent);
    }
    .live-badge.next {
      background: var(--primary-light);
      color: var(--primary);
    }

    /* Course Grid & Cards */
    .courses-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
      gap: 0.9rem;
    }
    .card {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-xl);
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      cursor: pointer;
      transition: border-color 0.15s, background 0.15s, transform 0.15s, opacity 0.15s;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), var(--shadow-sm);
    }
    .card.card-empty {
      opacity: 0.72;
    }
    .card:hover {
      opacity: 1;
      background: var(--bg-card-hover);
      border-color: var(--border-strong);
      transform: translateY(-1px);
    }
    .card-meta-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.9rem;
    }
    .card-icon-code {
      display: flex;
      align-items: center;
      gap: 0.6rem;
    }
    .course-icon-box {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-main);
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .card-code {
      font-family: var(--font-mono);
      font-size: 0.8rem;
      font-weight: 600;
      color: var(--text-main);
      letter-spacing: -0.01em;
    }
    .card-tag {
      font-size: 0.72rem;
      font-weight: 500;
      color: var(--text-sub);
    }
    .card-title {
      font-size: 1rem;
      font-weight: 600;
      line-height: 1.38;
      letter-spacing: -0.015em;
      margin-bottom: 0.4rem;
      color: var(--text-main);
    }
    .card-prof {
      font-size: 0.8rem;
      color: var(--text-sub);
      margin-bottom: 1.1rem;
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }
    .card-bottom {
      border-top: 1px solid var(--border);
      padding-top: 0.75rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.8rem;
    }
    .card-status-row {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      flex-wrap: wrap;
    }
    .status-pill {
      font-size: 0.73rem;
      font-weight: 500;
      font-variant-numeric: tabular-nums;
      padding: 0.15rem 0.5rem;
      border-radius: 9999px;
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
    }
    .status-rich {
      background: var(--accent-light);
      color: var(--accent);
    }
    .status-empty {
      background: var(--bg);
      color: var(--text-sub);
      border: 1px solid var(--border);
    }
    .card-btn-open {
      color: var(--text-muted);
      font-weight: 500;
      font-size: 0.8rem;
      display: inline-flex;
      align-items: center;
      gap: 0.25rem;
      transition: color 0.15s, transform 0.15s;
    }
    .card:hover .card-btn-open {
      color: var(--text-main);
      transform: translateX(2px);
    }
    .card-progress {
      height: 3px;
      background: var(--border);
      border-radius: 9999px;
      overflow: hidden;
      margin-top: 0.65rem;
    }
    .card-progress-fill {
      height: 100%;
      background: var(--accent);
      border-radius: 9999px;
      transition: width 0.3s ease;
    }

    /* Timetable View */
    .timetable-wrap {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-xl);
      padding: 1.5rem;
    }
    .filter-group-label {
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-sub);
      margin-bottom: 0.5rem;
    }
    .filter-pills-row {
      display: flex;
      gap: 0.4rem;
      flex-wrap: wrap;
      margin-bottom: 1.15rem;
    }
    .pill-btn {
      padding: 0.38rem 0.85rem;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text-muted);
      font-family: var(--font-sans);
      font-size: 0.8rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s;
    }
    .pill-btn:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
    }
    .pill-btn.active {
      background: var(--text-main);
      color: var(--bg);
      border-color: var(--text-main);
      font-weight: 600;
    }
    .edt-cards-list {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
      gap: 0.85rem;
      margin-top: 0.5rem;
    }
    .edt-card {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1rem 1.1rem;
      transition: border-color 0.15s;
    }
    .edt-card:hover {
      border-color: var(--border-strong);
    }
    .edt-card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.65rem;
    }
    .edt-day-badge {
      font-weight: 600;
      font-size: 0.82rem;
      color: var(--text-main);
    }
    .edt-time-badge {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      font-variant-numeric: tabular-nums;
      color: var(--primary);
      background: var(--primary-light);
      padding: 0.15rem 0.5rem;
      border-radius: 5px;
      font-weight: 500;
    }
    .edt-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin: 0.25rem 0 0.6rem;
    }
    .edt-chip {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      padding: 0.3rem 0.6rem;
      border-radius: 6px;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      color: var(--text-main);
      font-family: var(--font-mono);
      font-weight: 600;
      font-size: 0.78rem;
      cursor: pointer;
      transition: border-color 0.15s, color 0.15s, background 0.15s;
    }
    .edt-chip:hover {
      border-color: var(--primary);
      color: var(--primary);
      background: var(--primary-light);
    }
    .edt-meta-line {
      display: flex;
      justify-content: space-between;
      font-size: 0.78rem;
      color: var(--text-sub);
    }
    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.45rem 0.85rem;
      border-radius: var(--radius-sm);
      background: var(--bg-surface);
      border: 1px solid var(--border);
      color: var(--text-main);
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 500;
      cursor: pointer;
      transition: border-color 0.15s, background 0.15s;
    }
    .btn-outline:hover {
      border-color: var(--border-strong);
      background: var(--bg-card-hover);
    }

    /* Reader View */
    .reader-page {
      display: none;
    }
    .reader-top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.85rem;
      padding-bottom: 1rem;
      margin-bottom: 1.5rem;
      border-bottom: 1px solid var(--border);
    }
    .reader-breadcrumb {
      display: flex;
      align-items: center;
      gap: 0.4rem;
      font-size: 0.85rem;
      color: var(--text-muted);
      flex-wrap: wrap;
    }
    .crumb-link {
      color: var(--text-muted);
      cursor: pointer;
      font-weight: 500;
      transition: color 0.15s;
    }
    .crumb-link:hover {
      color: var(--text-main);
    }
    .crumb-current {
      color: var(--text-main);
      font-weight: 600;
    }
    .btn-return {
      padding: 0.4rem 0.8rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      color: var(--text-main);
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 500;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      transition: border-color 0.15s, background 0.15s;
    }
    .btn-return:hover {
      background: var(--bg-card-hover);
      border-color: var(--border-strong);
    }

    .reader-split {
      display: grid;
      grid-template-columns: 265px 1fr;
      gap: 2.25rem;
      align-items: start;
    }
    .reader-sidebar {
      position: sticky;
      top: 4.75rem;
      max-height: calc(100vh - 6rem);
      overflow-y: auto;
      padding-right: 0.35rem;
    }
    .sidebar-heading {
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--text-sub);
      font-weight: 600;
      margin-bottom: 0.65rem;
      padding: 0 0.5rem;
    }
    .doc-nav-list {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }
    .chapter-group-label {
      font-size: 0.72rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--text-sub);
      padding: 0.75rem 0.5rem 0.25rem;
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }
    .doc-nav-item {
      padding: 0.48rem 0.65rem;
      border-radius: var(--radius-sm);
      color: var(--text-muted);
      font-size: 0.835rem;
      font-weight: 500;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.4rem;
      transition: background 0.12s, color 0.12s;
    }
    .doc-nav-item:hover {
      background: var(--bg-card-hover);
      color: var(--text-main);
    }
    .doc-nav-item.active {
      background: var(--primary-light);
      color: var(--primary);
      font-weight: 600;
    }
    .doc-nav-item .nav-label {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      display: flex;
      align-items: center;
      gap: 0.45rem;
    }
    .nav-rev-check {
      color: var(--accent);
      display: flex;
      flex-shrink: 0;
    }
    .sidebar-mobile-toggle {
      display: none;
      width: 100%;
      justify-content: space-between;
      align-items: center;
      padding: 0.65rem 0.9rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      color: var(--text-main);
      font-family: var(--font-sans);
      font-weight: 600;
      font-size: 0.85rem;
      cursor: pointer;
    }

    .doc-container {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-xl);
      padding: 2.5rem 2.75rem;
      min-height: 500px;
      min-width: 0;
    }
    .doc-container-inner {
      max-width: 72ch;
      margin: 0 auto;
    }
    .doc-meta-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.75rem;
      padding-bottom: 1rem;
      margin-bottom: 1.5rem;
      border-bottom: 1px solid var(--border);
    }
    .doc-read-time {
      font-size: 0.8rem;
      color: var(--text-sub);
      font-weight: 500;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
    }
    .btn-revise {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      padding: 0.35rem 0.75rem;
      border-radius: 9999px;
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text-muted);
      font-family: var(--font-sans);
      font-size: 0.78rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s;
    }
    .btn-revise:hover {
      border-color: var(--accent);
      color: var(--accent);
    }
    .btn-revise.revised {
      background: var(--accent-light);
      color: var(--accent);
      border-color: rgba(16, 185, 129, 0.3);
      font-weight: 600;
    }
    .doc-toc {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 0.85rem 1.1rem;
      margin-bottom: 1.75rem;
    }
    .doc-toc summary {
      font-weight: 600;
      font-size: 0.85rem;
      cursor: pointer;
      color: var(--text-main);
      display: flex;
      align-items: center;
      gap: 0.45rem;
      list-style: none;
    }
    .doc-toc summary::-webkit-details-marker { display: none; }
    .doc-toc-list {
      list-style: none;
      margin: 0.65rem 0 0;
      padding-top: 0.55rem;
      border-top: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      gap: 0.3rem;
    }
    .doc-toc-list a {
      color: var(--text-muted);
      text-decoration: none;
      font-size: 0.825rem;
      cursor: pointer;
    }
    .doc-toc-list a:hover { color: var(--primary); }
    .doc-toc-list li.toc-h3 { padding-left: 1rem; font-size: 0.8rem; }

    /* Editorial Prose Typography */
    .prose h1 { font-size: 1.85rem; font-weight: 700; margin: 0.5rem 0 1rem; border-bottom: 1px solid var(--border); padding-bottom: 0.65rem; letter-spacing: -0.025em; line-height: 1.25; }
    .prose h2 { font-size: 1.35rem; font-weight: 700; margin: 2rem 0 0.75rem; letter-spacing: -0.02em; line-height: 1.3; }
    .prose h3 { font-size: 1.12rem; font-weight: 600; margin: 1.5rem 0 0.55rem; letter-spacing: -0.01em; }
    .prose h4 { font-size: 0.98rem; font-weight: 600; margin: 1.15rem 0 0.4rem; }
    .prose p { margin-bottom: 1.1rem; color: var(--text-muted); line-height: 1.75; font-size: var(--prose-size, 15px); }
    .prose strong { color: var(--text-main); font-weight: 600; }
    .prose ul, .prose ol { margin: 0 0 1.15rem 1.4rem; color: var(--text-muted); }
    .prose li { margin-bottom: 0.35rem; line-height: 1.7; font-size: var(--prose-size, 15px); }
    .prose blockquote {
      border-left: 2px solid var(--border-strong);
      padding: 0.25rem 0 0.25rem 1rem;
      margin: 1.25rem 0;
      color: var(--text-muted);
    }

    /* Clean Code Block */
    .code-box {
      background: #0d1117;
      border: 1px solid var(--border);
      border-radius: var(--radius);
      margin: 1.35rem 0;
      overflow: hidden;
    }
    html.light .code-box {
      background: #18181b;
    }
    .code-header {
      background: rgba(255, 255, 255, 0.03);
      padding: 0.45rem 0.9rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid rgba(255, 255, 255, 0.07);
    }
    .code-lang {
      font-family: var(--font-mono);
      font-size: 0.7rem;
      text-transform: uppercase;
      color: #a1a1aa;
      letter-spacing: 0.05em;
    }
    .copy-pill {
      background: rgba(255, 255, 255, 0.07);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: #e4e4e7;
      font-family: var(--font-sans);
      font-size: 0.72rem;
      font-weight: 500;
      padding: 0.2rem 0.55rem;
      border-radius: 5px;
      cursor: pointer;
      transition: background 0.15s;
    }
    .copy-pill:hover { background: rgba(255, 255, 255, 0.14); }
    .code-box pre {
      padding: 1rem 1.15rem;
      overflow-x: auto;
      font-family: var(--font-mono);
      font-size: 0.85rem;
      color: #e4e4e7;
      line-height: 1.6;
    }
    .prose code {
      font-family: var(--font-mono);
      font-size: 0.85em;
      background: var(--bg-card-hover);
      border: 1px solid var(--border);
      padding: 0.12rem 0.38rem;
      border-radius: 5px;
      color: var(--primary);
    }
    .prose pre code {
      background: transparent;
      padding: 0;
      border: none;
      color: inherit;
    }

    /* Tables */
    .table-wrap {
      width: 100%;
      overflow-x: auto;
      margin: 1.35rem 0;
      border-radius: var(--radius);
      border: 1px solid var(--border);
    }
    .prose table {
      width: 100%;
      border-collapse: collapse;
    }
    .prose th, .prose td {
      padding: 0.7rem 1rem;
      border-bottom: 1px solid var(--border);
      text-align: left;
      font-size: 0.88rem;
    }
    .prose tr:last-child td { border-bottom: none; }
    .prose th {
      background: var(--bg);
      font-weight: 600;
      color: var(--text-main);
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .prose td { color: var(--text-muted); }
    .prose a {
      color: var(--primary);
      text-decoration: underline;
      text-underline-offset: 3px;
    }
    .prose a.wikilink {
      color: var(--primary);
      font-weight: 500;
      text-decoration: none;
      border-bottom: 1px dashed var(--primary);
      cursor: pointer;
    }
    .prose a.wikilink:hover {
      border-bottom-style: solid;
    }
    .prose hr {
      border: none;
      border-top: 1px solid var(--border);
      margin: 1.75rem 0;
    }

    /* Obsidian Callouts */
    .callout {
      border-radius: var(--radius);
      padding: 0.95rem 1.15rem;
      margin: 1.35rem 0;
      border: 1px solid var(--border);
      border-left: 3px solid var(--primary);
      background: var(--primary-light);
    }
    .callout-title {
      display: flex;
      align-items: center;
      gap: 0.45rem;
      font-weight: 600;
      font-size: 0.88rem;
      color: var(--text-main);
      margin-bottom: 0.4rem;
    }
    .callout-body p:last-child, .callout-body ul:last-child, .callout-body ol:last-child {
      margin-bottom: 0;
    }
    .callout-warning, .callout-caution {
      border-left-color: var(--warning);
      background: rgba(245, 158, 11, 0.08);
    }
    .callout-important {
      border-left-color: var(--danger);
      background: rgba(244, 63, 94, 0.08);
    }
    .callout-tip {
      border-left-color: var(--accent);
      background: rgba(16, 185, 129, 0.08);
    }

    /* Math & Mermaid */
    .math-block {
      margin: 1.25rem 0;
      padding: 0.9rem 1.15rem;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow-x: auto;
      text-align: center;
    }
    .mermaid-wrap {
      margin: 1.35rem 0;
      padding: 1.1rem;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow-x: auto;
      display: flex;
      justify-content: center;
    }
    .mermaid svg { max-width: 100%; height: auto; }
    .md-figure { margin: 1.35rem 0; text-align: center; }
    .md-figure img { max-width: 100%; border-radius: var(--radius); border: 1px solid var(--border); }

    /* Pager */
    .doc-pager {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 0.85rem;
      margin-top: 2.5rem;
      padding-top: 1.5rem;
      border-top: 1px solid var(--border);
    }
    .pager-btn {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 0.8rem 1rem;
      text-align: left;
      cursor: pointer;
      transition: border-color 0.15s, background 0.15s;
      color: var(--text-main);
      font-family: var(--font-sans);
    }
    .pager-btn:hover {
      border-color: var(--border-strong);
      background: var(--bg-card-hover);
    }
    .pager-btn.next { text-align: right; }
    .pager-dir {
      font-size: 0.72rem;
      color: var(--text-sub);
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .pager-title {
      font-size: 0.86rem;
      font-weight: 600;
      margin-top: 0.2rem;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    /* Search Dropdown */
    .search-results-dropdown {
      display: none;
      position: absolute;
      top: calc(100% + 0.45rem);
      left: 0;
      right: 0;
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius);
      box-shadow: var(--shadow-md);
      max-height: 70vh;
      overflow-y: auto;
      z-index: 90;
    }
    .search-results-dropdown.open { display: block; }
    .search-result-item {
      padding: 0.75rem 0.95rem;
      border-bottom: 1px solid var(--border);
      cursor: pointer;
      transition: background 0.12s;
    }
    .search-result-item:last-child { border-bottom: none; }
    .search-result-item:hover { background: var(--bg-card-hover); }
    .search-res-top {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      margin-bottom: 0.2rem;
    }
    .search-res-code {
      font-family: var(--font-mono);
      font-size: 0.7rem;
      font-weight: 600;
      padding: 0.1rem 0.4rem;
      border-radius: 4px;
      background: var(--primary-light);
      color: var(--primary);
    }
    .search-res-title {
      font-weight: 600;
      font-size: 0.84rem;
      color: var(--text-main);
    }
    .search-res-snippet {
      font-size: 0.76rem;
      color: var(--text-muted);
      line-height: 1.4;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .search-res-snippet mark {
      background: var(--primary-light);
      color: var(--primary);
      padding: 0 2px;
      border-radius: 3px;
    }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      top: 0; right: 0; bottom: 0; left: 0;
      z-index: 100;
      background: rgba(0, 0, 0, 0.75);
      backdrop-filter: blur(6px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 1rem;
    }
    .modal-backdrop.open { display: flex; }
    .modal-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-xl);
      max-width: 960px;
      width: 100%;
      max-height: 90vh;
      overflow: auto;
      padding: 1.15rem;
      box-shadow: var(--shadow-md);
    }
    .modal-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.85rem;
    }
    .modal-head h3 { font-size: 0.95rem; font-weight: 600; }
    .modal-card img { width: 100%; border-radius: var(--radius); display: block; }

    /* Mobile Bottom Nav */
    .mobile-bottom-nav {
      display: none;
      position: fixed;
      bottom: calc(0.85rem + env(safe-area-inset-bottom));
      left: 50%;
      transform: translateX(-50%);
      width: min(calc(100% - 1.5rem), 380px);
      z-index: 60;
      background: rgba(17, 17, 20, 0.86);
      backdrop-filter: blur(18px) saturate(160%);
      -webkit-backdrop-filter: blur(18px) saturate(160%);
      border: 1px solid var(--border-strong);
      border-radius: 9999px;
      padding: 0.32rem;
      gap: 0.25rem;
      justify-content: space-between;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }
    html.light .mobile-bottom-nav {
      background: rgba(255, 255, 255, 0.88);
      box-shadow: 0 10px 28px rgba(9, 9, 11, 0.12), inset 0 1px 0 rgba(255, 255, 255, 0.8);
    }
    .mobile-nav-btn {
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 0.18rem;
      padding: 0.42rem 0.25rem;
      border: none;
      background: transparent;
      color: var(--text-sub);
      font-family: var(--font-sans);
      font-size: 0.66rem;
      font-weight: 500;
      cursor: pointer;
      border-radius: 9999px;
      transition: background 0.16s, color 0.16s, transform 0.12s;
    }
    .mobile-nav-btn:active {
      transform: scale(0.95);
    }
    .mobile-nav-btn.active {
      background: var(--primary-light);
      color: var(--primary);
      font-weight: 600;
    }

    .reader-mobile-bar { display: none; }
    .drawer-backdrop {
      display: none;
      position: fixed;
      top: 0; right: 0; bottom: 0; left: 0;
      z-index: 105;
      background: rgba(0, 0, 0, 0.65);
      backdrop-filter: blur(4px);
    }
    .drawer-backdrop.open { display: block; }
    .drawer-head {
      display: none;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 0.75rem;
      margin-bottom: 0.75rem;
      border-bottom: 1px solid var(--border);
    }
    .drawer-head span { font-size: 0.85rem; font-weight: 600; color: var(--text-main); }

    @media (max-width: 900px) {
      .reader-top-bar { display: none; }
      .reader-mobile-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        padding-bottom: 0.75rem;
        margin-bottom: 0.85rem;
        border-bottom: 1px solid var(--border);
      }
      .reader-mobile-title {
        flex: 1;
        min-width: 0;
        text-align: center;
        font-size: 0.84rem;
        font-weight: 600;
        color: var(--text-main);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      .reader-split { grid-template-columns: 1fr; gap: 0; }
      .reader-sidebar {
        position: fixed;
        top: 0;
        left: 0;
        bottom: 0;
        width: min(85vw, 310px);
        max-height: 100vh;
        z-index: 110;
        background: var(--bg-surface);
        border-right: 1px solid var(--border-strong);
        padding: 1rem 0.85rem 2rem;
        transform: translateX(-105%);
        transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
        overflow-y: auto;
        box-shadow: var(--shadow-md);
      }
      .reader-sidebar.drawer-open { transform: translateX(0); }
      .drawer-head { display: flex; }
      .sidebar-mobile-toggle { display: none; }
      .reader-sidebar.collapsed .doc-nav-list,
      .reader-sidebar.collapsed .sidebar-heading { display: flex; }
      .reader-sidebar .sidebar-heading { display: none; }
      .doc-container { padding: 1.5rem 1.25rem; }
      .doc-pager { grid-template-columns: 1fr; }
    }

    .mobile-search-btn { display: none; }
    .search-modal {
      position: fixed;
      top: 0; right: 0; bottom: 0; left: 0;
      z-index: 120;
      background: rgba(0, 0, 0, 0.72);
      backdrop-filter: blur(8px);
      display: none;
      flex-direction: column;
      padding: 0.75rem;
    }
    .search-modal.open { display: flex; }
    .search-modal-box {
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-xl);
      overflow: hidden;
      display: flex;
      flex-direction: column;
      max-height: 85vh;
      box-shadow: var(--shadow-md);
    }
    .search-modal-head {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      padding: 0.65rem 0.85rem;
      border-bottom: 1px solid var(--border);
    }
    .search-modal-input {
      flex: 1;
      border: none;
      background: transparent;
      color: var(--text-main);
      font-family: var(--font-sans);
      font-size: 0.95rem;
      outline: none;
    }
    .search-modal-list {
      overflow-y: auto;
      max-height: 70vh;
    }

    @media (max-width: 768px) {
      .header-inner { padding: 0 1rem; height: 54px; gap: 0.65rem; }
      .search-wrapper { display: none; }
      .mobile-search-btn { display: flex; }
      .brand-info span { display: inline; font-size: 0.72rem; }
      .main-body { padding: 1rem 1rem 5.5rem; }
      .overview-bar { padding-bottom: 1rem; margin-bottom: 1.25rem; }
      .overview-title h2 { font-size: 1.28rem; }
      .filter-pills-row { flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none; padding-bottom: 0.25rem; }
      .filter-pills-row::-webkit-scrollbar { display: none; }
      .pill-btn { flex-shrink: 0; }
      .nav-tabs { display: none; }
      .mobile-bottom-nav { display: flex; }
      .courses-grid, .edt-cards-list { grid-template-columns: 1fr; }
      .timetable-wrap { padding: 1rem; }
      .doc-container {
        background: transparent;
        border: none;
        border-radius: 0;
        padding: 0.25rem 0 0;
      }
      .prose h1 { font-size: 1.42rem; }
      .prose h2 { font-size: 1.18rem; margin-top: 1.6rem; }
      .prose h3 { font-size: 1.02rem; }
      .prose p, .prose li { font-size: 0.94rem; line-height: 1.7; }
      .katex-display { overflow-x: auto; overflow-y: hidden; padding: 0.25rem 0; max-width: 100%; }
      .math-block, .mermaid-wrap, .code-box, .table-wrap { max-width: 100%; }
      .footer { padding-bottom: 5.5rem; }
    }

    /* Reading Progress, Tools, Flashcards & Print */
    .read-progress-bar {
      position: fixed;
      top: 0;
      left: 0;
      height: 2.5px;
      width: 0%;
      background: var(--primary-solid);
      z-index: 95;
      transition: width 0.08s linear;
      pointer-events: none;
    }
    .doc-actions-group {
      display: flex;
      align-items: center;
      gap: 0.4rem;
      flex-wrap: wrap;
    }
    .btn-tool {
      display: inline-flex;
      align-items: center;
      gap: 0.3rem;
      padding: 0.32rem 0.65rem;
      border-radius: 9999px;
      border: 1px solid var(--border);
      background: var(--bg);
      color: var(--text-muted);
      font-family: var(--font-sans);
      font-size: 0.76rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s;
    }
    .btn-tool:hover {
      border-color: var(--border-strong);
      color: var(--text-main);
    }
    .btn-tool.active {
      background: var(--primary-light);
      color: var(--primary);
      border-color: rgba(99, 102, 241, 0.35);
      font-weight: 600;
    }
    .fc-hidden .fc-answer {
      display: none;
    }
    .fc-reveal-btn {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      margin-top: 0.35rem;
      padding: 0.28rem 0.7rem;
      border-radius: 6px;
      border: 1px dashed var(--primary);
      background: var(--primary-light);
      color: var(--primary);
      font-family: var(--font-sans);
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
    }
    .fc-item.revealed .fc-answer {
      display: inline;
    }
    .fc-item.revealed .fc-reveal-btn {
      display: none;
    }

    @media print {
      body { background: #fff !important; color: #000 !important; }
      .header, .nav-tabs, .mobile-bottom-nav, .reader-top-bar, .reader-mobile-bar,
      .reader-sidebar, .doc-meta-bar, .doc-pager, .footer, .read-progress-bar,
      .drawer-backdrop, .modal-backdrop, .search-modal { display: none !important; }
      .main-body { padding: 0 !important; max-width: 100% !important; }
      .reader-split { display: block !important; }
      .doc-container { border: none !important; background: #fff !important; padding: 0 !important; }
      .doc-container-inner { max-width: 100% !important; }
      .prose p, .prose li, .prose td { color: #18181b !important; }
      .prose h1, .prose h2, .prose h3, .prose strong { color: #000 !important; }
      .fc-hidden .fc-answer { display: inline !important; }
      .fc-reveal-btn { display: none !important; }
    }

    .offline-pill {
      display: none;
      align-items: center;
      gap: 0.35rem;
      padding: 0.25rem 0.6rem;
      border-radius: 9999px;
      font-size: 0.72rem;
      font-weight: 600;
      background: rgba(245, 158, 11, 0.12);
      color: var(--warning);
      border: 1px solid rgba(245, 158, 11, 0.3);
      white-space: nowrap;
    }
    .offline-pill.visible { display: inline-flex; }

    /* Pinned Favorites & Local Quick Notes */
    .pinned-section { margin-bottom: 1.75rem; }
    .pinned-grid {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .pinned-chip {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      padding: 0.42rem 0.78rem;
      border-radius: var(--radius-sm);
      background: var(--bg-surface);
      border: 1px solid var(--border);
      color: var(--text-main);
      font-size: 0.8rem;
      font-weight: 500;
      cursor: pointer;
      transition: border-color 0.15s, background 0.15s;
    }
    .pinned-chip:hover {
      background: var(--bg-card-hover);
      border-color: var(--primary);
    }
    .pinned-chip-code {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 600;
      color: var(--primary);
    }
    .local-note-box {
      margin-top: 2rem;
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 0.85rem 1rem;
    }
    .local-note-box summary {
      font-size: 0.83rem;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 0.45rem;
      list-style: none;
    }
    .local-note-box summary::-webkit-details-marker { display: none; }
    .local-note-textarea {
      width: 100%;
      min-height: 90px;
      margin-top: 0.75rem;
      padding: 0.65rem 0.8rem;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      color: var(--text-main);
      font-family: var(--font-sans);
      font-size: 0.86rem;
      line-height: 1.55;
      resize: vertical;
      outline: none;
    }
    .local-note-textarea:focus {
      border-color: var(--primary);
    }
    @media print {
      .local-note-box, .pinned-section { display: none !important; }
    }

    /* Footer */
    .footer {
      border-top: 1px solid var(--border);
      padding: 1.5rem;
      text-align: center;
      color: var(--text-sub);
      font-size: 0.8rem;
      margin-top: auto;
    }
  </style>

</head>
<body>
  <div id="readProgressBar" class="read-progress-bar"></div>

  <!-- Header -->
  <header class="header">
    <div class="header-inner">
      <div class="brand" onclick="app.setView('l3')">
        <div class="brand-mark">ICT</div>
        <div class="brand-info">
          <h1>ICT4D · L3</h1>
          <span>UY1 · Salle S107</span>
        </div>
      </div>

      <div class="search-wrapper">
        <span class="search-icon">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        </span>
        <input type="text" class="search-input" id="globalSearch" placeholder="Rechercher un cours, une notion, une formule..." oninput="app.search(this.value)" onfocus="if(this.value.trim()) app.search(this.value)" autocomplete="off">
        <span class="search-kbd">/</span>
        <div id="searchResults" class="search-results-dropdown"></div>
      </div>

      <div class="header-actions">
        <span class="offline-pill" id="offlinePill" title="Mode hors-ligne actif (cache local)">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><line x1="2" x2="22" y1="2" y2="22"/><path d="M8.5 16.5a5 5 0 0 1 7 0"/><path d="M2 8.82a15 15 0 0 1 4.17-2.65"/><path d="M10.66 5c4.01-.36 8.14.9 11.34 3.76"/><path d="M16.85 11.25a10 10 0 0 1 2.22 1.68"/><path d="M5 13a10 10 0 0 1 5.24-2.76"/><line x1="12" x2="12.01" y1="20" y2="20"/></svg>
          Hors-ligne
        </span>
        <button class="btn-icon mobile-search-btn" onclick="app.openSearchModal()" title="Rechercher" aria-label="Rechercher">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        </button>
        <button class="btn-icon" id="themeBtn" onclick="app.toggleTheme()" title="Changer de thème" aria-label="Changer de thème"></button>
      </div>
    </div>
  </header>

  <!-- Main Body -->
  <main class="main-body">

    <!-- Navigation Tabs -->
    <div class="nav-tabs" role="tablist">
      <button class="nav-tab-btn active" id="tabL3" onclick="app.setView('l3')">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>
        Licence 3
        <span class="pill-count" id="badgeL3">11</span>
      </button>
      <button class="nav-tab-btn" id="tabEdt" onclick="app.setView('edt')">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="4" rx="2" ry="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/></svg>
        Emploi du Temps
        <span class="pill-count">S107</span>
      </button>
      <button class="nav-tab-btn" id="tabL2" onclick="app.setView('l2')">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="5" x="2" y="3" rx="1"/><path d="M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"/><path d="M10 12h4"/></svg>
        Archives L2
        <span class="pill-count" id="badgeL2">8</span>
      </button>
    </div>

    <!-- Dynamic Container for Active Tab -->
    <div id="viewContainer"></div>

    <!-- Document Reader View -->
    <section id="readerView" class="reader-page">
      <div class="reader-top-bar">
        <div class="reader-breadcrumb" id="readerBreadcrumb"></div>
        <button class="btn-return" onclick="app.closeReader()">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>
          Retour
        </button>
      </div>

      <div class="reader-mobile-bar">
        <button class="btn-return" onclick="app.closeReader()" aria-label="Retour">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="m12 19-7-7 7-7"/><path d="M19 12H5"/></svg>
        </button>
        <div class="reader-mobile-title" id="mobileReaderTitle">Cours</div>
        <button class="btn-return" onclick="app.toggleSidebar()">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><line x1="8" x2="21" y1="6" y2="6"/><line x1="8" x2="21" y1="12" y2="12"/><line x1="8" x2="21" y1="18" y2="18"/><line x1="3" x2="3.01" y1="6" y2="6"/><line x1="3" x2="3.01" y1="12" y2="12"/><line x1="3" x2="3.01" y1="18" y2="18"/></svg>
          Fiches
        </button>
      </div>

      <div class="drawer-backdrop" id="drawerBackdrop" onclick="app.closeDrawer()"></div>

      <div class="reader-split">
        <aside class="reader-sidebar collapsed" id="readerSidebar">
          <div class="drawer-head">
            <span id="sidebarToggleLabel">Chapitres et fiches</span>
            <button class="btn-icon" onclick="app.closeDrawer()" aria-label="Fermer" style="border:none;">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
            </button>
          </div>
          <div class="sidebar-heading">Chapitres et fiches</div>
          <ul class="doc-nav-list" id="docList"></ul>
        </aside>

        <article class="doc-container">
          <div class="doc-container-inner">
            <div class="doc-meta-bar" id="docMetaBar"></div>
            <div id="docToc"></div>
            <div id="docMarkdown" class="prose"></div>
            <div id="docQuickNote"></div>
            <div id="docPager" class="doc-pager"></div>
          </div>
        </article>
      </div>
    </section>

  </main>

  <footer class="footer">
    <p>Filière ICT4D · Département d'Informatique · Université de Yaoundé I</p>
  </footer>

  <!-- Mobile Bottom Navigation -->
  <nav class="mobile-bottom-nav" aria-label="Navigation mobile">
    <button class="mobile-nav-btn active" id="mTabL3" onclick="app.setView('l3')">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>
      <span>L3 Cours</span>
    </button>
    <button class="mobile-nav-btn" id="mTabEdt" onclick="app.setView('edt')">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="4" rx="2" ry="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/></svg>
      <span>EDT</span>
    </button>
    <button class="mobile-nav-btn" id="mTabL2" onclick="app.setView('l2')">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="5" x="2" y="3" rx="1"/><path d="M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"/><path d="M10 12h4"/></svg>
      <span>Archives</span>
    </button>
    <button class="mobile-nav-btn" onclick="app.focusSearch()">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
      <span>Chercher</span>
    </button>
  </nav>

  <!-- Official Timetable Image Modal -->
  <div class="modal-backdrop" id="edtImageModal" onclick="if(event.target===this) app.closeEdtModal()">
    <div class="modal-card">
      <div class="modal-head">
        <h3>Emploi du temps officiel — ICTL3 Semestre 1</h3>
        <button class="btn-outline" onclick="app.closeEdtModal()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
          Fermer
        </button>
      </div>
      <img src="assets/EDT-ICTL3-S1.png" alt="Emploi du temps officiel ICTL3 Semestre 1" loading="lazy">
    </div>
  </div>

  <!-- Mobile Full-Screen Search Modal -->
  <div class="search-modal" id="searchModal" onclick="if(event.target===this) app.closeSearchModal()">
    <div class="search-modal-box">
      <div class="search-modal-head">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" style="color:var(--text-sub); flex-shrink:0;"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        <input type="text" class="search-modal-input" id="mobileSearchInput" placeholder="Rechercher un cours, une notion, une formule..." oninput="app.searchMobile(this.value)" autocomplete="off">
        <button class="btn-icon" onclick="app.closeSearchModal()" aria-label="Fermer" style="border:none;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>
        </button>
      </div>
      <div class="search-modal-list" id="mobileSearchResults"></div>
    </div>
  </div>

  <script>
    const DATA = """ + data_json + """;

    const ICONS = {
      'book': '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
      'database': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/><path d="M3 12c0 1.66 4 3 9 3s9-1.34 9-3"/>',
      'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/>',
      'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
      'cpu': '<rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9" rx="1"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
      'smartphone': '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>',
      'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
      'network': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
      'bar-chart': '<line x1="12" x2="12" y1="20" y2="10"/><line x1="18" x2="18" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="16"/>',
      'code': '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
      'languages': '<path d="m5 8 6 6"/><path d="m4 14 6-6 2-3"/><path d="M2 5h12"/><path d="M7 2h1"/><path d="m22 22-5-10-5 10"/><path d="M14 18h6"/>',
      'terminal': '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
      'box': '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
      'git-branch': '<line x1="6" x2="6" y1="3" y2="15"/><circle cx="18" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M18 9a9 9 0 0 1-9 9"/>',
      'radio': '<path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"/><path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"/><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"/><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"/>',
      'sparkles': '<path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/>',
      'calendar': '<rect width="18" height="18" x="3" y="4" rx="2" ry="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/>',
      'archive': '<rect width="20" height="5" x="2" y="3" rx="1"/><path d="M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"/><path d="M10 12h4"/>',
      'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
      'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
      'moon': '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
      'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
      'map-pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
      'file-text': '<path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/>',
      'folder': '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
      'check': '<polyline points="20 6 9 17 4 12"/>',
      'arrow-left': '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
      'arrow-right': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
      'chevron-right': '<path d="m9 18 6-6-6-6"/>',
      'chevron-down': '<path d="m6 9 6 6 6-6"/>',
      'image': '<rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>',
      'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
      'alert': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
      'flame': '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
      'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
      'list': '<line x1="8" x2="21" y1="6" y2="6"/><line x1="8" x2="21" y1="12" y2="12"/><line x1="8" x2="21" y1="18" y2="18"/><line x1="3" x2="3.01" y1="6" y2="6"/><line x1="3" x2="3.01" y1="12" y2="12"/><line x1="3" x2="3.01" y1="18" y2="18"/>',
      'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
      'bookmark': '<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/>',
      'edit': '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>'
    };

    function icon(name, size = 16, cls = '') {
      const path = ICONS[name] || ICONS['book'];
      return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" class="svg-icon ${cls}" aria-hidden="true">${path}</svg>`;
    }

    function slugifyHeading(text) {
      return 'sec-' + text.toLowerCase()
        .replace(/<[^>]+>/g, '')
        .normalize('NFD').replace(/[\\u0300-\\u036f]/g, '')
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-+|-+$/g, '');
    }

    // Robust Obsidian-compatible Markdown Renderer
    function renderMarkdown(md, tocOut = null) {
      if (!md) return "";

      const codeBlocks = [];
      const mathBlocks = [];
      const inlineCodes = [];

      let text = md.replace(/\\r\\n/g, '\\n');

      // 1. Isolate fenced code blocks (including mermaid)
      text = text.replace(/```([a-z0-9_-]*)\\n([\\s\\S]*?)```/gim, (m, lang, code) => {
        const idx = codeBlocks.length;
        const cleanLang = (lang || '').trim().toLowerCase();
        if (cleanLang === 'mermaid') {
          codeBlocks.push(`<div class="mermaid-wrap"><div class="mermaid">${code.trim()}</div></div>`);
        } else {
          const escaped = code.trim().replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
          const langBadge = `<span class="code-lang">${cleanLang || 'code'}</span>`;
          codeBlocks.push(
            `<div class="code-box"><div class="code-header">${langBadge}<button class="copy-pill" onclick="app.copyCode(this)">Copier</button></div><pre><code>${escaped}</code></pre></div>`
          );
        }
        return `\\n@@CODE_BLOCK_${idx}@@\\n`;
      });

      // 2. Isolate display math $$...$$ (no lookbehind for iOS <16.4 compat)
      text = text.replace(/(^|[^\\\\])\\$\\$([\\s\\S]+?)\\$\\$/g, (m, pre, tex) => {
        const idx = mathBlocks.length;
        mathBlocks.push({ display: true, tex: tex.trim() });
        return `${pre}\\n@@MATH_BLOCK_${idx}@@\\n`;
      });

      // 3. Isolate inline math $...$ (no lookbehind for iOS <16.4 compat)
      text = text.replace(/(^|[^\\\\])\\$([^\\n$]+?)\\$/g, (m, pre, tex) => {
        const idx = mathBlocks.length;
        mathBlocks.push({ display: false, tex: tex.trim() });
        return `${pre}@@MATH_BLOCK_${idx}@@`;
      });

      // 4. Isolate inline code `...`
      text = text.replace(/`([^`\\n]+)`/g, (m, code) => {
        const idx = inlineCodes.length;
        const escaped = code.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        inlineCodes.push(`<code>${escaped}</code>`);
        return `@@INLINE_CODE_${idx}@@`;
      });

      // 5. Escape remaining raw HTML
      text = text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

      function formatInline(str) {
        // Obsidian image embeds ![[file]] or ![[file|alt]]
        str = str.replace(/!\\[\\[([^\\]\\|]+)(?:\\|([^\\]]+))?\\]\\]/g, (m, file, alt) => {
          const f = file.trim();
          const a = (alt || f).trim();
          return `<figure class="md-figure"><img src="assets/${encodeURIComponent(f)}" alt="${a}" loading="lazy"></figure>`;
        });
        // Standard markdown images ![alt](url)
        str = str.replace(/!\\[([^\\]]*)\\]\\(([^)]+)\\)/g, (m, alt, url) => {
          return `<figure class="md-figure"><img src="${url.trim()}" alt="${alt.trim()}" loading="lazy"></figure>`;
        });
        // Standard markdown links [label](url)
        str = str.replace(/\\[([^\\]]+)\\]\\(([^)]+)\\)/g, (m, label, url) => {
          return `<a href="${url.trim()}" target="_blank" rel="noopener noreferrer">${label}</a>`;
        });
        // Wikilinks [[target|label]] and [[target]]
        str = str.replace(/\\[\\[([^\\]\\|]+)\\|([^\\]]+)\\]\\]/g, (m, target, label) => {
          const safeTarget = target.trim().replace(/'/g, "\\\\'");
          return `<a class="wikilink" onclick="app.openWikilink('${safeTarget}')">${label.trim()}</a>`;
        });
        str = str.replace(/\\[\\[([^\\]]+)\\]\\]/g, (m, target) => {
          const safeTarget = target.trim().replace(/'/g, "\\\\'");
          const display = target.includes('#') ? target.split('#').pop() : target;
          return `<a class="wikilink" onclick="app.openWikilink('${safeTarget}')">${display.trim()}</a>`;
        });
        // Bold, Italic, Strikethrough
        str = str.replace(/\\*\\*\\*([^*]+)\\*\\*\\*/g, '<strong><em>$1</em></strong>');
        str = str.replace(/\\*\\*([^*]+)\\*\\*/g, '<strong>$1</strong>');
        str = str.replace(/(^|[^\\w*])\\*([^\\s*][^*]*?)\\*(?!\\w)/g, '$1<em>$2</em>');
        str = str.replace(/~~([^~]+)~~/g, '<del>$1</del>');
        return str;
      }

      function renderLinesBlock(lines) {
        const out = [];
        let i = 0;

        while (i < lines.length) {
          const line = lines[i];
          const trimmed = line.trim();

          if (!trimmed) {
            i++;
            continue;
          }

          // Placeholder block
          if (/^@@(CODE|MATH)_BLOCK_\\d+@@$/.test(trimmed)) {
            out.push(trimmed);
            i++;
            continue;
          }

          // Horizontal rule
          if (/^(-{3,}|\\*{3,}|_{3,})$/.test(trimmed)) {
            out.push('<hr>');
            i++;
            continue;
          }

          // Headings
          const hMatch = trimmed.match(/^(#{1,6})\\s+(.*)$/);
          if (hMatch) {
            const level = hMatch[1].length;
            const rawText = hMatch[2].trim();
            const id = slugifyHeading(rawText);
            if (tocOut && level >= 2 && level <= 3) {
              tocOut.push({ level, text: rawText.replace(/\\*\\*|\\*|`|\\[\\[|\\]\\]/g, ''), id });
            }
            out.push(`<h${level} id="${id}">${formatInline(rawText)}</h${level}>`);
            i++;
            continue;
          }

          // Blockquotes & Obsidian Callouts
          if (trimmed.startsWith('&gt;')) {
            const quoteLines = [];
            while (i < lines.length && lines[i].trim().startsWith('&gt;')) {
              quoteLines.push(lines[i].trim().replace(/^&gt;\\s?/, ''));
              i++;
            }
            const first = quoteLines[0] || '';
            const calloutMatch = first.match(/^\\[!(NOTE|INFO|TIP|WARNING|IMPORTANT|CAUTION|EXAMPLE|QUESTION)\\]\\s*(.*)$/i);
            if (calloutMatch) {
              const type = calloutMatch[1].toUpperCase();
              const customTitle = calloutMatch[2].trim();
              const iconMap = {
                NOTE: 'file-text', INFO: 'info', TIP: 'sparkles', WARNING: 'alert',
                IMPORTANT: 'flame', CAUTION: 'alert', EXAMPLE: 'code', QUESTION: 'info'
              };
              const bodyHtml = renderLinesBlock(quoteLines.slice(1));
              out.push(
                `<div class="callout callout-${type.toLowerCase()}"><div class="callout-title">${icon(iconMap[type] || 'info', 16)}<span>${formatInline(customTitle || type)}</span></div><div class="callout-body">${bodyHtml}</div></div>`
              );
            } else {
              const bodyHtml = renderLinesBlock(quoteLines);
              out.push(`<blockquote>${bodyHtml}</blockquote>`);
            }
            continue;
          }

          // Tables
          if (trimmed.startsWith('|') && i + 1 < lines.length && /^\\|[\\s\\-:|]+\\|$/.test(lines[i + 1].trim())) {
            const splitRow = (row) => {
              let r = row.trim();
              if (r.startsWith('|')) r = r.slice(1);
              if (r.endsWith('|')) r = r.slice(0, -1);
              return r.split('|').map(c => c.trim());
            };
            const headers = splitRow(trimmed);
            i += 2; // skip header & separator
            const rows = [];
            while (i < lines.length && lines[i].trim().startsWith('|')) {
              rows.push(splitRow(lines[i]));
              i++;
            }
            const ths = headers.map(h => `<th>${formatInline(h)}</th>`).join('');
            const trs = rows.map(r => `<tr>${r.map(c => `<td>${formatInline(c)}</td>`).join('')}</tr>`).join('');
            out.push(`<div class="table-wrap"><table><thead><tr>${ths}</tr></thead><tbody>${trs}</tbody></table></div>`);
            continue;
          }

          // Lists (ordered & unordered, with nesting)
          const listMatch = line.match(/^(\\s*)([-*+]|\\d+\\.)\\s+(.*)$/);
          if (listMatch) {
            const listItems = [];
            while (i < lines.length) {
              const lm = lines[i].match(/^(\\s*)([-*+]|\\d+\\.)\\s+(.*)$/);
              if (!lm) break;
              listItems.push({
                indent: lm[1].length,
                ordered: /\\d+\\./.test(lm[2]),
                text: lm[3]
              });
              i++;
            }

            const buildList = (items, minIndent) => {
              if (!items.length) return '';
              const tag = items[0].ordered ? 'ol' : 'ul';
              let res = `<${tag}>`;
              let idx = 0;
              while (idx < items.length) {
                const cur = items[idx];
                res += `<li>${formatInline(cur.text)}`;
                const sub = [];
                while (idx + 1 < items.length && items[idx + 1].indent > cur.indent) {
                  idx++;
                  sub.push(items[idx]);
                }
                if (sub.length) {
                  res += buildList(sub, sub[0].indent);
                }
                res += `</li>`;
                idx++;
              }
              res += `</${tag}>`;
              return res;
            };

            out.push(buildList(listItems, listItems[0].indent));
            continue;
          }

          // Paragraph
          const paraLines = [];
          while (i < lines.length) {
            const l = lines[i];
            const t = l.trim();
            if (!t || /^(#{1,6}\\s|&gt;|[-*+]\\s|\\d+\\.\\s|\\||-{3,}|\\*{3,}|@@(CODE|MATH)_BLOCK_\\d+@@)/.test(t)) {
              break;
            }
            paraLines.push(t);
            i++;
          }
          if (paraLines.length) {
            out.push(`<p>${formatInline(paraLines.join('<br>'))}</p>`);
          }
        }

        return out.join('\\n');
      }

      let html = renderLinesBlock(text.split('\\n'));

      // Restore placeholders
      html = html.replace(/@@INLINE_CODE_(\\d+)@@/g, (m, idx) => inlineCodes[idx] || '');
      html = html.replace(/@@MATH_BLOCK_(\\d+)@@/g, (m, idx) => {
        const item = mathBlocks[idx];
        if (!item) return '';
        const esc = item.tex.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        return item.display
          ? `<div class="math-block" data-tex="${esc.replace(/"/g, '&quot;')}">$$${esc}$$</div>`
          : `<span class="math-inline" data-tex="${esc.replace(/"/g, '&quot;')}">$${esc}$</span>`;
      });
      html = html.replace(/@@CODE_BLOCK_(\\d+)@@/g, (m, idx) => codeBlocks[idx] || '');

      return html;
    }

    function storageGet(key, fallback = null) {
      try { const v = localStorage.getItem(key); return v === null ? fallback : v; } catch (e) { return fallback; }
    }
    function storageSet(key, val) {
      try { localStorage.setItem(key, val); } catch (e) {}
    }
    function storageJson(key, fallback) {
      try { const v = localStorage.getItem(key); return v ? JSON.parse(v) : fallback; } catch (e) { return fallback; }
    }

    class App {
      constructor() {
        this.currentView = 'l3';
        this.activeCourse = null;
        this.activeNoteIdx = 0;
        this.searchQuery = '';
        this.edtDay = 'Tous';
        this.favGroup = storageGet('ict_group', 'Tous');
        this.edtGroup = this.favGroup;
        this.fontSize = parseInt(storageGet('ict_fontsize', '15'), 10) || 15;
        this.flashcardsMode = false;
        this.revisedMap = storageJson('ict_revised', {});
        this.pinnedMap = storageJson('ict_pinned', {});
        this.notesMap = storageJson('ict_mynotes', {});
        this.init();
      }

      init() {
        document.getElementById('badgeL3').innerText = DATA.l3.length;
        document.getElementById('badgeL2').innerText = DATA.l2.length;
        this.updateThemeBtn();
        this.applyFontSize();
        this.updateOfflineStatus();
        window.addEventListener('online', () => this.updateOfflineStatus());
        window.addEventListener('offline', () => this.updateOfflineStatus());
        window.addEventListener('scroll', () => this.updateScrollProgress(), { passive: true });
        window.addEventListener('hashchange', () => this.applyHash());
        if (window.location.hash) {
          this.applyHash();
        } else {
          this.render();
        }
      }

      updateThemeBtn() {
        const btn = document.getElementById('themeBtn');
        if (!btn) return;
        const isLight = document.documentElement.classList.contains('light');
        btn.innerHTML = icon(isLight ? 'moon' : 'sun', 16);
      }

      updateOfflineStatus() {
        const pill = document.getElementById('offlinePill');
        if (pill) pill.classList.toggle('visible', !navigator.onLine);
      }

      getNoteKey(course, note) {
        return `${course.code}/${note.rel_path || note.filename}`;
      }

      isRevised(course, note) {
        return !!this.revisedMap[this.getNoteKey(course, note)];
      }

      toggleRevised() {
        if (!this.activeCourse) return;
        const note = this.activeCourse.notes[this.activeNoteIdx];
        const key = this.getNoteKey(this.activeCourse, note);
        if (this.revisedMap[key]) {
          delete this.revisedMap[key];
        } else {
          this.revisedMap[key] = true;
        }
        storageSet('ict_revised', JSON.stringify(this.revisedMap));
        this.renderSidebar();
        this.renderDocMeta();
      }

      isPinned(course, note) {
        return !!this.pinnedMap[this.getNoteKey(course, note)];
      }

      togglePin() {
        if (!this.activeCourse) return;
        const note = this.activeCourse.notes[this.activeNoteIdx];
        const key = this.getNoteKey(this.activeCourse, note);
        if (this.pinnedMap[key]) {
          delete this.pinnedMap[key];
        } else {
          this.pinnedMap[key] = true;
        }
        storageSet('ict_pinned', JSON.stringify(this.pinnedMap));
        this.renderDocMeta();
      }

      renderPinnedBanner(courses) {
        const pinned = [];
        for (const c of courses) {
          c.notes.forEach((n, idx) => {
            if (this.isPinned(c, n)) {
              pinned.push({ course: c, note: n, idx });
            }
          });
        }
        if (!pinned.length) return '';
        const chips = pinned.map(p => `
          <button class="pinned-chip" onclick="app.openSearchResult('${p.course.level}', '${p.course.code}', ${p.idx})">
            ${icon('bookmark', 13)}
            <span class="pinned-chip-code">${p.course.code}</span>
            <span>${p.note.slug}</span>
          </button>
        `).join('');
        return `
          <div class="pinned-section">
            <div class="section-header">
              <span class="section-title">${icon('bookmark', 14)} Fiches épinglées</span>
            </div>
            <div class="pinned-grid">${chips}</div>
          </div>
        `;
      }

      getCourseProgress(course) {
        const total = course.notes.length;
        const done = course.notes.filter(n => this.isRevised(course, n)).length;
        return { done, total, pct: total ? Math.round((done / total) * 100) : 0 };
      }

      syncHash(hash) {
        if (window.location.hash !== hash) {
          history.pushState(null, '', hash);
        }
      }

      applyHash() {
        const h = (window.location.hash || '#l3').slice(1);
        if (h === 'l3' || h === 'l2' || h === 'edt') {
          this.setView(h, false);
        } else if (h.startsWith('course/')) {
          const parts = h.split('/');
          const level = parts[1];
          const code = parts[2];
          const noteIdx = parseInt(parts[3] || '0', 10) || 0;
          const pool = level === 'L2' ? DATA.l2 : DATA.l3;
          const c = pool.find(item => item.code === code);
          if (c) {
            this.currentView = level === 'L2' ? 'l2' : 'l3';
            this.activeCourse = c;
            this.activeNoteIdx = Math.min(Math.max(0, noteIdx), c.notes.length - 1);
            this.showReader(false);
            return;
          }
          this.setView('l3', false);
        } else {
          this.setView('l3', false);
        }
      }

      toggleTheme() {
        document.documentElement.classList.toggle('light');
        const isLight = document.documentElement.classList.contains('light');
        document.documentElement.classList.toggle('dark', !isLight);
        storageSet('theme', isLight ? 'light' : 'dark');
        this.updateThemeBtn();
        if (document.getElementById('readerView').style.display === 'block') {
          this.renderMathAndDiagrams(document.getElementById('docMarkdown'));
        }
      }

      focusSearch() {
        if (window.innerWidth <= 768) {
          this.openSearchModal();
          return;
        }
        const input = document.getElementById('globalSearch');
        if (input) {
          input.focus();
          input.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }

      openSearchModal() {
        const modal = document.getElementById('searchModal');
        const input = document.getElementById('mobileSearchInput');
        if (!modal || !input) return;
        modal.classList.add('open');
        setTimeout(() => input.focus(), 50);
        if (input.value.trim().length >= 2) {
          this.searchMobile(input.value);
        }
      }

      closeSearchModal() {
        document.getElementById('searchModal')?.classList.remove('open');
      }

      openEdtModal() {
        document.getElementById('edtImageModal').classList.add('open');
      }

      closeEdtModal() {
        document.getElementById('edtImageModal').classList.remove('open');
      }

      setView(view, updateHash = true) {
        this.currentView = view;
        this.closeReader(false);
        document.getElementById('tabL3').classList.toggle('active', view === 'l3');
        document.getElementById('tabEdt').classList.toggle('active', view === 'edt');
        document.getElementById('tabL2').classList.toggle('active', view === 'l2');
        const mL3 = document.getElementById('mTabL3');
        const mEdt = document.getElementById('mTabEdt');
        const mL2 = document.getElementById('mTabL2');
        if (mL3) mL3.classList.toggle('active', view === 'l3');
        if (mEdt) mEdt.classList.toggle('active', view === 'edt');
        if (mL2) mL2.classList.toggle('active', view === 'l2');
        if (updateHash) this.syncHash('#' + view);
        this.render();
      }

      render() {
        const container = document.getElementById('viewContainer');
        document.getElementById('readerView').style.display = 'none';
        container.style.display = 'block';

        if (this.currentView === 'l3') {
          container.innerHTML = this.renderCoursesView(DATA.l3, 'Licence 3 · Semestre 1', true);
        } else if (this.currentView === 'l2') {
          container.innerHTML = this.renderCoursesView(DATA.l2, 'Archives · Licence 2', false);
        } else if (this.currentView === 'edt') {
          container.innerHTML = this.renderTimetableView();
        }
      }

      renderCoursesView(courses, title, isL3) {
        let filtered = courses;
        if (this.searchQuery) {
          const q = this.searchQuery.toLowerCase();
          filtered = courses.filter(c => c.code.toLowerCase().includes(q) || c.title.toLowerCase().includes(q) || (c.prof && c.prof.toLowerCase().includes(q)));
        }

        filtered = [...filtered].sort((a, b) => (b.has_content ? 1 : 0) - (a.has_content ? 1 : 0));

        const totalNotes = courses.reduce((acc, c) => acc + c.notes_count, 0);
        const totalRevised = courses.reduce((acc, c) => acc + this.getCourseProgress(c).done, 0);
        let todayHtml = isL3 ? this.renderTodayBanner() : '';

        const cards = filtered.map(c => {
          const prog = this.getCourseProgress(c);
          const statusBadge = c.has_content
            ? `<span class="status-pill status-rich">${c.notes_count} fiche${c.notes_count > 1 ? 's' : ''}${c.chapters_count ? ` · ${c.chapters_count} chap.` : ''}</span>`
            : `<span class="status-pill status-empty">En attente</span>`;
          const revBadge = prog.done > 0
            ? `<span class="status-pill status-rich">${icon('check', 12)} ${prog.done}/${prog.total}</span>`
            : '';
          const progBar = prog.done > 0
            ? `<div class="card-progress"><div class="card-progress-fill" style="width:${prog.pct}%"></div></div>`
            : '';

          return `
          <div class="card ${c.has_content ? '' : 'card-empty'}" onclick="app.openCourse('${c.code}', '${c.level}')">
            <div>
              <div class="card-meta-row">
                <div class="card-icon-code">
                  <span class="course-icon-box">${icon(c.icon, 16)}</span>
                  <span class="card-code">${c.code}</span>
                </div>
                <span class="card-tag">${c.tag}</span>
              </div>
              <h4 class="card-title">${c.title}</h4>
              <p class="card-prof">${icon('user', 13)} ${c.prof ? 'Prof. ' + c.prof : 'Enseignant UY1'}</p>
            </div>
            <div>
              <div class="card-bottom">
                <div class="card-status-row">${statusBadge}${revBadge}</div>
                <span class="card-btn-open">Ouvrir ${icon('chevron-right', 14)}</span>
              </div>
              ${progBar}
            </div>
          </div>
          `;
        }).join('');

        return `
          <div class="overview-bar">
            <div class="overview-title">
              <h2>${title}</h2>
              <p>${isL3 ? 'Filière ICT4D · Salle S107 · Université de Yaoundé I' : 'Notes et ressources conservées de votre deuxième année'}</p>
            </div>
            <div class="overview-stats">
              <div class="stat-pill"><strong>${filtered.length}</strong> matières</div>
              <div class="stat-pill"><strong>${totalNotes}</strong> fiches</div>
              ${totalRevised > 0 ? `<div class="stat-pill">${icon('check', 13)} <strong>${totalRevised}/${totalNotes}</strong> révisées</div>` : ''}
            </div>
          </div>

          ${todayHtml}
          ${this.renderPinnedBanner(courses)}

          <div class="section-header">
            <span class="section-title">${icon('book', 14)} Unités d'enseignement</span>
          </div>
          <div class="courses-grid">
            ${cards || '<p style="color:var(--text-muted); grid-column:1/-1;">Aucun cours trouvé pour cette recherche.</p>'}
          </div>
        `;
      }

      renderSlotChips(codes) {
        return codes.map(code => {
          const clean = code.trim();
          return `<span class="edt-chip" onclick="event.stopPropagation(); app.openWikilink('${clean}')">${clean}</span>`;
        }).join('');
      }

      setFavGroup(g) {
        this.favGroup = g;
        this.edtGroup = g;
        storageSet('ict_group', g);
        this.render();
      }

      getSlotStatus(timeStr) {
        const m = timeStr.match(/(\\d{1,2})h(\\d{2})\\s*[–-]\\s*(\\d{1,2})h(\\d{2})/);
        if (!m) return '';
        const now = new Date();
        const cur = now.getHours() * 60 + now.getMinutes();
        const start = parseInt(m[1], 10) * 60 + parseInt(m[2], 10);
        const end = parseInt(m[3], 10) * 60 + parseInt(m[4], 10);
        if (cur >= start && cur <= end) return 'live';
        if (cur < start && start - cur <= 180) return 'next';
        return '';
      }

      renderTodayBanner() {
        const days = ['Dimanche', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'];
        const today = days[new Date().getDay()];
        const todayList = (DATA.timetable || []).filter(s => s.day === today);

        const groupOpts = ['Tous', 'G1', 'G2', 'G3', 'G4'].map(g =>
          `<option value="${g}" ${this.favGroup === g ? 'selected' : ''}>${g === 'Tous' ? 'Tous groupes' : 'Mon groupe : ' + g}</option>`
        ).join('');

        const items = todayList.map(item => {
          const isMine = this.favGroup === 'Tous' || item.group === this.favGroup;
          const status = isMine ? this.getSlotStatus(item.time) : '';
          const badge = status === 'live'
            ? '<span class="live-badge">En cours</span>'
            : (status === 'next' ? '<span class="live-badge next">Prochain</span>' : '');
          const cls = `${status === 'live' ? 'is-live' : ''} ${!isMine ? 'is-dimmed' : ''}`;
          return `
          <div class="today-item ${cls}" onclick="app.openWikilink('${item.codes[0]}')">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:0.4rem;">
              <span class="today-time">${icon('clock', 13)} ${item.time}</span>
              ${badge}
            </div>
            <div class="edt-chips">${this.renderSlotChips(item.codes)}</div>
            <div class="today-footer">
              <span>Groupe <strong>${item.group}</strong></span>
              <span>${icon('map-pin', 12)} ${item.room}</span>
            </div>
          </div>
          `;
        }).join('');

        return `
          <div class="today-section">
            <div class="section-header">
              <span class="section-title">${icon('calendar', 14)} Planning du jour · ${today}</span>
              <div class="today-controls">
                <select class="group-select" aria-label="Mon groupe" onchange="app.setFavGroup(this.value)">${groupOpts}</select>
                <span class="room-tag">${icon('map-pin', 12)} S107</span>
              </div>
            </div>
            ${items ? `<div class="today-grid">${items}</div>` : '<div class="today-empty">Aucun cours prévu aujourd\\'hui. Bonnes révisions.</div>'}
          </div>
        `;
      }

      renderTimetableView() {
        const schedule = DATA.timetable || [];

        let filtered = schedule;
        if (this.edtDay !== 'Tous') filtered = filtered.filter(s => s.day === this.edtDay);
        if (this.edtGroup !== 'Tous') filtered = filtered.filter(s => s.group === this.edtGroup);

        const days = ['Tous', 'Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi'];
        const dayPills = days.map(d => `
          <button class="pill-btn ${this.edtDay === d ? 'active' : ''}" onclick="app.setEdtDay('${d}')">${d}</button>
        `).join('');

        const groups = ['Tous', 'G1', 'G2', 'G3', 'G4'];
        const groupPills = groups.map(g => `
          <button class="pill-btn ${this.edtGroup === g ? 'active' : ''}" onclick="app.setEdtGroup('${g}')">${g}</button>
        `).join('');

        const cards = filtered.map(item => `
          <div class="edt-card">
            <div class="edt-card-top">
              <span class="edt-day-badge">${item.day}</span>
              <span class="edt-time-badge">${item.time}</span>
            </div>
            <div class="edt-chips">${this.renderSlotChips(item.codes)}</div>
            <div class="edt-meta-line">
              <span>Groupe <strong>${item.group}</strong></span>
              <span>${icon('map-pin', 12)} ${item.room}</span>
            </div>
          </div>
        `).join('');

        return `
          <div class="overview-bar">
            <div class="overview-title">
              <h2>Emploi du temps · Semestre 1</h2>
              <p>Filière ICT4D-ICTL3 · Salle S107 · Année 2026-2027</p>
            </div>
            <div class="overview-stats">
              <button class="btn-outline" onclick="app.openEdtModal()">${icon('image', 15)} Grille officielle</button>
            </div>
          </div>

          <div class="timetable-wrap">
            <div class="filter-group-label">Jour</div>
            <div class="filter-pills-row">${dayPills}</div>

            <div class="filter-group-label">Groupe</div>
            <div class="filter-pills-row">${groupPills}</div>

            <div class="edt-cards-list">
              ${cards || '<p style="color:var(--text-muted); grid-column:1/-1;">Aucun cours correspondant à ce filtre.</p>'}
            </div>
          </div>
        `;
      }

      setEdtDay(day) { this.edtDay = day; this.render(); }
      setEdtGroup(g) { this.edtGroup = g; this.render(); }

      openCourse(code, level) {
        const pool = level === 'L3' ? DATA.l3 : DATA.l2;
        const c = pool.find(item => item.code === code);
        if (!c) return;
        this.activeCourse = c;
        this.activeNoteIdx = 0;
        this.showReader();
      }

      openWikilink(rawTarget) {
        let target = rawTarget.trim();
        let heading = '';
        if (target.includes('#')) {
          const parts = target.split('#');
          target = parts[0].trim();
          heading = parts[1].trim();
        }
        target = target.replace(/\\.md$/i, '');

        if (target === 'EDT-S1' || target.endsWith('/EDT-S1')) {
          this.setView('edt');
          return;
        }
        if (target === 'Cours/L2/' || target === 'Cours/L2') {
          this.setView('l2');
          return;
        }
        if (target.includes('/')) {
          target = target.split('/').filter(Boolean).pop();
        }

        let found = DATA.l3.find(c => c.code.toLowerCase() === target.toLowerCase());
        let lvl = 'L3';
        if (!found) {
          found = DATA.l2.find(c => c.code.toLowerCase() === target.toLowerCase());
          lvl = 'L2';
        }
        if (found) {
          this.openCourse(found.code, lvl);
          if (heading) {
            setTimeout(() => {
              const el = document.getElementById(slugifyHeading(heading));
              if (el) el.scrollIntoView({ behavior: 'smooth' });
            }, 60);
          }
          return;
        }

        // Prefer searching inside active course first if open
        const pools = this.activeCourse
          ? [this.activeCourse, ...DATA.l3, ...DATA.l2]
          : [...DATA.l3, ...DATA.l2];

        for (const c of pools) {
          const idx = c.notes.findIndex(n =>
            n.slug.toLowerCase() === target.toLowerCase() ||
            n.filename.toLowerCase() === (target + '.md').toLowerCase()
          );
          if (idx !== -1) {
            this.activeCourse = c;
            this.activeNoteIdx = idx;
            this.showReader();
            if (heading) {
              setTimeout(() => {
                const el = document.getElementById(slugifyHeading(heading));
                if (el) el.scrollIntoView({ behavior: 'smooth' });
              }, 60);
            }
            return;
          }
        }
      }

      toggleSidebar() {
        const sb = document.getElementById('readerSidebar');
        const bd = document.getElementById('drawerBackdrop');
        const isOpen = sb.classList.toggle('drawer-open');
        if (bd) bd.classList.toggle('open', isOpen);
      }

      closeDrawer() {
        document.getElementById('readerSidebar')?.classList.remove('drawer-open');
        document.getElementById('drawerBackdrop')?.classList.remove('open');
      }

      showReader(updateHash = true) {
        document.getElementById('viewContainer').style.display = 'none';
        const reader = document.getElementById('readerView');
        reader.style.display = 'block';

        const c = this.activeCourse;
        document.getElementById('sidebarToggleLabel').innerText = `${c.code} · ${c.notes.length} fiche(s)`;

        if (updateHash) {
          this.syncHash(`#course/${c.level}/${c.code}/${this.activeNoteIdx}`);
        }

        this.renderSidebar();
        this.renderDoc();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      renderBreadcrumb() {
        const c = this.activeCourse;
        const note = c.notes[this.activeNoteIdx];
        const mobileTitle = document.getElementById('mobileReaderTitle');
        if (mobileTitle) {
          mobileTitle.innerText = `${c.code} · ${note.slug}`;
        }
        const lvlLabel = c.level === 'L2' ? 'Archives L2' : 'Licence 3';
        const parts = [
          `<span class="crumb-link" onclick="app.setView('${c.level.toLowerCase()}')">${lvlLabel}</span>`,
          icon('chevron-right', 14),
          `<span class="crumb-link" onclick="app.selectNote(0)">${c.code} · ${c.title}</span>`
        ];
        if (note.folder) {
          parts.push(icon('chevron-right', 14), `<span>${note.folder}</span>`);
        }
        parts.push(icon('chevron-right', 14), `<span class="crumb-current">${note.slug}</span>`);
        document.getElementById('readerBreadcrumb').innerHTML = parts.join('');
      }

      renderSidebar() {
        const c = this.activeCourse;
        const list = document.getElementById('docList');
        let html = '';
        let lastFolder = null;

        c.notes.forEach((n, idx) => {
          const folder = n.folder || '';
          if (folder && folder !== lastFolder) {
            html += `<li class="chapter-group-label">${icon('folder', 13)} ${folder}</li>`;
            lastFolder = folder;
          }
          const rev = this.isRevised(c, n) ? `<span class="nav-rev-check" title="Révisé">${icon('check', 13)}</span>` : '';
          html += `
            <li class="doc-nav-item ${idx === this.activeNoteIdx ? 'active' : ''}" onclick="app.selectNote(${idx})">
              <span class="nav-label">${icon('file-text', 14)} ${n.slug}</span>
              ${rev}
            </li>
          `;
        });
        list.innerHTML = html;
      }

      selectNote(idx) {
        this.activeNoteIdx = idx;
        const c = this.activeCourse;
        this.syncHash(`#course/${c.level}/${c.code}/${idx}`);
        this.renderSidebar();
        this.closeDrawer();
        this.renderDoc();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      applyFontSize() {
        document.documentElement.style.setProperty('--prose-size', `${this.fontSize}px`);
      }

      changeFontSize(delta) {
        this.fontSize = Math.min(20, Math.max(13, this.fontSize + delta));
        storageSet('ict_fontsize', String(this.fontSize));
        this.applyFontSize();
      }

      toggleFlashcards() {
        this.flashcardsMode = !this.flashcardsMode;
        const container = document.getElementById('docMarkdown');
        if (container) {
          container.classList.toggle('fc-hidden', this.flashcardsMode);
        }
        this.renderDocMeta();
      }

      updateScrollProgress() {
        const bar = document.getElementById('readProgressBar');
        if (!bar) return;
        if (document.getElementById('readerView')?.style.display !== 'block') {
          bar.style.width = '0%';
          return;
        }
        const docEl = document.documentElement;
        const max = docEl.scrollHeight - docEl.clientHeight;
        const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
        bar.style.width = `${pct.toFixed(1)}%`;
      }

      setupFlashcards(container) {
        let count = 0;
        container.querySelectorAll('li').forEach(li => {
          const html = li.innerHTML;
          const idx = html.search(/<em>Réponse\\s*:<\\/em>|<strong>Réponse\\s*:<\\/strong>/i);
          if (idx !== -1) {
            count++;
            const before = html.slice(0, idx);
            const answer = html.slice(idx);
            li.classList.add('fc-item');
            li.innerHTML = `${before}<span class="fc-answer">${answer}</span><br><button class="fc-reveal-btn" onclick="this.closest('.fc-item').classList.add('revealed')">Révéler la réponse</button>`;
          }
        });
        this.hasFlashcards = count > 0;
        container.classList.toggle('fc-hidden', this.flashcardsMode && this.hasFlashcards);
      }

      renderDocMeta() {
        const c = this.activeCourse;
        const note = c.notes[this.activeNoteIdx];
        const isRev = this.isRevised(c, note);
        const isPin = this.isPinned(c, note);
        const bar = document.getElementById('docMetaBar');
        const fcBtn = this.hasFlashcards
          ? `<button class="btn-tool ${this.flashcardsMode ? 'active' : ''}" onclick="app.toggleFlashcards()">${icon('sparkles', 13)} Flashcards</button>`
          : '';
        bar.innerHTML = `
          <span class="doc-read-time">${icon('clock', 14)} ~${note.read_time || 1} min${c.prof ? ` · Prof. ${c.prof}` : ''}</span>
          <div class="doc-actions-group">
            ${fcBtn}
            <button class="btn-tool ${isPin ? 'active' : ''}" onclick="app.togglePin()" title="Épingler cette fiche">${icon('bookmark', 13)} ${isPin ? 'Épinglée' : 'Épingler'}</button>
            <button class="btn-tool" onclick="app.changeFontSize(-1)" title="Réduire le texte">A-</button>
            <button class="btn-tool" onclick="app.changeFontSize(1)" title="Agrandir le texte">A+</button>
            <button class="btn-tool" onclick="window.print()" title="Imprimer / PDF">PDF</button>
            <button class="btn-revise ${isRev ? 'revised' : ''}" onclick="app.toggleRevised()">
              ${icon('check', 13)} ${isRev ? 'Révisée' : 'À réviser'}
            </button>
          </div>
        `;
      }

      renderQuickNote() {
        const c = this.activeCourse;
        const note = c.notes[this.activeNoteIdx];
        const key = this.getNoteKey(c, note);
        const val = (this.notesMap[key] || '').replace(/</g, '&lt;').replace(/>/g, '&gt;');
        const hasNote = val.trim().length > 0;
        const box = document.getElementById('docQuickNote');
        if (!box) return;
        box.innerHTML = `
          <details class="local-note-box" ${hasNote ? 'open' : ''}>
            <summary>${icon('edit', 14)} Mes notes rapides (enregistrées sur cet appareil)${hasNote ? ' · 1 note' : ''}</summary>
            <textarea class="local-note-textarea" placeholder="Écris un mémo, un point à demander au prof ou un exercice à refaire..." oninput="app.saveQuickNote(this.value)">${val}</textarea>
          </details>
        `;
      }

      saveQuickNote(val) {
        if (!this.activeCourse) return;
        const note = this.activeCourse.notes[this.activeNoteIdx];
        const key = this.getNoteKey(this.activeCourse, note);
        if (val.trim()) {
          this.notesMap[key] = val;
        } else {
          delete this.notesMap[key];
        }
        storageSet('ict_mynotes', JSON.stringify(this.notesMap));
      }

      renderDoc() {
        const c = this.activeCourse;
        const note = c.notes[this.activeNoteIdx];
        this.renderBreadcrumb();

        const toc = [];
        const container = document.getElementById('docMarkdown');
        container.innerHTML = renderMarkdown(note.content, toc);
        this.setupFlashcards(container);
        this.applyFontSize();
        this.renderDocMeta();
        this.renderQuickNote();
        this.updateScrollProgress();

        const tocEl = document.getElementById('docToc');
        if (toc.length >= 2) {
          const items = toc.map(t => `<li class="toc-h${t.level}"><a onclick="document.getElementById('${t.id}')?.scrollIntoView({behavior:'smooth'})">${t.text}</a></li>`).join('');
          tocEl.innerHTML = `<details class="doc-toc"><summary>${icon('list', 14)} Sommaire de la fiche (${toc.length})</summary><ul class="doc-toc-list">${items}</ul></details>`;
        } else {
          tocEl.innerHTML = '';
        }

        const prev = this.activeNoteIdx > 0 ? c.notes[this.activeNoteIdx - 1] : null;
        const next = this.activeNoteIdx < c.notes.length - 1 ? c.notes[this.activeNoteIdx + 1] : null;
        const pager = document.getElementById('docPager');
        if (prev || next) {
          pager.style.display = 'grid';
          pager.innerHTML = `
            ${prev ? `<button class="pager-btn prev" onclick="app.selectNote(${this.activeNoteIdx - 1})"><div class="pager-dir">Précédent</div><div class="pager-title">${prev.slug}</div></button>` : '<div></div>'}
            ${next ? `<button class="pager-btn next" onclick="app.selectNote(${this.activeNoteIdx + 1})"><div class="pager-dir">Suivant</div><div class="pager-title">${next.slug}</div></button>` : '<div></div>'}
          `;
        } else {
          pager.style.display = 'none';
          pager.innerHTML = '';
        }

        this.renderMathAndDiagrams(container);
      }

      renderMathAndDiagrams(container) {
        // Render KaTeX math
        if (window.katex) {
          container.querySelectorAll('.math-block, .math-inline').forEach(el => {
            const tex = el.dataset.tex;
            if (!tex) return;
            try {
              window.katex.render(tex, el, {
                displayMode: el.classList.contains('math-block'),
                throwOnError: false
              });
            } catch (e) {}
          });
        }

        // Render Mermaid diagrams
        if (window.mermaid) {
          const isLight = document.documentElement.classList.contains('light');
          window.mermaid.initialize({
            startOnLoad: false,
            theme: isLight ? 'default' : 'dark',
            securityLevel: 'loose',
            fontFamily: 'Plus Jakarta Sans, sans-serif'
          });
          const nodes = container.querySelectorAll('.mermaid');
          nodes.forEach((node, idx) => {
            if (!node.dataset.mermaidSrc) {
              node.dataset.mermaidSrc = node.textContent.trim();
            } else {
              node.removeAttribute('data-processed');
              node.textContent = node.dataset.mermaidSrc;
            }
          });
          if (nodes.length > 0) {
            window.mermaid.run({ nodes: Array.from(nodes) }).catch(() => {});
          }
        }
      }

      closeReader(updateHash = true) {
        document.getElementById('readerView').style.display = 'none';
        document.getElementById('viewContainer').style.display = 'block';
        if (updateHash) {
          this.syncHash('#' + this.currentView);
        }
        this.render();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      buildSearchResultsHtml(query) {
        const q = query.toLowerCase();
        const results = [];
        const allCourses = [...DATA.l3, ...DATA.l2];

        for (const c of allCourses) {
          for (let i = 0; i < c.notes.length; i++) {
            const n = c.notes[i];
            const inTitle = n.slug.toLowerCase().includes(q) || c.code.toLowerCase().includes(q) || c.title.toLowerCase().includes(q);
            const idx = n.content.toLowerCase().indexOf(q);
            if (inTitle || idx !== -1) {
              let snippet = '';
              if (idx !== -1) {
                const start = Math.max(0, idx - 45);
                const end = Math.min(n.content.length, idx + q.length + 75);
                snippet = (start > 0 ? '...' : '') + n.content.slice(start, end).replace(/[#*`>$]/g, ' ').replace(/\\s+/g, ' ').trim() + (end < n.content.length ? '...' : '');
              } else {
                snippet = `${c.title} · ${n.read_time || 1} min de lecture`;
              }
              results.push({ course: c, noteIdx: i, note: n, snippet, score: inTitle ? 2 : 1 });
            }
          }
        }

        results.sort((a, b) => b.score - a.score);
        const top = results.slice(0, 14);

        const escReg = q.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&');
        const hi = (str) => str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(new RegExp(`(${escReg})`, 'gi'), '<mark>$1</mark>');

        if (top.length) {
          return top.map(r => `
            <div class="search-result-item" onclick="app.openSearchResult('${r.course.level}', '${r.course.code}', ${r.noteIdx})">
              <div class="search-res-top">
                <span class="search-res-code">${r.course.code} · ${r.course.level}</span>
                <span class="search-res-title">${hi(r.note.slug)}</span>
              </div>
              <div class="search-res-snippet">${hi(r.snippet)}</div>
            </div>
          `).join('');
        }
        return `<div class="search-result-item"><div class="search-res-snippet">Aucun résultat pour « ${query.replace(/</g, '&lt;')} »</div></div>`;
      }

      search(val) {
        this.searchQuery = val.trim();
        const dropdown = document.getElementById('searchResults');
        if (!this.searchQuery || this.searchQuery.length < 2) {
          dropdown.classList.remove('open');
          dropdown.innerHTML = '';
          if (document.getElementById('readerView').style.display !== 'block') {
            this.render();
          }
          return;
        }
        dropdown.innerHTML = this.buildSearchResultsHtml(this.searchQuery);
        dropdown.classList.add('open');
        if (document.getElementById('readerView').style.display !== 'block' && this.currentView !== 'edt') {
          this.render();
        }
      }

      searchMobile(val) {
        const q = val.trim();
        const container = document.getElementById('mobileSearchResults');
        if (!q || q.length < 2) {
          container.innerHTML = '<div class="search-result-item"><div class="search-res-snippet">Tape au moins 2 caractères pour rechercher dans tous tes cours L3 et L2.</div></div>';
          return;
        }
        container.innerHTML = this.buildSearchResultsHtml(q);
      }

      openSearchResult(level, code, noteIdx) {
        document.getElementById('searchResults')?.classList.remove('open');
        this.closeSearchModal();
        const pool = level === 'L2' ? DATA.l2 : DATA.l3;
        const c = pool.find(item => item.code === code);
        if (!c) return;
        this.currentView = level === 'L2' ? 'l2' : 'l3';
        this.activeCourse = c;
        this.activeNoteIdx = noteIdx;
        this.showReader();
      }

      copyCode(btn) {
        const pre = btn.closest('.code-box').querySelector('code');
        if (pre) {
          navigator.clipboard.writeText(pre.innerText).then(() => {
            btn.innerText = 'Copié !';
            setTimeout(() => btn.innerText = 'Copier', 2000);
          });
        }
      }
    }

    const app = new App();

    // Close search dropdown on outside click
    document.addEventListener('click', (e) => {
      const wrap = document.querySelector('.search-wrapper');
      const dropdown = document.getElementById('searchResults');
      if (wrap && dropdown && !wrap.contains(e.target)) {
        dropdown.classList.remove('open');
      }
    });

    // Global keyboard shortcuts (/ or Ctrl+K to search, Escape to close modals/dropdown)
    document.addEventListener('keydown', (e) => {
      const tag = (e.target.tagName || '').toLowerCase();
      if ((e.key === '/' && tag !== 'input' && tag !== 'textarea') || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')) {
        e.preventDefault();
        app.focusSearch();
      } else if (e.key === 'Escape') {
        document.getElementById('searchResults')?.classList.remove('open');
        app.closeSearchModal();
        app.closeEdtModal();
      }
    });

    window.addEventListener('load', () => {
      if (document.getElementById('readerView')?.style.display === 'block') {
        app.renderMathAndDiagrams(document.getElementById('docMarkdown'));
      }
      if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('sw.js').catch(() => {});
      }
    });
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
