#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""로봇 콘텐츠 진화의 계보 — 칼럼 삽화 생성기 (SVG -> Chromium 스크린샷)"""
import os, pathlib
from playwright.sync_api import sync_playwright

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE / "img"
OUT.mkdir(exist_ok=True)
FONTDIR = BASE / "node_modules/@fontsource/noto-sans-kr/files"

PAPER = "#F3EEE4"
INK = "#20303A"
INK2 = "#5C6B73"
BRONZE = "#A9743C"
TEAL = "#2C6E7F"
RED = "#B4553F"
LINE = "#C9BEAA"

SHELL = """<!doctype html><meta charset="utf-8">
<style>
@font-face{{font-family:'NSK';font-weight:300;src:url('{fd}/noto-sans-kr-korean-300-normal.woff2') format('woff2')}}
@font-face{{font-family:'NSK';font-weight:400;src:url('{fd}/noto-sans-kr-korean-400-normal.woff2') format('woff2')}}
@font-face{{font-family:'NSK';font-weight:500;src:url('{fd}/noto-sans-kr-korean-500-normal.woff2') format('woff2')}}
@font-face{{font-family:'NSK';font-weight:700;src:url('{fd}/noto-sans-kr-korean-700-normal.woff2') format('woff2')}}
@font-face{{font-family:'NSK';font-weight:900;src:url('{fd}/noto-sans-kr-korean-900-normal.woff2') format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;background:{paper};font-family:'NSK',sans-serif;overflow:hidden}}
svg{{display:block}}
text{{font-family:'NSK',sans-serif}}
</style>
{body}
"""


def svg(w, h, inner, defs=""):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{defs}</defs><rect width="{w}" height="{h}" fill="{PAPER}"/>{inner}</svg>')


def txt(x, y, s, size=18, fill=INK, weight=400, anchor="start", ls="0", op=1):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}">{s}</text>')


# ---------------------------------------------------------------- 단계별 삽화
def art_talos():
    g = []
    # 태양
    g.append(f'<circle cx="430" cy="80" r="30" fill="none" stroke="{BRONZE}" stroke-width="2"/>')
    for i in range(12):
        import math
        a = i * math.pi / 6
        x1, y1 = 430 + 38 * math.cos(a), 80 + 38 * math.sin(a)
        x2, y2 = 430 + 48 * math.cos(a), 80 + 48 * math.sin(a)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BRONZE}" stroke-width="1.6" opacity=".7"/>')
    # 거인
    G = f'stroke="{INK}" stroke-width="2.6" fill="none" stroke-linejoin="round"'
    g.append(f'<circle cx="250" cy="98" r="34" {G}/>')
    g.append(f'<circle cx="238" cy="94" r="3.4" fill="{INK}"/><circle cx="262" cy="94" r="3.4" fill="{INK}"/>')
    g.append(f'<line x1="250" y1="132" x2="250" y2="150" {G}/>')
    g.append(f'<rect x="200" y="150" width="100" height="132" rx="10" {G}/>')
    g.append(f'<line x1="216" y1="176" x2="284" y2="176" stroke="{BRONZE}" stroke-width="2"/>')
    g.append(f'<line x1="216" y1="196" x2="284" y2="196" stroke="{BRONZE}" stroke-width="2" opacity=".7"/>')
    g.append(f'<line x1="216" y1="216" x2="284" y2="216" stroke="{BRONZE}" stroke-width="2" opacity=".45"/>')
    g.append(f'<path d="M200 164 L162 210 L162 250" {G} stroke-linecap="round"/>')
    g.append(f'<path d="M300 164 L338 210 L338 250" {G} stroke-linecap="round"/>')
    g.append(f'<rect x="216" y="282" width="26" height="86" rx="6" {G}/>')
    g.append(f'<rect x="258" y="282" width="26" height="86" rx="6" {G}/>')
    g.append(f'<line x1="204" y1="382" x2="300" y2="382" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    # 발목의 급소(밸브)
    g.append(f'<circle cx="229" cy="356" r="17" fill="none" stroke="{RED}" stroke-width="2.6"/>')
    g.append(f'<line x1="221" y1="348" x2="237" y2="364" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>')
    g.append(f'<path d="M229 373 q-4 12 0 16 q4 -4 0 -16" fill="{RED}" opacity=".85"/>')
    g.append(f'<path d="M226 398 q-3 9 0 12 q3 -3 0 -12" fill="{RED}" opacity=".55"/>')
    g.append(f'<line x1="248" y1="356" x2="330" y2="356" stroke="{RED}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    g.append(txt(336, 352, "단 하나의 급소", 15, RED, 500))
    g.append(txt(336, 372, "만든 자가 남겨둔 죽음", 13, INK2, 400))
    # 사람(대비)
    g.append(f'<circle cx="96" cy="342" r="8" stroke="{INK2}" stroke-width="2" fill="none"/>')
    g.append(f'<path d="M96 350 L96 372 M84 358 L108 358 M96 372 L86 388 M96 372 L106 388" stroke="{INK2}" stroke-width="2" fill="none" stroke-linecap="round"/>')
    # 바다
    for i, y in enumerate((404, 418, 432)):
        g.append(f'<path d="M40 {y} q30 -8 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="{TEAL}" stroke-width="1.6" opacity="{0.55 - i*0.13:.2f}"/>')
    return "".join(g)


def art_automata():
    import math
    g = []
    cx, cy, r = 268, 218, 104
    teeth = []
    for i in range(24):
        a = i * math.pi / 12
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a)
        teeth.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BRONZE}" stroke-width="6" stroke-linecap="round"/>')
    g += teeth
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BRONZE}" stroke-width="3"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r-16}" fill="none" stroke="{BRONZE}" stroke-width="1.2" opacity=".5"/>')
    # 작은 톱니
    r2 = 46
    for i in range(14):
        a = i * math.pi / 7
        x1, y1 = 400 + r2 * math.cos(a), 106 + r2 * math.sin(a)
        x2, y2 = 400 + (r2 + 10) * math.cos(a), 106 + (r2 + 10) * math.sin(a)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BRONZE}" stroke-width="4.5" stroke-linecap="round" opacity=".8"/>')
    g.append(f'<circle cx="400" cy="106" r="{r2}" fill="none" stroke="{BRONZE}" stroke-width="2.4" opacity=".8"/>')
    # 글 쓰는 인형
    G = f'stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    g.append(f'<circle cx="248" cy="164" r="24" {G}/>')
    g.append(f'<circle cx="240" cy="162" r="2.6" fill="{INK}"/><circle cx="257" cy="162" r="2.6" fill="{INK}"/>')
    g.append(f'<path d="M240 176 q8 5 16 0" {G}/>')
    g.append(f'<path d="M248 188 L248 236 M214 214 L248 196 M248 208 L292 232" {G}/>')
    g.append(f'<rect x="196" y="236" width="150" height="8" rx="3" fill="{INK}" opacity=".85"/>')
    g.append(f'<line x1="292" y1="232" x2="308" y2="212" stroke="{TEAL}" stroke-width="3" stroke-linecap="round"/>')
    g.append(f'<rect x="252" y="248" width="78" height="46" rx="3" fill="#FBF8F2" stroke="{LINE}" stroke-width="1.5"/>')
    for i, y in enumerate((262, 274, 286)):
        g.append(f'<line x1="262" y1="{y}" x2="{320 - i*20}" y2="{y}" stroke="{TEAL}" stroke-width="1.6" opacity=".8"/>')
    # 체스 두는 터키인(속임수)
    bx, by = 44, 300
    g.append(f'<rect x="{bx}" y="{by}" width="124" height="88" rx="4" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                g.append(f'<rect x="{bx+8+i*27}" y="{by-16+j*8}" width="27" height="8" fill="{INK}" opacity=".18"/>')
    g.append(f'<rect x="{bx+8}" y="{by-16}" width="108" height="16" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    g.append(f'<path d="M{bx+52} {by+70} q-14 -10 -8 -26 q4 -12 16 -12 q12 0 16 12 q6 16 -8 26 z" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>')
    g.append(f'<circle cx="{bx+60}" cy="{by+22}" r="11" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>')
    g.append(txt(bx + 2, by + 106, "상자 안의 사람 — 기계 흉내의 원형", 13, RED, 500))
    return "".join(g)


def art_rur():
    g = []
    # 공장 골조
    g.append(f'<path d="M40 60 L160 26 L280 60 L400 26 L520 60" fill="none" stroke="{LINE}" stroke-width="2.4"/>')
    g.append(f'<line x1="40" y1="60" x2="520" y2="60" stroke="{LINE}" stroke-width="1.6"/>')
    for x in (100, 220, 340, 460):
        g.append(f'<line x1="{x}" y1="60" x2="{x}" y2="86" stroke="{LINE}" stroke-width="1.4"/>')
        g.append(f'<circle cx="{x}" cy="94" r="8" fill="none" stroke="{BRONZE}" stroke-width="1.8"/>')
    # 컨베이어
    g.append(f'<rect x="40" y="330" width="480" height="18" rx="9" fill="{INK}" opacity=".9"/>')
    for x in range(64, 520, 44):
        g.append(f'<circle cx="{x}" cy="366" r="14" fill="none" stroke="{INK2}" stroke-width="2"/>')
    g.append(f'<path d="M470 300 L510 300 M498 288 L512 300 L498 312" fill="none" stroke="{INK2}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
    # 동일한 로봇들
    def worker(x, col, raised=False, op=1.0):
        s = [f'<circle cx="{x}" cy="180" r="22" fill="none" stroke="{col}" stroke-width="2.6" opacity="{op}"/>',
             f'<rect x="{x-24}" y="212" width="48" height="76" rx="6" fill="none" stroke="{col}" stroke-width="2.6" opacity="{op}"/>',
             f'<line x1="{x-8}" y1="288" x2="{x-8}" y2="330" stroke="{col}" stroke-width="2.6" opacity="{op}"/>',
             f'<line x1="{x+8}" y1="288" x2="{x+8}" y2="330" stroke="{col}" stroke-width="2.6" opacity="{op}"/>',
             f'<line x1="{x-14}" y1="176" x2="{x-6}" y2="176" stroke="{col}" stroke-width="3" opacity="{op}"/>',
             f'<line x1="{x+6}" y1="176" x2="{x+14}" y2="176" stroke="{col}" stroke-width="3" opacity="{op}"/>']
        if raised:
            s.append(f'<path d="M{x-24} 232 L{x-50} 196" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" opacity="{op}"/>')
            s.append(f'<path d="M{x+24} 232 L{x+50} 190" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" opacity="{op}"/>')
        else:
            s.append(f'<path d="M{x-24} 226 L{x-40} 268" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" opacity="{op}"/>')
            s.append(f'<path d="M{x+24} 226 L{x+40} 268" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" opacity="{op}"/>')
        return "".join(s)
    for i, x in enumerate((104, 216, 328)):
        g.append(worker(x, INK, False, 1 - i * 0.05))
    g.append(worker(452, RED, True))
    # 균열
    g.append(f'<path d="M392 60 L404 150 L384 214 L412 292 L396 348" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="10 6" opacity=".85"/>')
    g.append(txt(392, 402, "robota = 강제 노역", 14, INK2, 500))
    g.append(txt(40, 402, "같은 몸, 같은 속도, 같은 값", 14, INK2, 400))
    return "".join(g)


def art_asimov():
    import math
    g = []
    cx, cy = 268, 196
    rings = [(140, "제1원칙 · 인간에게 해를 끼치지 않는다", BRONZE),
             (104, "제2원칙 · 인간의 명령에 복종한다", TEAL),
             (68, "제3원칙 · 자신을 보호한다", INK2)]
    for r, label, col in rings:
        g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="2.4" opacity=".95"/>')
    # 1원칙 고리의 균열
    g.append(f'<path d="M{cx+140} {cy} a140 140 0 0 1 -41 99" fill="none" stroke="{PAPER}" stroke-width="6"/>')
    g.append(f'<path d="M{cx+140} {cy} a140 140 0 0 1 -41 99" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="7 7"/>')
    g.append(f'<circle cx="{cx+118}" cy="{cy+76}" r="7" fill="{RED}"/>')
    g.append(f'<line x1="{cx+124}" y1="{cy+82}" x2="{cx+152}" y2="{cy+112}" stroke="{RED}" stroke-width="1.4"/>')
    g.append(txt(cx + 158, cy + 118, "모순의 지점", 14, RED, 500))
    # 중심 회로
    g.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    for i in range(8):
        a = i * math.pi / 4 + math.pi / 8
        x1, y1 = cx + 34 * math.cos(a), cy + 34 * math.sin(a)
        x2, y2 = cx + 56 * math.cos(a), cy + 56 * math.sin(a)
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.8" opacity=".8"/>')
        g.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="3.4" fill="{INK}" opacity=".8"/>')
    g.append(f'<path d="M{cx-14} {cy+6} q7 -18 14 0 q7 18 14 0" fill="none" stroke="{BRONZE}" stroke-width="2.4" stroke-linecap="round"/>')
    # 라벨
    g.append(txt(cx, cy - 148, "제 1 원칙", 14, BRONZE, 700, "middle", "1"))
    g.append(txt(cx, cy - 112, "제 2 원칙", 13, TEAL, 700, "middle", "1"))
    g.append(txt(cx, cy - 76, "제 3 원칙", 12, INK2, 700, "middle", "1"))
    g.append(txt(40, 402, "원칙은 해답이 아니었다", 15, INK, 500))
    g.append(txt(40, 426, "아시모프는 원칙이 어떻게 무너지는지 보여주려 원칙을 세웠다", 13.5, INK2, 400))
    return "".join(g)


def art_replicant():
    g = []
    cx, cy, r = 300, 196, 132
    defs = (f'<clipPath id="lh"><rect x="{cx-r-4}" y="{cy-r-4}" width="{r+4}" height="{2*r+8}"/></clipPath>'
            f'<clipPath id="rh"><rect x="{cx}" y="{cy-r-4}" width="{r+8}" height="{2*r+8}"/></clipPath>'
            f'<clipPath id="hd"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    g.append(f'<defs>{defs}</defs>')
    # 배경 빗줄기
    for x in range(70, 560, 46):
        g.append(f'<line x1="{x}" y1="30" x2="{x-14}" y2="430" stroke="{TEAL}" stroke-width="1" opacity=".14"/>')
    # 머리
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2.8"/>')
    # 왼쪽 절반: 인간 — 부드러운 등고선
    g.append(f'<g clip-path="url(#hd)">')
    for i in range(7):
        yy = cy - 110 + i * 34
        g.append(f'<path d="M{cx-r} {yy} q60 {18 if i%2==0 else -18} {r} 0" fill="none" stroke="{INK2}" stroke-width="1.2" opacity=".4" clip-path="url(#lh)"/>')
    # 오른쪽 절반: 기계 — 격자
    for i in range(9):
        yy = cy - 128 + i * 32
        g.append(f'<line x1="{cx}" y1="{yy}" x2="{cx+r}" y2="{yy}" stroke="{TEAL}" stroke-width="1.1" opacity=".5" clip-path="url(#rh)"/>')
    for i in range(5):
        xx = cx + 4 + i * 32
        g.append(f'<line x1="{xx}" y1="{cy-r}" x2="{xx}" y2="{cy+r}" stroke="{TEAL}" stroke-width="1.1" opacity=".5" clip-path="url(#rh)"/>')
    for nx, ny in ((cx + 36, cy + 64), (cx + 68, cy - 32), (cx + 100, cy + 32)):
        g.append(f'<circle cx="{nx}" cy="{ny}" r="4" fill="{TEAL}" opacity=".85" clip-path="url(#rh)"/>')
    g.append('</g>')
    g.append(f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="7 6"/>')
    # 눈 — 왼쪽(인간) / 오른쪽(기계)
    g.append(f'<ellipse cx="{cx-58}" cy="{cy-24}" rx="26" ry="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>')
    g.append(f'<circle cx="{cx-58}" cy="{cy-24}" r="10" fill="{INK2}" opacity=".3"/>')
    g.append(f'<circle cx="{cx-58}" cy="{cy-24}" r="10" fill="none" stroke="{INK}" stroke-width="2"/>')
    g.append(f'<circle cx="{cx-58}" cy="{cy-24}" r="4" fill="{INK}"/>')
    g.append(f'<ellipse cx="{cx+58}" cy="{cy-24}" rx="26" ry="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>')
    g.append(f'<circle cx="{cx+58}" cy="{cy-24}" r="12" fill="{TEAL}" opacity=".35"/>')
    for rr in (12, 8, 4):
        g.append(f'<circle cx="{cx+58}" cy="{cy-24}" r="{rr}" fill="none" stroke="{TEAL}" stroke-width="1.6"/>')
    g.append(f'<circle cx="{cx+58}" cy="{cy-24}" r="2.6" fill="{RED}"/>')
    g.append(f'<rect x="{cx+44}" y="{cy-36}" width="7" height="7" fill="#FFFFFF" opacity=".95"/>')
    # 입
    g.append(f'<path d="M{cx-34} {cy+62} q34 16 68 0" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    # 보이트-캄프 지시선
    g.append(f'<line x1="{cx-84}" y1="{cy-24}" x2="{cx-176}" y2="{cy-64}" stroke="{RED}" stroke-width="1.3" stroke-dasharray="4 4"/>')
    g.append(txt(40, cy - 92, "공감능력 검사", 14, RED, 500))
    g.append(txt(40, cy - 72, "인간을 가려내는 기준이", 12.5, INK2))
    g.append(txt(40, cy - 54, "정작 인간을 배신한다", 12.5, INK2))
    # 기억 사진
    g.append(f'<g transform="rotate(-7 96 322)"><rect x="46" y="286" width="100" height="80" fill="#FBF8F2" stroke="{LINE}" stroke-width="1.6"/>'
             f'<rect x="54" y="294" width="84" height="52" fill="{TEAL}" opacity=".18"/>'
             f'<circle cx="78" cy="314" r="9" fill="none" stroke="{INK2}" stroke-width="1.4"/>'
             f'<path d="M58 340 l18 -16 l14 12 l16 -20 l18 24" fill="none" stroke="{INK2}" stroke-width="1.4"/>'
             f'<line x1="58" y1="356" x2="106" y2="356" stroke="{LINE}" stroke-width="1.4"/></g>')
    g.append(txt(46, 396, "이식된 기억", 13.5, INK2, 500))
    g.append(f'<line x1="150" y1="322" x2="{cx-70}" y2="{cy+30}" stroke="{INK2}" stroke-width="1.2" stroke-dasharray="4 4" opacity=".7"/>')
    # 라벨
    g.append(txt(cx - 66, cy - r - 16, "인간", 14, INK2, 500, "middle"))
    g.append(txt(cx + 66, cy - r - 16, "기계", 14, TEAL, 500, "middle"))
    g.append(txt(330, 400, "나는 무엇으로 나인가", 16, INK, 500))
    return "".join(g)


def art_samantha():
    import math
    g = []
    # 몸 없는 현존
    g.append(f'<ellipse cx="270" cy="176" rx="150" ry="104" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="8 7" opacity=".8"/>')
    g.append(f'<ellipse cx="270" cy="176" rx="112" ry="76" fill="{TEAL}" opacity=".07"/>')
    # 파형
    pts = []
    for i in range(0, 241):
        x = 152 + i
        y = 176 + 44 * math.sin(i / 13.0) * math.exp(-((i - 120) ** 2) / 12000.0)
        pts.append(f"{x:.1f},{y:.1f}")
    g.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    for i, x in enumerate(range(168, 380, 20)):
        h = 10 + 26 * abs(math.sin((x - 168) / 42.0))
        g.append(f'<line x1="{x}" y1="{176-h:.0f}" x2="{x}" y2="{176+h:.0f}" stroke="{BRONZE}" stroke-width="3" stroke-linecap="round" opacity=".45"/>')
    # 이어폰
    g.append(f'<path d="M96 150 q-16 16 -4 34 q10 14 24 4" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    g.append(f'<circle cx="92" cy="146" r="9" fill="{INK}" opacity=".85"/>')
    g.append(txt(40, 214, "몸은 없고", 13.5, INK2, 500))
    g.append(txt(40, 232, "목소리만 있다", 13.5, INK2, 500))
    # 수면선
    g.append(f'<line x1="40" y1="292" x2="520" y2="292" stroke="{INK}" stroke-width="2"/>')
    g.append(txt(430, 284, "보이는 것", 12.5, INK2, 500, "end"))
    g.append(txt(430, 312, "보이지 않는 몸", 12.5, RED, 500, "end"))
    # 수면 아래: 데이터센터 + 노동
    for i, x in enumerate(range(70, 260, 40)):
        g.append(f'<rect x="{x}" y="316" width="26" height="72" rx="3" fill="none" stroke="{INK2}" stroke-width="1.8" opacity=".9"/>')
        for j in range(5):
            g.append(f'<line x1="{x+5}" y1="{324+j*13}" x2="{x+21}" y2="{324+j*13}" stroke="{INK2}" stroke-width="1.2" opacity=".6"/>')
    g.append(txt(70, 408, "데이터센터 · 전력 · 물 · 광물", 12.5, INK2))
    for i, x in enumerate((330, 372, 414)):
        g.append(f'<circle cx="{x}" cy="330" r="9" fill="none" stroke="{RED}" stroke-width="1.8"/>')
        g.append(f'<path d="M{x} 339 L{x} 364 M{x-11} 348 L{x+11} 348 M{x} 364 L{x-9} 382 M{x} 364 L{x+9} 382" fill="none" stroke="{RED}" stroke-width="1.8" stroke-linecap="round"/>')
    g.append(txt(330, 408, "라벨링 · 검수 · 감정 노동", 12.5, RED))
    g.append(f'<path d="M40 292 q60 26 120 22 q90 -6 150 14 q100 20 210 -6" fill="none" stroke="{RED}" stroke-width="1.2" stroke-dasharray="5 5" opacity=".5"/>')
    return "".join(g)


STAGES = [
    ("1", "신화적 원형", "고대", "탈로스 (Talos)", ["신의 대리인", "수호자", "급소"],
     "인간을 지키기 위해 만들어졌으나,\n반드시 죽일 방법을 함께 새겨 넣은 피조물", art_talos),
    ("2", "자동 인형과 근대 기계", "18~19세기", "오토마타 (Automaton)", ["시계 장치", "모방", "경이"],
     "생명을 흉내 내는 공학의 도전,\n그리고 그 흉내 뒤에 숨은 사람", art_automata),
    ("3", "로봇의 탄생과 반란", "1920년대", "R.U.R.의 로봇", ["노동", "대량생산", "반란"],
     "'로봇'이라는 말이 태어난 자리,\n그 어원은 강제 노역이었다", art_rur),
    ("4", "질서와 법칙의 로봇", "1940~50년대", "아시모프의 로봇들", ["도덕", "3원칙", "논리"],
     "공포의 대상에서 논리적 동반자로,\n윤리를 코드로 옮기려 한 최초의 시도", art_asimov),
    ("5", "인간과 기계의 경계 모호화", "1960~80년대", "레플리칸트 · 사이보그", ["기억", "실존", "사이보그"],
     "질문이 바뀐다.\n'진짜 인간이란 무엇인가'", art_replicant),
    ("6", "무형의 지성체와 초지능", "1990년대~현재", "OS 사만다 · AI 에이전트", ["초연결", "감정 교류", "디지털 의식"],
     "몸을 벗은 지성,\n그러나 그 몸은 사라진 것이 아니라 외주되었다", art_samantha),
]


def stage_image(idx):
    num, title, era, char, keys, sub, artfn = STAGES[idx]
    W, H = 1000, 470
    g = []
    g.append(f'<rect x="0" y="0" width="{W}" height="6" fill="{BRONZE}" opacity="{1 - idx*0.13:.2f}"/>')
    g.append(f'<rect x="0" y="0" width="{W*(idx+1)//6}" height="6" fill="{TEAL}"/>')
    # 좌측 텍스트
    g.append(txt(56, 62, f"{era}", 15, INK2, 500, ls="1.5"))
    g.append(txt(56, 140, num, 82, BRONZE, 900))
    g.append(f'<line x1="58" y1="158" x2="150" y2="158" stroke="{INK}" stroke-width="3"/>')
    ttl = title
    if len(ttl) > 11:
        cut = ttl.rfind(" ", 0, 12)
        cut = cut if cut > 0 else 11
        g.append(txt(56, 204, ttl[:cut], 30, INK, 700))
        g.append(txt(56, 242, ttl[cut:].strip(), 30, INK, 700))
        ybase = 286
    else:
        g.append(txt(56, 204, ttl, 30, INK, 700))
        ybase = 248
    g.append(txt(56, ybase, char, 18, TEAL, 500))
    y = ybase + 34
    x = 56
    for k in keys:
        w = len(k) * 13 + 24
        g.append(f'<rect x="{x}" y="{y-18}" width="{w}" height="27" rx="13.5" fill="none" stroke="{LINE}" stroke-width="1.4"/>')
        g.append(txt(x + 12, y, k, 13.5, INK2, 500))
        x += w + 8
        if x > 330:
            x = 56
            y += 34
    for i, line in enumerate(sub.split("\n")):
        g.append(txt(56, y + 48 + i * 24, line, 15, INK, 400))
    g.append(f'<line x1="420" y1="46" x2="420" y2="424" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<g transform="translate(430,20)">{artfn()}</g>')
    return svg(W, H, "".join(g))


# ---------------------------------------------------------------- 표지
def cover_image():
    import math
    W, H = 1000, 620
    g = []
    g.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{PAPER}"/>')
    # 상단 아치형 궤적
    g.append(f'<path d="M70 300 Q500 120 930 300" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    icons = [("청동", BRONZE), ("태엽", BRONZE), ("노동", "#96683C"),
             ("법칙", "#6C7A63"), ("기억", TEAL), ("지성", TEAL)]
    labels = ["탈로스", "오토마타", "R.U.R.", "아시모프", "레플리칸트", "사만다"]
    eras = ["고대", "18~19C", "1920s", "1940s", "1980s", "현재"]
    for i in range(6):
        t = i / 5.0
        x = 70 + t * 860
        y = 300 - 180 * (1 - (2 * t - 1) ** 2) * 0.5
        col = icons[i][1]
        g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="{PAPER}" stroke="{col}" stroke-width="2.6"/>')
        # 내부 심볼
        if i == 0:
            g.append(f'<rect x="{x-9:.0f}" y="{y-12:.0f}" width="18" height="24" rx="3" fill="none" stroke="{col}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y+14:.0f}" r="3" fill="{RED}"/>')
        elif i == 1:
            for k in range(8):
                a = k * math.pi / 4
                g.append(f'<line x1="{x+9*math.cos(a):.1f}" y1="{y+9*math.sin(a):.1f}" x2="{x+15*math.cos(a):.1f}" y2="{y+15*math.sin(a):.1f}" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>')
            g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="none" stroke="{col}" stroke-width="2"/>')
        elif i == 2:
            for k in range(3):
                g.append(f'<rect x="{x-14+k*10:.0f}" y="{y-10:.0f}" width="7" height="20" rx="2" fill="none" stroke="{col}" stroke-width="1.8"/>')
        elif i == 3:
            for k, rr in enumerate((15, 10, 5)):
                g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="none" stroke="{col}" stroke-width="1.8"/>')
        elif i == 4:
            g.append(f'<path d="M{x-14:.0f} {y+12:.0f} q0 -26 14 -26 q14 0 14 26 z" fill="none" stroke="{col}" stroke-width="2"/>')
            g.append(f'<line x1="{x:.0f}" y1="{y-14:.0f}" x2="{x:.0f}" y2="{y+12:.0f}" stroke="{col}" stroke-width="1.4" stroke-dasharray="3 3"/>')
        else:
            for k, rr in enumerate((6, 12, 18)):
                g.append(f'<path d="M{x-2:.0f} {y-rr} a{rr} {rr} 0 0 1 0 {2*rr}" fill="none" stroke="{col}" stroke-width="1.8" opacity="{1-k*0.22:.2f}"/>')
            g.append(f'<circle cx="{x-6:.0f}" cy="{y:.0f}" r="3" fill="{col}"/>')
        g.append(txt(x, y + 54, labels[i], 15, INK, 500, "middle"))
        g.append(txt(x, y + 74, eras[i], 12.5, INK2, 400, "middle"))
    g.append(f'<line x1="70" y1="392" x2="930" y2="392" stroke="{INK}" stroke-width="1.2" opacity=".25"/>')
    g.append(txt(500, 468, "로봇 콘텐츠 진화의 계보", 52, INK, 900, "middle", "-1"))
    g.append(txt(500, 512, "신화에서 포스트휴먼까지", 26, BRONZE, 500, "middle", "2"))
    g.append(f'<line x1="392" y1="542" x2="608" y2="542" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(txt(500, 574, "청동 거인에서 형체 없는 지성까지 — 인간이 자기 자신에게 던져온 6개의 질문", 15, INK2, 400, "middle"))
    g.append(txt(500, 96, "통제  ·  협력  ·  융합", 16, TEAL, 500, "middle", "6"))
    return svg(W, H, "".join(g))


# ---------------------------------------------------------------- 지층 다이어그램
def strata_image():
    W, H = 1000, 620
    g = []
    layers = [
        ("6", "무형의 지성 · 초지능", "1990s~", TEAL, "AI 동반자 · 감정 교류 · 위임"),
        ("5", "경계의 모호함", "1960~80s", "#3A7E86", "정체성 · 기억 · 사이보그"),
        ("4", "법칙과 윤리", "1940~50s", "#6C7A63", "AI 원칙 · 가드레일 · 정렬"),
        ("3", "노동과 반란", "1920s", "#96683C", "일자리 대체 · 자동화 공포"),
        ("2", "모방과 경이", "18~19C", BRONZE, "휴머노이드 · 실감 기술"),
        ("1", "신화적 원형", "고대", "#B98A50", "자율무기 · 킬 스위치"),
    ]
    top = 96
    hgt = 68
    for i, (num, name, era, col, now) in enumerate(layers):
        y = top + i * (hgt + 6)
        g.append(f'<rect x="70" y="{y}" width="560" height="{hgt}" rx="4" fill="{col}" opacity="{0.10 + i*0.015:.3f}"/>')
        g.append(f'<rect x="70" y="{y}" width="560" height="{hgt}" rx="4" fill="none" stroke="{col}" stroke-width="1.8"/>')
        g.append(f'<rect x="70" y="{y}" width="7" height="{hgt}" rx="3" fill="{col}"/>')
        g.append(txt(96, y + 43, num, 30, col, 900))
        g.append(txt(130, y + 30, name, 19, INK, 700))
        g.append(txt(130, y + 54, era, 13.5, INK2, 400))
        g.append(f'<line x1="632" y1="{y+hgt/2}" x2="742" y2="{y+hgt/2}" stroke="{col}" stroke-width="1.4" stroke-dasharray="5 5"/>')
        g.append(f'<circle cx="746" cy="{y+hgt/2}" r="4" fill="{col}"/>')
        g.append(txt(760, y + hgt / 2 + 5, now, 14, INK2, 400))
    g.append(f'<rect x="742" y="{top-18}" width="196" height="{6*(hgt+6)+18}" rx="6" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(txt(840, top - 32, "지금 이 순간에도 작동 중", 15, INK, 700, "middle"))
    g.append(txt(500, 52, "계보는 사다리가 아니라 지층이다", 34, INK, 900, "middle", "-0.5"))
    g.append(txt(500, 80, "앞 단계는 사라지지 않는다 — 모든 층이 동시에 살아 있다", 15, INK2, 400, "middle"))
    y2 = top + 6 * (hgt + 6) + 34
    g.append(f'<line x1="70" y1="{y2}" x2="930" y2="{y2}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(txt(70, y2 + 34, "통제", 20, BRONZE, 700))
    g.append(txt(148, y2 + 34, "─────────▶", 18, LINE, 400))
    g.append(txt(316, y2 + 34, "협력", 20, "#6C7A63", 700))
    g.append(txt(394, y2 + 34, "─────────▶", 18, LINE, 400))
    g.append(txt(562, y2 + 34, "융합", 20, TEAL, 700))
    g.append(txt(646, y2 + 34, "…그리고 통제는 사라진 적이 없다", 15, RED, 500))
    return svg(W, H, "".join(g))


# ---------------------------------------------------------------- 렌더
def render(name, svg_markup, w, h):
    html = SHELL.format(fd=FONTDIR.as_uri(), w=w, h=h, paper=PAPER, body=svg_markup)
    p = BASE / f"_{name}.html"
    p.write_text(html, encoding="utf-8")
    return p, w, h


def main():
    jobs = [("00-cover", cover_image(), 1000, 620)]
    for i in range(6):
        jobs.append((f"{i+1:02d}-stage{i+1}", stage_image(i), 1000, 470))
    jobs.append(("07-strata", strata_image(), 1000, 620))

    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
        for name, markup, w, h in jobs:
            path, w, h = render(name, markup, w, h)
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            pg.goto(path.as_uri())
            pg.wait_for_timeout(500)
            pg.screenshot(path=str(OUT / f"{name}.png"))
            pg.close()
            print("rendered", name)
        b.close()


if __name__ == "__main__":
    main()
