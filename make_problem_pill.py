"""
Generate a matching Mario-Glass animated pill SVG for any new Blind 75 problem.

Usage:
    python make_problem_pill.py 121 "Best Time to Buy and Sell Stock"
"""

import os
import re
import sys
from xml.sax.saxutils import escape


def estimate_text_width(text: str) -> float:
    wide = set("MWmw@#%&")
    upper = set("ABCDEFGHIJKLNOPQRSTUVXYZ")
    narrow = set("ijlftI1!|.,:;\'` ")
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


def generate_pill(problem_num: int, title: str, out_dir: str = "assets/problems") -> str:
    os.makedirs(out_dir, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    filename = f"{problem_num:04d}-{slug}.svg"
    filepath = os.path.join(out_dir, filename)

    width = max(int(round(28 + estimate_text_width(title) + 38)), 114)
    arrow_x = width - 16
    safe_title = escape(title)

    svg = f"""<svg width="{width}" height="28" viewBox="0 0 {width} 28" fill="none" xmlns="http://www.w3.org/2000/svg">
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
</svg>"""

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(svg)

    print(f"Created: {filepath}")
    print(f"Markdown: [![{title}](./assets/problems/{filename})](https://leetcode.com/problems/{slug}/)")
    return filepath


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print('Usage: python make_problem_pill.py <number> "<Problem Title>"')
        sys.exit(1)
    generate_pill(int(sys.argv[1]), " ".join(sys.argv[2:]))
