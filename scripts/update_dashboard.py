"""
Auto-update Blind 75 dashboard SVG, problem pill SVGs, and README.md
from solved Python files under topic folders.
"""

from __future__ import annotations

import math
import os
import re
from xml.sax.saxutils import escape

TOTAL_BLIND_75 = 75
EASY_TOTAL = 19
MEDIUM_TOTAL = 49
HARD_TOTAL = 7

TOPIC_TOTALS: dict[str, int] = {
    "Arrays": 8,
    "Two-Pointers": 3,
    "Sliding-Window": 4,
    "Stack": 1,
    "Binary-Search": 2,
    "Linked-List": 6,
    "Trees": 14,
    "Graphs": 7,
    "Dynamic-Programming": 12,
    "Heap": 1,
    "Backtracking": 2,
    "Greedy": 2,
    "Intervals": 5,
    "Math": 2,
    "Bit-Manipulation": 6,
}

TOPIC_DISPLAY: dict[str, str] = {
    "Arrays": "Arrays & Hashing",
    "Two-Pointers": "Two Pointers",
    "Sliding-Window": "Sliding Window",
    "Stack": "Stack",
    "Binary-Search": "Binary Search",
    "Linked-List": "Linked List",
    "Trees": "Trees & Tries",
    "Graphs": "Graphs",
    "Dynamic-Programming": "Dynamic Programming",
    "Heap": "Heap",
    "Backtracking": "Backtracking",
    "Greedy": "Greedy",
    "Intervals": "Intervals",
    "Math": "Math & Geometry",
    "Bit-Manipulation": "Bit Manipulation",
}

SKIP_DIRS = {"assets", "scripts", ".github", ".git", "__pycache__"}


def estimate_text_width(text: str) -> float:
    wide = set("MWmw@#%&")
    upper = set("ABCDEFGHIJKLNOPQRSTUVXYZ")
    narrow = set("ijlftI1!|.,:;'` ")
    total = 0.0
    for ch in text:
        if ch in wide:
            total += 11.2
        elif ch in upper:
            total += 8.6
        elif ch in narrow:
            total += 4.4
        else:
            total += 7.3
    return total


def make_problem_pill_svg(title: str, delay_s: float = 0.0) -> str:
    width = max(int(round(28 + estimate_text_width(title) + 38)), 114)
    arrow_x = width - 16
    safe_title = escape(title)
    return f"""<svg width="{width}" height="28" viewBox="0 0 {width} 28" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="prClip"><rect width="{width}" height="28" rx="14" /></clipPath>
    <linearGradient id="prBg" x1="0" y1="0" x2="{width}" y2="28" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E1C34" /><stop offset="100%" stop-color="#13192B" />
    </linearGradient>
    <linearGradient id="prSheen" x1="0" y1="0" x2="0" y2="14" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.11" /><stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="prBrd" x1="0" y1="0" x2="{width}" y2="28" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FBBF24" stop-opacity="0.52" /><stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28" />
    </linearGradient>
    <style>
      .prDot {{
        animation: prPulse 2.4s ease-out infinite;
        animation-delay: {delay_s:.2f}s;
        transform-origin: 15.5px 14px;
      }}
      @keyframes prPulse {{
        0% {{ transform: scale(1); opacity: 0.9; }}
        100% {{ transform: scale(2.8); opacity: 0; }}
      }}
    </style>
  </defs>
  <g clip-path="url(#prClip)">
    <rect width="{width}" height="28" fill="url(#prBg)" />
    <rect width="{width}" height="14" fill="url(#prSheen)" />
    <circle class="prDot" cx="15.5" cy="14" r="2.9" fill="#FBBF24" />
    <circle cx="15.5" cy="14" r="2.9" fill="#FBBF24" />
    <text x="27" y="18" fill="#F8FAFC" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="12.5" font-weight="600">{safe_title}</text>
    <text x="{arrow_x}" y="17.8" text-anchor="middle" fill="#94A3B8" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="11.5" font-weight="600">↗</text>
  </g>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="26.5" rx="13.25" stroke="url(#prBrd)" stroke-width="1.2" />
</svg>
"""


def parse_solutions() -> list[dict[str, str]]:
    solutions: list[dict[str, str]] = []
    file_pattern = re.compile(r"^(\d{4})-([a-z0-9-]+)\.py$")

    for entry in sorted(os.listdir(".")):
        if entry in SKIP_DIRS or not os.path.isdir(entry):
            continue
        topic_dir = entry
        for fname in sorted(os.listdir(topic_dir)):
            m = file_pattern.match(fname)
            if not m:
                continue
            num_str, slug = m.groups()
            path = os.path.join(topic_dir, fname)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()

            diff = "Easy"
            m_diff = re.search(r"Difficulty:\s*(Easy|Medium|Hard)", content, re.IGNORECASE)
            if m_diff:
                diff = m_diff.group(1).capitalize()
            else:
                m_prob = re.search(r"Problem:\s*\d+\.\s*.+?\((Easy|Medium|Hard)\)", content, re.IGNORECASE)
                if m_prob:
                    diff = m_prob.group(1).capitalize()

            title = slug.replace("-", " ").title()
            m_title = re.search(r"Problem:\s*\d+\.\s*([^(]+?)(?:\s*\(|$)", content, re.MULTILINE)
            if m_title:
                title = m_title.group(1).strip()

            time_c, space_c = "O(n)", "O(n)"
            m_comp = re.search(r"Time Complexity:\s*([^|\n]+?)\s*\|\s*Space Complexity:\s*([^\n]+)", content)
            if m_comp:
                time_c = m_comp.group(1).strip()
                space_c = m_comp.group(2).strip()

            solutions.append(
                {
                    "num": num_str,
                    "slug": slug,
                    "title": title,
                    "topic_dir": topic_dir,
                    "topic_label": TOPIC_DISPLAY.get(topic_dir, topic_dir.replace("-", " ")),
                    "difficulty": diff,
                    "time": time_c,
                    "space": space_c,
                    "path": f"{topic_dir}/{fname}",
                }
            )

    solutions.sort(key=lambda x: int(x["num"]))
    return solutions


def update_dashboard_svg(solutions: list[dict[str, str]]) -> None:
    solved = len(solutions)
    left = max(TOTAL_BLIND_75 - solved, 0)
    pct = (solved / TOTAL_BLIND_75) * 100.0
    pct_str = f"{pct:.1f}%"
    solved_pad = f"{solved:02d}"

    easy_cnt = sum(1 for s in solutions if s["difficulty"] == "Easy")
    med_cnt = sum(1 for s in solutions if s["difficulty"] == "Medium")
    hard_cnt = sum(1 for s in solutions if s["difficulty"] == "Hard")

    circ = 2.0 * math.pi * 66.0
    dashoffset = circ * (1.0 - min(solved / TOTAL_BLIND_75, 1.0))
    strip_w = max(int(round(350.0 * min(solved / TOTAL_BLIND_75, 1.0))), 12 if solved > 0 else 0)

    easy_w = int(round(362.0 * min(easy_cnt / EASY_TOTAL, 1.0)))
    med_w = int(round(362.0 * min(med_cnt / MEDIUM_TOTAL, 1.0)))
    hard_w = int(round(362.0 * min(hard_cnt / HARD_TOTAL, 1.0)))

    topic_counts: dict[str, int] = {}
    for s in solutions:
        topic_counts[s["topic_dir"]] = topic_counts.get(s["topic_dir"], 0) + 1

    completed_topics = [
        f"{t} ({topic_counts[t]}/{TOPIC_TOTALS[t]})"
        for t in TOPIC_TOTALS
        if topic_counts.get(t, 0) >= TOPIC_TOTALS[t]
    ]
    if completed_topics:
        comp_text = completed_topics[-1]
    elif topic_counts:
        best_t = max(topic_counts, key=lambda k: topic_counts[k] / TOPIC_TOTALS.get(k, 1))
        comp_text = f"{best_t} · {topic_counts[best_t]}/{TOPIC_TOTALS.get(best_t, 1)}"
    else:
        comp_text = "None yet"

    next_milestone = min(((solved // 10) + 1) * 10, TOTAL_BLIND_75)

    svg = f"""<svg width="840" height="298" viewBox="0 0 840 298" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="dClipL"><rect x="0" y="0" width="406" height="298" rx="28" /></clipPath>
    <clipPath id="dClipRT"><rect x="420" y="0" width="420" height="198" rx="28" /></clipPath>
    <clipPath id="dClipBL"><rect x="420" y="212" width="203" height="86" rx="24" /></clipPath>
    <clipPath id="dClipBR"><rect x="637" y="212" width="203" height="86" rx="24" /></clipPath>

    <linearGradient id="dBgL" x1="0" y1="0" x2="406" y2="298" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#141E36" />
      <stop offset="100%" stop-color="#151429" />
    </linearGradient>
    <radialGradient id="dGlowL1" cx="20%" cy="15%" r="65%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#141E36" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="dGlowL2" cx="85%" cy="85%" r="60%">
      <stop offset="0%" stop-color="#F43F9E" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#151429" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="dBgRT" x1="420" y1="0" x2="840" y2="198" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#161D33" />
      <stop offset="100%" stop-color="#1B162E" />
    </linearGradient>
    <radialGradient id="dGlowRT" cx="85%" cy="10%" r="65%">
      <stop offset="0%" stop-color="#FBBF24" stop-opacity="0.15" />
      <stop offset="100%" stop-color="#1B162E" stop-opacity="0" />
    </radialGradient>

    <linearGradient id="dSheen" x1="0" y1="0" x2="0" y2="95" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.09" />
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>

    <linearGradient id="dBrdL" x1="0" y1="0" x2="406" y2="298" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.48" />
      <stop offset="100%" stop-color="#F43F9E" stop-opacity="0.32" />
    </linearGradient>
    <linearGradient id="dBrdRT" x1="420" y1="0" x2="840" y2="198" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#34D399" stop-opacity="0.38" />
      <stop offset="100%" stop-color="#FBBF24" stop-opacity="0.35" />
    </linearGradient>

    <linearGradient id="ringColor" x1="110" y1="84" x2="155" y2="105" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#F43F9E" />
    </linearGradient>
    <linearGradient id="stripGrad" x1="28" y1="258" x2="80" y2="258" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8" />
      <stop offset="100%" stop-color="#F43F9E" />
    </linearGradient>

    <style>
      .ringArc {{
        stroke-dasharray: {circ:.1f};
        stroke-dashoffset: {dashoffset:.1f};
        animation: drawArc 1.4s cubic-bezier(0.22, 1, 0.36, 1) forwards;
      }}
      @keyframes drawArc {{
        from {{ stroke-dashoffset: {circ:.1f}; }}
        to {{ stroke-dashoffset: {dashoffset:.1f}; }}
      }}
      .easyBar {{
        transform-origin: 449px 0px;
        animation: grow 1.2s cubic-bezier(0.22, 1, 0.36, 1) forwards;
      }}
      @keyframes grow {{
        from {{ transform: scaleX(0); }}
        to {{ transform: scaleX(1); }}
      }}
      .liveDot {{
        animation: dPulse 2.1s ease-out infinite;
        transform-origin: 228px 202px;
      }}
      @keyframes dPulse {{
        0% {{ transform: scale(1); opacity: 0.9; }}
        100% {{ transform: scale(2.8); opacity: 0; }}
      }}
    </style>
  </defs>

  <g clip-path="url(#dClipL)">
    <rect x="0" y="0" width="406" height="298" fill="url(#dBgL)" />
    <rect x="0" y="0" width="406" height="298" fill="url(#dGlowL1)" />
    <rect x="0" y="0" width="406" height="298" fill="url(#dGlowL2)" />
    <rect x="0" y="0" width="406" height="95" fill="url(#dSheen)" />

    <text x="28" y="38" fill="#94A3C2" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700" letter-spacing="1.8">OVERALL PROGRESS</text>

    <circle cx="116" cy="154" r="66" stroke="#232D47" stroke-width="13" />
    <circle class="ringArc" cx="116" cy="154" r="66" stroke="url(#ringColor)" stroke-width="13" stroke-linecap="round" transform="rotate(-90 116 154)" />

    <text x="116" y="158" text-anchor="middle" fill="#FFFFFF" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="26" font-weight="800">{pct_str}</text>
    <text x="116" y="179" text-anchor="middle" fill="#94A3C2" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700" letter-spacing="1.4">DONE</text>

    <text x="210" y="136" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif">
      <tspan fill="#FFFFFF" font-size="54" font-weight="800">{solved_pad}</tspan>
      <tspan fill="#7584A4" font-size="24" font-weight="700"> / {TOTAL_BLIND_75}</tspan>
    </text>
    <text x="212" y="168" fill="#CBD5E1" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="15" font-weight="500">{left} problems left</text>

    <rect x="210" y="186" width="144" height="32" rx="16" fill="#0F2E26" fill-opacity="0.9" stroke="#226854" stroke-width="1.2" />
    <circle class="liveDot" cx="228" cy="202" r="4" fill="#34D399" />
    <circle cx="228" cy="202" r="4" fill="#34D399" />
    <text x="290" y="206.5" text-anchor="middle" fill="#6EE7B7" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700" letter-spacing="1">IN PROGRESS</text>

    <rect x="28" y="258" width="350" height="8" rx="4" fill="#232D47" />
    <rect x="28" y="258" width="{strip_w}" height="8" rx="4" fill="url(#stripGrad)" />
  </g>
  <rect x="0.85" y="0.85" width="404.3" height="296.3" rx="27.15" stroke="url(#dBrdL)" stroke-width="1.5" />

  <g clip-path="url(#dClipRT)">
    <rect x="420" y="0" width="420" height="198" fill="url(#dBgRT)" />
    <rect x="420" y="0" width="420" height="198" fill="url(#dGlowRT)" />
    <rect x="420" y="0" width="420" height="85" fill="url(#dSheen)" />

    <text x="449" y="36" fill="#94A3C2" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700" letter-spacing="1.8">DIFFICULTY BREAKDOWN</text>

    <text x="449" y="70" fill="#F8FAFC" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="15.5" font-weight="600">Easy</text>
    <text x="811" y="70" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5">
      <tspan fill="#34D399" font-weight="700">{easy_cnt}</tspan>
      <tspan fill="#7584A4"> / {EASY_TOTAL}</tspan>
    </text>
    <rect x="449" y="80" width="362" height="10" rx="5" fill="#232D47" />
    <rect class="easyBar" x="449" y="80" width="{easy_w}" height="10" rx="5" fill="#34D399" />

    <text x="449" y="118" fill="#F8FAFC" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="15.5" font-weight="600">Medium</text>
    <text x="811" y="118" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5">
      <tspan fill="#FBBF24" font-weight="700">{med_cnt}</tspan>
      <tspan fill="#7584A4"> / {MEDIUM_TOTAL}</tspan>
    </text>
    <rect x="449" y="128" width="362" height="10" rx="5" fill="#232D47" />
    <rect x="449" y="128" width="{med_w}" height="10" rx="5" fill="#FBBF24" />

    <text x="449" y="166" fill="#F8FAFC" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="15.5" font-weight="600">Hard</text>
    <text x="811" y="166" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5">
      <tspan fill="#FB7185" font-weight="700">{hard_cnt}</tspan>
      <tspan fill="#7584A4"> / {HARD_TOTAL}</tspan>
    </text>
    <rect x="449" y="176" width="362" height="10" rx="5" fill="#232D47" />
    <rect x="449" y="176" width="{hard_w}" height="10" rx="5" fill="#FB7185" />
  </g>
  <rect x="420.85" y="0.85" width="418.3" height="196.3" rx="27.15" stroke="url(#dBrdRT)" stroke-width="1.5" />

  <g clip-path="url(#dClipBL)">
    <rect x="420" y="212" width="203" height="86" fill="#18203D" />
    <rect x="420" y="212" width="203" height="42" fill="url(#dSheen)" />
    <text x="444" y="243" fill="#93C5FD" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.4">TOPIC PROGRESS</text>
    <text x="444" y="275" fill="#FFFFFF" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="20" font-weight="700">{escape(comp_text)}</text>
  </g>
  <rect x="420.85" y="212.85" width="201.3" height="84.3" rx="23.15" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.5" />

  <g clip-path="url(#dClipBR)">
    <rect x="637" y="212" width="203" height="86" fill="#2A1633" />
    <rect x="637" y="212" width="203" height="42" fill="url(#dSheen)" />
    <text x="661" y="243" fill="#F9A8D4" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.4">NEXT MILESTONE</text>
    <text x="661" y="275" fill="#FFFFFF" font-family="-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="20" font-weight="700">{next_milestone} / {TOTAL_BLIND_75} Solved</text>
  </g>
  <rect x="637.85" y="212.85" width="201.3" height="84.3" rx="23.15" stroke="#F43F9E" stroke-opacity="0.48" stroke-width="1.5" />
</svg>
"""

    os.makedirs("assets", exist_ok=True)
    with open("assets/dashboard.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def update_problem_pills(solutions: list[dict[str, str]]) -> None:
    pill_dir = "assets/problems"
    os.makedirs(pill_dir, exist_ok=True)
    for idx, sol in enumerate(solutions):
        delay = (idx % 5) * 0.35
        svg = make_problem_pill_svg(sol["title"], delay)
        out_path = os.path.join(pill_dir, f"{sol['num']}-{sol['slug']}.svg")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg)


def update_readme(solutions: list[dict[str, str]]) -> None:
    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    solved_header = (
        "| # | Problem | Difficulty | Pattern | Time | Space | Solution |\n"
        "|:---:|:---|:---:|:---|:---:|:---:|:---:|"
    )
    rows = []
    for s in solutions:
        diff_pill = f"./assets/pill-{s['difficulty'].lower()}.svg"
        prob_pill = f"./assets/problems/{s['num']}-{s['slug']}.svg"
        lc_url = f"https://leetcode.com/problems/{s['slug']}/"
        rows.append(
            f"| `{s['num']}` | [![{s['title']}]({prob_pill})]({lc_url}) | "
            f"![{s['difficulty']}]({diff_pill}) | {s['topic_label']} | "
            f"`{s['time']}` | `{s['space']}` | [![Python](./assets/btn-code.svg)]({s['path']}) |"
        )
    solved_table = solved_header + "\n" + "\n".join(rows)

    solved_pattern = re.compile(
        r"(<!-- SOLVED_TABLE_START -->)\s*.*?\s*(<!-- SOLVED_TABLE_END -->)",
        re.DOTALL,
    )
    if solved_pattern.search(readme):
        readme = solved_pattern.sub(
            lambda m: f"{m.group(1)}\n\n{solved_table}\n\n{m.group(2)}",
            readme,
        )

    topic_counts: dict[str, int] = {}
    for s in solutions:
        topic_counts[s["topic_dir"]] = topic_counts.get(s["topic_dir"], 0) + 1

    roadmap_header = (
        "| Category | Core Concepts | Progress | Status |\n"
        "|:---|:---|:---:|:---:|"
    )
    roadmap_rows = [
        ("Arrays", "Hash maps, frequency tables, prefix products"),
        ("Two-Pointers", "Left/right pointer convergence"),
        ("Sliding-Window", "Dynamic & fixed window bounds"),
        ("Stack", "LIFO matching, monotonic structures"),
        ("Binary-Search", "Logarithmic search space reduction"),
        ("Linked-List", "Pointer manipulation, fast & slow runners"),
        ("Trees", "DFS/BFS traversals, BST properties, tries"),
        ("Graphs", "Graph traversal, topological sort, union-find"),
        ("Dynamic-Programming", "Memoization, tabulation, state compression"),
        ("Heap", "Priority queues, top-k tracking"),
        ("Backtracking", "Decision trees, subsets & combinations"),
        ("Greedy", "Local optima, jump & interval choices"),
        ("Intervals", "Overlap merging, scheduling"),
        ("Math", "Matrix rotation, number theory"),
        ("Bit-Manipulation", "XOR tricks, bit masks"),
    ]

    r_lines = []
    for key, desc in roadmap_rows:
        total = TOPIC_TOTALS[key]
        done = topic_counts.get(key, 0)
        label = TOPIC_DISPLAY[key]
        if done >= total and total > 0:
            pill = "./assets/pill-complete.svg"
            status_alt = "Complete"
        elif done > 0:
            pill = "./assets/pill-active.svg"
            status_alt = "Active"
        else:
            pill = "./assets/pill-queued.svg"
            status_alt = "Queued"
        r_lines.append(f"| **{label}** | {desc} | `{done} / {total}` | ![{status_alt}]({pill}) |")

    roadmap_table = roadmap_header + "\n" + "\n".join(r_lines)
    roadmap_pattern = re.compile(
        r"(<!-- ROADMAP_TABLE_START -->)\s*.*?\s*(<!-- ROADMAP_TABLE_END -->)",
        re.DOTALL,
    )
    if roadmap_pattern.search(readme):
        readme = roadmap_pattern.sub(
            lambda m: f"{m.group(1)}\n\n{roadmap_table}\n\n{m.group(2)}",
            readme,
        )

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


def main() -> None:
    solutions = parse_solutions()
    update_dashboard_svg(solutions)
    update_problem_pills(solutions)
    update_readme(solutions)
    print(f"Updated dashboard, {len(solutions)} problem pills, and README.md")


if __name__ == "__main__":
    main()
