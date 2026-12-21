#!/usr/bin/env python3
"""Build the standalone HTML lab manual and lecturer guide from Markdown.

Usage:
    python docs/build_docs.py

Requires: pip install markdown
"""

from __future__ import annotations

import html
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
PROJECT = ROOT.parent

CSS = r"""
:root {
  --ink: #0f172a;
  --muted: #5b6b85;
  --line: #dbe3ef;
  --bg: #f6f8fc;
  --card: #ffffff;
  --brand: #0b5fff;
  --brand-dark: #073fb0;
  --teal: #0f766e;
  --amber: #b45309;
  --red: #b91c1c;
  --green: #15803d;
  --code-bg: #0e1726;
  --code-ink: #dbeafe;
  --radius: 14px;
  --sidebar: 300px;
}

* { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: "Segoe UI", system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif;
  font-size: 16px;
  line-height: 1.65;
}

a { color: var(--brand-dark); }
a:hover { text-decoration: none; }

.layout { display: flex; min-height: 100vh; }

/* ---------- Sidebar ---------- */
.sidebar {
  width: var(--sidebar);
  flex: 0 0 var(--sidebar);
  background: #0b1220;
  color: #cbd5e1;
  padding: 24px 20px 40px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}

.brand { display: flex; gap: 10px; align-items: center; margin-bottom: 4px; }
.brand-mark {
  width: 36px; height: 36px; border-radius: 10px;
  background: linear-gradient(135deg, #38bdf8, #0b5fff);
  display: grid; place-items: center; color: #fff; font-weight: 800;
}
.brand-title { color: #f8fafc; font-weight: 700; line-height: 1.2; }
.brand-sub { color: #7f8ea8; font-size: .76rem; }

.side-search {
  width: 100%; margin: 18px 0 10px; padding: 9px 12px;
  border-radius: 9px; border: 1px solid #24314a; background: #0f1a2e;
  color: #e2e8f0; font-size: .86rem; outline: none;
}
.side-search:focus { border-color: #38bdf8; }

.sidebar nav { font-size: .875rem; }
.sidebar nav ul { list-style: none; padding-left: 0; margin: 0; }
.sidebar nav ul ul { padding-left: 14px; border-left: 1px solid #1e2b42; margin: 2px 0 8px; }
.sidebar nav li { margin: 2px 0; }
.sidebar nav a {
  display: block; color: #aebdd4; text-decoration: none;
  padding: 5px 8px; border-radius: 6px; line-height: 1.35;
}
.sidebar nav a:hover { background: #15223a; color: #fff; }
.sidebar nav a.active { background: #12305c; color: #fff; }

.sidebar .side-links { margin-top: 20px; padding-top: 16px; border-top: 1px solid #1e2b42; }
.sidebar .side-links a { color: #7dd3fc; font-size: .84rem; display: block; padding: 4px 0; }

/* ---------- Main ---------- */
.main { flex: 1; min-width: 0; }
.topbar {
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  padding: 12px 32px; background: rgba(255,255,255,.92);
  border-bottom: 1px solid var(--line); position: sticky; top: 0; z-index: 5;
  backdrop-filter: blur(8px);
}
.topbar .crumb { color: var(--muted); font-size: .82rem; }
.topbar .actions { display: flex; gap: 8px; }
.btn {
  border: 1px solid var(--line); background: #fff; color: var(--ink);
  padding: 7px 12px; border-radius: 8px; font-size: .82rem; cursor: pointer;
  text-decoration: none; display: inline-flex; gap: 6px; align-items: center;
}
.btn:hover { border-color: #a9b9d0; }
.btn.primary { background: var(--brand); border-color: var(--brand); color: #fff; }

.content { max-width: 1040px; margin: 0 auto; padding: 32px 36px 90px; }

/* ---------- Hero ---------- */
.hero {
  background: radial-gradient(1100px 380px at 15% -20%, #1d4ed8 0%, #0b1220 55%, #07101f 100%);
  color: #e2e8f0; border-radius: 20px; padding: 38px 40px; margin-bottom: 34px;
  box-shadow: 0 20px 50px rgba(15, 23, 42, .18);
}
.hero .kicker { color: #7dd3fc; font-size: .8rem; letter-spacing: .12em; text-transform: uppercase; font-weight: 700; }
.hero h1 { color: #fff; font-size: 2.15rem; line-height: 1.15; margin: 10px 0 12px; letter-spacing: -.02em; }
.hero p { color: #b9c7dc; max-width: 760px; margin: 0 0 18px; }
.hero .badges { display: flex; flex-wrap: wrap; gap: 8px; }
.hero .badge {
  background: rgba(125, 211, 252, .1); border: 1px solid rgba(125, 211, 252, .28);
  color: #bae6fd; padding: 5px 10px; border-radius: 999px; font-size: .78rem;
}

/* ---------- Headings ---------- */
h1, h2, h3, h4 { line-height: 1.25; color: #0b1220; }
h2 {
  font-size: 1.65rem; margin: 54px 0 16px; padding-top: 10px;
  border-top: 2px solid var(--line); letter-spacing: -.015em;
}
h2:first-of-type { border-top: 0; margin-top: 10px; }
h3 { font-size: 1.2rem; margin: 32px 0 10px; color: #12305c; }
h4 { font-size: 1rem; margin: 22px 0 8px; color: #334155; }
h2 .num, h3 .num {
  display: inline-grid; place-items: center; min-width: 30px; height: 30px;
  padding: 0 8px; margin-right: 8px; border-radius: 9px;
  background: #e8efff; color: var(--brand-dark); font-size: .9rem; font-weight: 800;
}

/* ---------- Text + tables ---------- */
p { margin: 10px 0; }
ul, ol { padding-left: 24px; }
li { margin: 5px 0; }
strong { color: #0b1220; }
hr { border: 0; border-top: 1px solid var(--line); margin: 34px 0; }

/* A wide table scrolls sideways inside its own box; the shadows at the edges
   tell the reader there is another column, and disappear at the ends. */
.table-wrap {
  max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; margin: 16px 0;
  background:
    linear-gradient(to right, #fff 30%, rgba(255, 255, 255, 0)) left center,
    linear-gradient(to left, #fff 30%, rgba(255, 255, 255, 0)) right center,
    radial-gradient(farthest-side at 0 50%, rgba(15, 23, 42, .16), transparent) left center,
    radial-gradient(farthest-side at 100% 50%, rgba(15, 23, 42, .16), transparent) right center;
  background-repeat: no-repeat;
  background-size: 34px 100%, 34px 100%, 12px 100%, 12px 100%;
  background-attachment: local, local, scroll, scroll;
}
.table-wrap table { margin: 0; min-width: 420px; }
table { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: .9rem; background: #fff; border-radius: 10px; overflow: hidden; }
th, td { padding: 9px 12px; border: 1px solid var(--line); vertical-align: top; text-align: left; }
th { background: #eef3fb; color: #1e3a5f; font-weight: 700; }
tr:nth-child(even) td { background: #fafcff; }

/* ---------- Code ---------- */
pre {
  position: relative; background: var(--code-bg); color: var(--code-ink);
  padding: 16px 18px; border-radius: 12px; overflow-x: auto;
  font-size: .855rem; line-height: 1.55; margin: 14px 0;
  border: 1px solid #1e2b42;
}
pre code { font-family: "Cascadia Code", "Fira Code", Consolas, monospace; background: none; padding: 0; color: inherit; }
code {
  font-family: "Cascadia Code", "Fira Code", Consolas, monospace;
  background: #e8eef8; color: #0f3b7a; padding: 2px 5px; border-radius: 4px; font-size: .88em;
}
.copy {
  position: absolute; top: 8px; right: 8px; border: 1px solid #334155;
  background: #152238; color: #cbd5e1; border-radius: 6px; padding: 3px 8px;
  font-size: .72rem; cursor: pointer; opacity: .75;
}
.copy:hover { opacity: 1; background: #1e2f4a; }

/* ---------- Callouts ---------- */
.callout {
  border-left: 4px solid var(--brand); background: #eef4ff;
  padding: 12px 16px; border-radius: 0 10px 10px 0; margin: 16px 0;
}
.callout p:first-child { margin-top: 0; }
.callout p:last-child { margin-bottom: 0; }
.callout .label { font-weight: 800; font-size: .78rem; letter-spacing: .08em; text-transform: uppercase; display: block; margin-bottom: 4px; }
.callout.tip { border-color: var(--green); background: #ecfdf3; }
.callout.tip .label { color: var(--green); }
.callout.warn { border-color: var(--amber); background: #fff8e6; }
.callout.warn .label { color: var(--amber); }
.callout.danger { border-color: var(--red); background: #fef2f2; }
.callout.danger .label { color: var(--red); }
.callout.note { border-color: #64748b; background: #f1f5f9; }
.callout.note .label { color: #475569; }

/* ---------- Practical cards ---------- */
.meta {
  display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 14px;
}
.meta span {
  background: #eef3fb; border: 1px solid #d6e1f2; color: #334155;
  border-radius: 999px; padding: 3px 9px; font-size: .78rem;
}
.checkpoint {
  background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 12px;
  padding: 14px 18px; margin: 18px 0;
}
.checkpoint h4 { margin: 0 0 6px; color: #166534; }
.checkpoint ul { margin: 0; }

/* Tap-to-tick checkpoint items (the Markdown "- [ ]" lines) */
.content li.tick {
  position: relative; list-style: none; cursor: pointer;
  padding: 3px 0 3px 30px; -webkit-user-select: none; user-select: none;
}
.content li.tick::before {
  content: ""; position: absolute; left: 2px; top: .42em; width: 15px; height: 15px;
  border: 2px solid #a89f8d; border-radius: 3px; background: #fffdf8;
}
.content li.tick:hover::before { border-color: var(--brand); }
.content li.tick:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; border-radius: 4px; }
.content li.tick.ticked::before { border-color: #166534; background: #166534; }
.content li.tick.ticked::after {
  content: ""; position: absolute; left: 7px; top: calc(.42em + 3px); width: 4px; height: 8px;
  border: solid #fff; border-width: 0 2px 2px 0; transform: rotate(45deg);
}
.filetree {
  background: #0b1220; color: #cbd5e1; border-radius: 12px;
  padding: 18px 20px; font-family: "Cascadia Code", Consolas, monospace;
  font-size: .82rem; line-height: 1.55; overflow-x: auto; white-space: pre;
}

/* ---------- Misc ---------- */
.pill { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: .75rem; font-weight: 700; }
.pill.green { background: #dcfce7; color: #166534; }
.pill.amber { background: #fef3c7; color: #92400e; }
.pill.red { background: #fee2e2; color: #991b1b; }
.pill.blue { background: #dbeafe; color: #1e40af; }

.lead { font-size: 1.06rem; color: #334155; }
.small { font-size: .86rem; color: var(--muted); }
.center { text-align: center; }

.steps > li { margin: 9px 0; }
.steps > li::marker { font-weight: 800; color: var(--brand); }

.kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 18px 0; }
.kpi { background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px; }
.kpi b { display: block; font-size: 1.35rem; color: var(--brand-dark); }
.kpi span { color: var(--muted); font-size: .84rem; }

/* ---------- Responsive ---------- */
@media (max-width: 980px) {
  .layout { display: block; }
  .sidebar { position: static; width: auto; height: auto; padding: 18px; }
  .sidebar nav { display: none; }
  .content { padding: 24px 18px 70px; }
  .topbar { padding: 10px 18px; }
  .hero { padding: 26px 22px; }
  .hero h1 { font-size: 1.65rem; }
}

@media (max-width: 700px) {
  body { font-size: 15.5px; }
  .content { padding: 16px 13px 60px; }
  .topbar { padding: 9px 12px; gap: 8px; }
  .topbar .crumb { display: none; }
  .hero { margin: 0 -13px 18px; padding: 20px 15px; border-radius: 0 0 14px 14px; }
  .hero h1 { font-size: 1.34rem; }
  .hero .lede { font-size: .95rem; }
  h2 { font-size: 1.28rem; margin: 36px 0 12px; }
  h3 { font-size: 1.06rem; margin: 26px 0 8px; }
  h4 { font-size: .98rem; }
  table { font-size: .82rem; }
  th, td { padding: 7px 8px; }
  pre { font-size: .76rem; padding: 12px; border-radius: 9px; }
  .callout, .checkpoint { padding: 12px 12px; }
  .filetree { font-size: .72rem; padding: 12px; }
  p, li, td, th { overflow-wrap: break-word; }
  code { overflow-wrap: anywhere; }
  .meta span { font-size: .72rem; }
  .sidebar { padding: 11px 13px 12px; display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px; }
  .sidebar .brand { margin-bottom: 0; }
  .sidebar .brand-mark { width: 30px; height: 30px; border-radius: 8px; }
  .sidebar .brand-title { font-size: .92rem; }
  .sidebar .brand-sub { font-size: .7rem; }
  .side-search { display: none; }
  .sidebar .side-links {
    margin: 0; padding: 0; border-top: 0; width: 100%;
    display: flex; flex-wrap: wrap; gap: 2px 16px;
  }
  .sidebar .side-links a { display: inline-block; font-size: .8rem; padding: 2px 0; }
  .hero .badge { font-size: .72rem; }
}

/* ---------- Print ---------- */
@media print {
  body { background: #fff; font-size: 11pt; }
  .sidebar, .topbar, .copy { display: none !important; }
  .content { max-width: none; padding: 0; }
  .hero { background: #0b1220 !important; color: #fff; box-shadow: none; border-radius: 0; }
  h2 { page-break-after: avoid; border-top-color: #999; }
  h3 { page-break-after: avoid; }
  pre { background: #f3f4f6 !important; color: #111 !important; border: 1px solid #ccc; page-break-inside: avoid; }
  pre code { color: #111 !important; }
  table, .callout, .checkpoint { page-break-inside: avoid; }
  a { color: #111; text-decoration: none; }
  .main { display: block; }
}
"""

JS = r"""
// Copy buttons
document.querySelectorAll('pre').forEach((pre) => {
  const button = document.createElement('button');
  button.className = 'copy';
  button.type = 'button';
  button.textContent = 'Copy';
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(pre.innerText.replace(/^Copy\s*/, ''));
      button.textContent = 'Copied';
      setTimeout(() => { button.textContent = 'Copy'; }, 1400);
    } catch {
      button.textContent = 'Select';
    }
  });
  pre.appendChild(button);
});

// Tap-to-tick checkpoint items
const tickKey = 'taskflow-manual-ticks-v1';
let tickState = {};
try { tickState = JSON.parse(localStorage.getItem(tickKey) || '{}') || {}; } catch { tickState = {}; }
document.querySelectorAll('li.tick').forEach((li) => {
  const id = li.dataset.tick;
  const setTick = (on) => {
    li.classList.toggle('ticked', on);
    li.setAttribute('aria-checked', on ? 'true' : 'false');
    if (on) tickState[id] = 1; else delete tickState[id];
    try { localStorage.setItem(tickKey, JSON.stringify(tickState)); } catch {}
  };
  li.setAttribute('role', 'checkbox');
  li.setAttribute('tabindex', '0');
  li.setAttribute('aria-checked', 'false');
  if (tickState[id]) setTick(true);
  li.addEventListener('click', () => setTick(!li.classList.contains('ticked')));
  li.addEventListener('keydown', (e) => {
    if (e.key === ' ' || e.key === 'Enter') {
      e.preventDefault();
      e.stopPropagation();
      setTick(!li.classList.contains('ticked'));
    }
  });
});

// Highlight the current section in the sidebar
const links = [...document.querySelectorAll('.sidebar nav a[href^="#"]')];
const targets = links
  .map((link) => document.getElementById(decodeURIComponent(link.hash.slice(1))))
  .filter(Boolean);

if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      links.forEach((link) => link.classList.remove('active'));
      const link = links.find((l) => decodeURIComponent(l.hash.slice(1)) === entry.target.id);
      if (link) link.classList.add('active');
    });
  }, { rootMargin: '-20% 0px -70% 0px' });
  targets.forEach((target) => observer.observe(target));
}

// Sidebar filter
const search = document.querySelector('.side-search');
if (search) {
  search.addEventListener('input', () => {
    const query = search.value.toLowerCase();
    document.querySelectorAll('.sidebar nav li').forEach((item) => {
      item.style.display = item.textContent.toLowerCase().includes(query) ? '' : 'none';
    });
  });
}

// Print
document.querySelectorAll('[data-print]').forEach((button) => {
  button.addEventListener('click', () => window.print());
});
"""

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<style>{css}</style>
</head>
<body>
<div class="layout">
  <aside class="sidebar">
    <div class="brand">
      <div class="brand-mark">TF</div>
      <div>
        <div class="brand-title">TaskFlow</div>
        <div class="brand-sub">DevOps with Cloud Technologies</div>
      </div>
    </div>
    <input class="side-search" type="search" placeholder="Filter sections..." aria-label="Filter sections">
    <nav aria-label="Table of contents">
      {toc}
    </nav>
    <div class="side-links">
      {side_links}
    </div>
  </aside>

  <div class="main">
    <div class="topbar">
      <div class="crumb">{crumb}</div>
      <div class="actions">
        <button class="btn" type="button" data-print>Print / PDF</button>
        {top_links}
      </div>
    </div>
    <main class="content">
      {body}
    </main>
  </div>
</div>
<script>{js}</script>
</body>
</html>
"""


def build(md_name: str, html_name: str, title: str, description: str, crumb: str,
          side_links: str, top_links: str, toc_depth: str = "2-3") -> None:
    source = (ROOT / md_name).read_text(encoding="utf-8")
    md = markdown.Markdown(
        extensions=["extra", "toc", "sane_lists"],
        extension_configs={"toc": {"toc_depth": toc_depth, "permalink": False}},
    )
    body = md.convert(source)
    body = re.sub(r"<table>(.*?)</table>", r'<div class="table-wrap"><table>\1</table></div>', body, flags=re.S)
    tick_ids = iter(range(1, 100000))
    body = re.sub(r"<li>\[ \] ", lambda m: f'<li class="tick" data-tick="{next(tick_ids)}">', body)
    toc = md.toc

    html_out = TEMPLATE.format(
        title=html.escape(title),
        description=html.escape(description),
        css=CSS,
        toc=toc,
        side_links=side_links,
        top_links=top_links,
        crumb=crumb,
        body=body,
        js=JS,
    )
    out = ROOT / html_name
    out.write_text(html_out, encoding="utf-8")
    size = out.stat().st_size / 1024
    print(f"built {out.name:28} {size:7.1f} KB")


def main() -> None:
    student_links = (
        '<a href="index.html">Start here</a>'
        '<a href="student-step-by-step.html">Step-by-step guide</a>'
        '<a href="student-lab-manual.html">Student lab manual</a>'
        '<a href="workshop-student-guide.html">Workshop practicals</a>'
        '<a href="../README.md">Project README</a>'
    )
    lecturer_links = (
        '<a href="index.html">Start here</a>'
        '<a href="student-step-by-step.html">Step-by-step guide</a>'
        '<a href="student-lab-manual.html">Student lab manual</a>'
        '<a href="lecturer-guide.html">Lecturer guide</a>'
        '<a href="../README.md">Project README</a>'
    )
    build(
        "index.md",
        "index.html",
        "TaskFlow · Start here",
        "Choose the TaskFlow DevOps capstone guides (Practicals 12–21) or the AWS workshop student guide (Practical 01–10: VPC, EC2, S3, Ansible, Docker, Compose).",
        "TaskFlow · Practicals 12–21 + AWS Workshop Practicals 01–10",
        student_links,
        '<a class="btn primary" href="student-step-by-step.html">Start step-by-step</a> '
        '<a class="btn" href="student-lab-manual.html">Open the manual</a>',
        toc_depth="1-2",
    )
    build(
        "student-lab-manual.md",
        "student-lab-manual.html",
        "TaskFlow · Student Lab Manual (Practicals 12–21)",
        "A beginner-friendly, 8-hour DevOps capstone: Terraform, Ansible, Docker, Compose, GitHub Actions, DevSecOps, Kubernetes and AWS EC2.",
        "Student lab manual · Practicals 12–21",
        student_links,
        '<a class="btn primary" href="student-step-by-step.html">Step-by-step guide</a>',
        toc_depth="2",
    )
    # The lecturer guide is teaching material and is not part of the public
    # repository. Build it when its source is present, skip it otherwise.
    if (ROOT / "lecturer-guide.md").exists():
        build(
            "lecturer-guide.md",
            "lecturer-guide.html",
            "TaskFlow · Lecturer Guide (Tested Solutions & Run Sheet)",
            "Run sheet, tested practice-task solutions, marking rubric, viva answers and troubleshooting for the TaskFlow DevOps capstone.",
            "Lecturer guide · 8-hour delivery pack",
            lecturer_links,
            '<a class="btn primary" href="student-lab-manual.html">Student manual</a>',
        )


if __name__ == "__main__":
    main()
