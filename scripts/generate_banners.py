#!/usr/bin/env python3
"""Auto-generate bilingual blue-light SVG hero banners for lean4-open-problems.

Reads the 5 domain <details> tables (plus optional conditional bonus section)
from README.md and regenerates:
  - assets/banner.svg     (English, Glacier & Cobalt Light)
  - assets/banner_zh.svg  (Chinese, 浅底冰蓝版)

Zero third-party dependencies (Python 3.9+ standard library only).

Usage:
  python scripts/generate_banners.py
  python scripts/generate_banners.py --check
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple


STRINGS: Dict[str, Dict[str, object]] = {
    "en": {
        "filename": "banner.svg",
        "prefix": "blen",
        "eyebrow_left": "LEAN 4 OPEN PROBLEMS",
        "eyebrow_sep_x": 236,
        "eyebrow_sub_x": 254,
        "eyebrow_sub": "FORMALIZED RESEARCH PORTAL",
        "eyebrow_right": "Lean 4.36.0 · Mathlib",
        "headline": "Machine-Verified Open Mathematics",
        "headline_size": 36,
        "subtitle": "Settling, refuting, and sharpening research conjectures across five fields — independently replayable.",
        "unit": "repos",
        "domains": [
            ("Analytic NT", "& Sieves"),
            ("Additive, Ergodic", "& Harmonic"),
            ("Extremal &", "Combinatorics"),
            ("Geometry, Rigidity", "& Discrete"),
            ("Diophantine &", "Pair Correlations"),
        ],
        "footer_with_bonus": "Empty-env leanchecker --from-export · propext, Classical.choice, Quot.sound only · +{bonus} conditional (abc)",
        "footer_no_bonus": "Empty-env leanchecker --from-export · propext, Classical.choice, Quot.sound only",
        "card_label": "UNCONDITIONAL",
        "card_sub": "verified repositories",
        "m1_label": "sorry / custom",
        "m2_val": "30s",
        "m2_label": "offline replay",
        "font_sans": "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif",
        "aria": "Lean 4 Open Problems: {total} unconditional machine-verified repositories across 5 mathematical domains, Lean 4.36.0, zero sorry, 30-second offline kernel replay",
    },
    "zh": {
        "filename": "banner_zh.svg",
        "prefix": "blzh",
        "eyebrow_left": "LEAN 4 公开数学问题",
        "eyebrow_sep_x": 216,
        "eyebrow_sub_x": 234,
        "eyebrow_sub": "形式化数学总索引",
        "eyebrow_right": "Lean 4.36.0 · 纯 Mathlib 基线",
        "headline": "机器内核验证的公开数学研究",
        "headline_size": 35,
        "subtitle": "涵盖五大数学领域的问题解答、显式反例与精确阈值 — 零 sorry，全量可独立离线回放。",
        "unit": "仓",
        "domains": [
            ("解析数论", "筛法与素数间隙"),
            ("加性组合", "遍历论与调和分析"),
            ("极值组合", "结构与概率图论"),
            ("几何刚性", "球码与离散分析"),
            ("丢番图逼近", "配对相关与数域格"),
        ],
        "footer_with_bonus": "空环境 leanchecker --from-export · 仅依赖标准三公理 · 另含 +{bonus} 项条件证明（abc）",
        "footer_no_bonus": "空环境 leanchecker --from-export · 仅依赖标准三公理",
        "card_label": "无条件机检通过",
        "card_sub": "独立形式化仓库",
        "m1_label": "sorry / 自设公理",
        "m2_val": "30s",
        "m2_label": "离线内核复验",
        "font_sans": "'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
        "aria": "Lean 4 公开数学问题：{total} 个无条件机检形式化仓库，覆盖五大数学领域，Lean 4.36.0，零 sorry，30 秒离线内核复验",
    },
}

BAR_COLORS = ["#38BDF8", "#0EA5E9", "#2563EB", "#1D4ED8", "#1E3A8A"]


def parse_readme_counts(readme_path: Path) -> Tuple[List[int], int]:
    """Count repository table rows inside <details> sections of README.md."""
    text = readme_path.read_text(encoding="utf-8")
    blocks = re.findall(r"<details[^>]*>(.*?)</details>", text, flags=re.S)
    counts: List[int] = []
    for block in blocks:
        rows = re.findall(r"^\|\s*\[[^\]]+\]\([^)]+\)\s*\|", block, flags=re.M)
        counts.append(len(rows))
    if len(counts) < 5:
        raise ValueError(
            f"Expected at least 5 <details> domain tables in {readme_path}, found {len(counts)}"
        )
    domain_counts = counts[:5]
    bonus = counts[5] if len(counts) > 5 else 0
    return domain_counts, bonus


def compute_bar_widths(
    counts: List[int], total_width: int = 796, gap: int = 4
) -> List[Tuple[int, int]]:
    """Compute proportional (x, width) segments spanning x=44..44+total_width."""
    usable = total_width - gap * (len(counts) - 1)
    total = sum(counts) or 1
    raw = [c * usable / total for c in counts]
    widths = [max(16, int(round(w))) for w in raw]
    diff = usable - sum(widths)
    idx = max(range(len(widths)), key=lambda i: widths[i])
    widths[idx] += diff
    x = 44
    segments: List[Tuple[int, int]] = []
    for w in widths:
        segments.append((x, w))
        x += w + gap
    return segments


def render_blue_light_svg(lang: str, domain_counts: List[int], bonus: int) -> str:
    """Render the Glacier & Cobalt Light SVG banner in English ('en') or Chinese ('zh')."""
    s = STRINGS[lang]
    p = s["prefix"]
    total = sum(domain_counts)
    segs = compute_bar_widths(domain_counts)
    tile_xs = [44, 205, 366, 527, 688]
    tile_ws = [151, 151, 151, 151, 152]
    mono = "'JetBrains Mono', 'Cascadia Mono', Consolas, monospace"
    sans = s["font_sans"]
    eyebrow_font = sans if lang == "zh" else mono
    footer_font = sans if lang == "zh" else mono
    card_label_spacing = "2.2" if lang == "zh" else "1.8"
    eyebrow_spacing = "1.0" if lang == "zh" else "1.2"
    eyebrow_sub_spacing = "1.0" if lang == "zh" else "1.1"
    aria_label = str(s["aria"]).format(total=total)

    bar_rects = "\n".join(
        f'    <rect x="{x}" y="156" width="{w}" height="12" rx="4" fill="{BAR_COLORS[i]}"/>'
        for i, (x, w) in enumerate(segs)
    )

    tiles = []
    for i, (tx, tw) in enumerate(zip(tile_xs, tile_ws)):
        l1, l2 = s["domains"][i]  # type: ignore[index]
        l1_esc = str(l1).replace("&", "&amp;")
        l2_esc = str(l2).replace("&", "&amp;")
        tiles.append(
            f"""    <rect x="{tx}" y="184" width="{tw}" height="72" rx="8" fill="#FFFFFF" stroke="#C7DDF6" stroke-width="1.2"/>
    <circle cx="{tx + 16}" cy="204" r="4.5" fill="{BAR_COLORS[i]}"/>
    <text x="{tx + 28}" y="209" font-family="{mono}" font-size="15.5" font-weight="700" fill="#0F172A">{domain_counts[i]}</text>
    <text x="{tx + tw - 12}" y="208" text-anchor="end" font-family="{sans}" font-size="11" fill="#64748B">{s['unit']}</text>
    <text x="{tx + 12}" y="231" font-family="{sans}" font-size="12" font-weight="700" fill="#0F172A">{l1_esc}</text>
    <text x="{tx + 12}" y="247" font-family="{sans}" font-size="11" fill="#475569">{l2_esc}</text>"""
        )
    tiles_xml = "\n".join(tiles)

    footer_tpl = s["footer_with_bonus"] if bonus > 0 else s["footer_no_bonus"]
    footer_text = str(footer_tpl).format(bonus=bonus)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-label="{aria_label}">
  <defs>
    <linearGradient id="{p}-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F7FBFF"/>
      <stop offset="100%" stop-color="#EBF4FE"/>
    </linearGradient>
    <linearGradient id="{p}-card" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0D1C36"/>
      <stop offset="100%" stop-color="#081224"/>
    </linearGradient>
    <linearGradient id="{p}-accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2563EB"/>
      <stop offset="60%" stop-color="#0EA5E9"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
  </defs>

  <rect x="0" y="0" width="1200" height="310" rx="14" fill="url(#{p}-bg)"/>
  <rect x="0.75" y="0.75" width="1198.5" height="308.5" rx="13.25" fill="none" stroke="#C5DCF5" stroke-width="1.5"/>
  <rect x="44" y="0" width="360" height="4" rx="2" fill="url(#{p}-accent)"/>

  <text x="44" y="45" font-family="{eyebrow_font}" font-size="13.5" font-weight="700" letter-spacing="{eyebrow_spacing}" fill="#1D4ED8">{s['eyebrow_left']}</text>
  <text x="{s['eyebrow_sep_x']}" y="45" font-family="{mono}" font-size="13.5" fill="#94B5D9">|</text>
  <text x="{s['eyebrow_sub_x']}" y="45" font-family="{eyebrow_font}" font-size="13" font-weight="600" letter-spacing="{eyebrow_sub_spacing}" fill="#3B5578">{s['eyebrow_sub']}</text>
  <text x="840" y="45" text-anchor="end" font-family="{eyebrow_font}" font-size="12.5" fill="#526D8F">{s['eyebrow_right']}</text>

  <text x="44" y="100" font-family="{sans}" font-size="{s['headline_size']}" font-weight="800" letter-spacing="-0.4" fill="#0F172A">{s['headline']}</text>
  <text x="44" y="132" font-family="{sans}" font-size="15" fill="#3B5578">{s['subtitle']}</text>

  <!-- Proportional 5-domain bar ({' + '.join(map(str, domain_counts))} = {total}) -->
  <g>
{bar_rects}
  </g>

  <g>
{tiles_xml}
  </g>

  <text x="44" y="286" font-family="{footer_font}" font-size="12" fill="#475569">{footer_text}</text>

  <rect x="876" y="28" width="292" height="254" rx="12" fill="url(#{p}-card)"/>
  <rect x="972" y="28" width="100" height="3.5" rx="1.75" fill="#38BDF8"/>
  <text x="1022" y="64" text-anchor="middle" font-family="{eyebrow_font}" font-size="13.5" font-weight="700" letter-spacing="{card_label_spacing}" fill="#38BDF8">{s['card_label']}</text>

  <text x="1022" y="136" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif" font-size="68" font-weight="800" letter-spacing="-2" fill="#FFFFFF">{total}</text>
  <text x="1022" y="164" text-anchor="middle" font-family="{sans}" font-size="14" fill="#A5C4E8">{s['card_sub']}</text>

  <line x1="908" y1="186" x2="1136" y2="186" stroke="#223F6E" stroke-width="1.2"/>

  <text x="964" y="224" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif" font-size="24" font-weight="700" fill="#38BDF8">0</text>
  <text x="964" y="246" text-anchor="middle" font-family="{sans}" font-size="11.5" fill="#89ABD4">{s['m1_label']}</text>

  <line x1="1022" y1="204" x2="1022" y2="254" stroke="#223F6E" stroke-width="1.2"/>

  <text x="1080" y="224" text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, sans-serif" font-size="24" font-weight="700" fill="#F0F8FF">{s['m2_val']}</text>
  <text x="1080" y="246" text-anchor="middle" font-family="{sans}" font-size="11.5" fill="#89ABD4">{s['m2_label']}</text>
</svg>
"""


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Generate bilingual blue-light SVG banners from README.md counts."
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=repo_root / "README.md",
        help="Primary README file to count repositories from (default: README.md)",
    )
    parser.add_argument(
        "--readme-zh",
        type=Path,
        default=repo_root / "README_zh.md",
        help="Optional Chinese README to cross-check counts against",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=repo_root / "assets",
        help="Output directory for banner.svg and banner_zh.svg (default: assets/)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing SVGs are up to date without modifying them (exit 1 if stale)",
    )
    args = parser.parse_args()

    domain_counts, bonus = parse_readme_counts(args.readme)
    if args.readme_zh.exists():
        zh_counts, zh_bonus = parse_readme_counts(args.readme_zh)
        if (zh_counts, zh_bonus) != (domain_counts, bonus):
            print(
                f"WARNING: {args.readme_zh.name} counts ({zh_counts}, +{zh_bonus}) "
                f"differ from {args.readme.name} ({domain_counts}, +{bonus}).",
                file=sys.stderr,
            )

    args.out.mkdir(parents=True, exist_ok=True)
    stale = False

    for lang in ("en", "zh"):
        dest = args.out / str(STRINGS[lang]["filename"])
        expected = render_blue_light_svg(lang, domain_counts, bonus)
        if args.check:
            current = dest.read_text(encoding="utf-8") if dest.exists() else ""
            if current != expected:
                print(f"STALE: {dest}", file=sys.stderr)
                stale = True
            else:
                print(f"OK: {dest} (total={sum(domain_counts)}, counts={domain_counts}, bonus=+{bonus})")
        else:
            with dest.open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(expected)
            print(f"WROTE: {dest} (total={sum(domain_counts)}, counts={domain_counts}, bonus=+{bonus})")

    return 1 if stale else 0


if __name__ == "__main__":
    raise SystemExit(main())
