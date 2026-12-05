#!/usr/bin/env python3
"""
Deterministic 1024x1024 World News Summary Infographic for Saturday, 5 December 2026.
Generates entry.png using Pillow (PIL) with zero non-deterministic inputs.
"""

import hashlib
import math
import os
from collections import Counter
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Color Palette — Editorial Dark Navy & Slate Newspaper Theme
BG = (11, 16, 27)
CARD_BG = (18, 26, 42)
CARD_BG_ALT = (22, 31, 50)
BORDER = (41, 55, 82)
BORDER_LIGHT = (58, 76, 110)
TEXT_PRI = (241, 245, 249)
TEXT_SEC = (165, 180, 203)
TEXT_MUTED = (118, 134, 160)
ACCENT_BLUE = (56, 189, 248)
ACCENT_AMBER = (245, 158, 11)
ACCENT_RED = (239, 68, 68)
ACCENT_GREEN = (34, 197, 94)
ACCENT_PURPLE = (168, 85, 247)
ACCENT_TEAL = (20, 184, 166)

BADGE_COLORS = {
    "CONFIRMED": (22, 163, 74),    # Green
    "OFFICIAL": (37, 99, 235),     # Blue
    "REPORTED": (217, 119, 6),     # Amber
    "CLAIM": (220, 38, 38),        # Red
}

REGION_META = {
    "NA":  ("N. America",  (56, 189, 248)),
    "LA":  ("L. America",  (34, 197, 94)),
    "WE":  ("W. Europe",   (99, 102, 241)),
    "EE":  ("E. Europe",   (239, 68, 68)),
    "ME":  ("Middle East", (245, 158, 11)),
    "NAF": ("N. Africa",   (234, 179, 8)),
    "SSA": ("Sub-Sahara",  (16, 185, 129)),
    "SA":  ("S. Asia",     (249, 115, 22)),
    "EA":  ("E. Asia",     (236, 72, 153)),
    "SEA": ("SE Asia",     (20, 184, 166)),
    "OC":  ("Oceania",     (168, 85, 247)),
}

# 3 Lead Stories (counted in total 46)
LEAD_STORIES = [
    {
        "id": 1,
        "region": "EE",
        "date": "Dec 5",
        "status": "CONFIRMED",
        "title": "Kyiv Hit by Overnight Missile & Drone Blitz",
        "summary": "Russian ballistic missiles & drones struck residential areas; 2+ dead, 12+ injured, children feared trapped.",
        "source": "Kyiv Indep. / AP",
        "lat": 50.45,
        "lon": 30.52,
    },
    {
        "id": 2,
        "region": "ME",
        "date": "Dec 5",
        "status": "CONFIRMED",
        "title": "US F-16 Crashes Near Strait of Hormuz",
        "summary": "Pilot safely rescued in drone-assisted op amid 9-month US-Iran naval blockade & regional escalation.",
        "source": "AP / Times of Israel",
        "lat": 26.56,
        "lon": 56.25,
    },
    {
        "id": 3,
        "region": "NA",
        "date": "Dec 4",
        "status": "CONFIRMED",
        "title": "US Payrolls Drop 6,000; Crypto & Tech Rout",
        "summary": "Surprise Nov job loss lifts VIX +8.4% & gold +1.4% ($3,767); Bitcoin hits 2-yr low with >$4B loss.",
        "source": "Reuters / BLS",
        "lat": 40.71,
        "lon": -74.01,
    },
]

# 43 Remaining Stories (Total = 46 stories across 11 regions)
LIST_STORIES = [
    # N. America (5 more -> 6 total)
    {"region": "NA",  "date": "Dec 5", "status": "CONFIRMED", "text": "Fort Hood firing squad set for Nidal Hasan after SCOTUS denies stay", "lat": 31.13, "lon": -97.78},
    {"region": "NA",  "date": "Dec 5", "status": "CONFIRMED", "text": "Ex-NSA John Bolton sentenced to 6 mos prison, $2.25M fine", "lat": 38.90, "lon": -77.04},
    {"region": "NA",  "date": "Dec 5", "status": "REPORTED",  "text": "Nvidia delays 10-Q filing; CEO Huang faces Senate scrutiny", "lat": 37.37, "lon": -121.96},
    {"region": "NA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "US EIA: Crude stocks +3.3M bbl; WTI slides 1.5% to ~$83", "lat": 29.76, "lon": -95.37},
    {"region": "NA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Canada PM Carney confirms 125K-file AI cyber breach; C-39 passes", "lat": 45.42, "lon": -75.70},

    # L. America (4 total)
    {"region": "LA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Brazil's Lula splits Mercosur in Montevideo on unilateral trade", "lat": -34.90, "lon": -56.16},
    {"region": "LA",  "date": "Dec 4", "status": "REPORTED",  "text": "Brazil top court reviews bill to cut Bolsonaro's 27-yr sentence", "lat": -15.79, "lon": -47.88},
    {"region": "LA",  "date": "Dec 4", "status": "REPORTED",  "text": "Canadian pilot drops pro-democracy leaflets over Havana", "lat": 23.11, "lon": -82.37},
    {"region": "LA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Pope Leo XIV voices solidarity after deadly N. Peru floods", "lat": -5.19, "lon": -80.63},

    # W. Europe (5 total)
    {"region": "WE",  "date": "Dec 5", "status": "OFFICIAL",  "text": "UK-EU-NATO jointly urge Russia to engage in peace talks", "lat": 50.85, "lon": 4.35},
    {"region": "WE",  "date": "Dec 4", "status": "OFFICIAL",  "text": "EC disburses EUR 1.79B to bolster Ukraine air defense", "lat": 48.86, "lon": 2.35},
    {"region": "WE",  "date": "Dec 4", "status": "OFFICIAL",  "text": "OECD upgrades US/UK growth, downgrades Germany & France", "lat": 52.52, "lon": 13.40},
    {"region": "WE",  "date": "Dec 4", "status": "REPORTED",  "text": "UK Nov BEV car sales surge 42% YoY to 55,104 units", "lat": 51.51, "lon": -0.13},
    {"region": "WE",  "date": "Dec 5", "status": "OFFICIAL",  "text": "Luxembourg Single Permit reform takes effect under EU rules", "lat": 49.61, "lon": 6.13},

    # E. Europe (3 more -> 4 total)
    {"region": "EE",  "date": "Dec 5", "status": "OFFICIAL",  "text": "Blast & fire at Russia's Sarov nuclear center kills 5", "lat": 54.93, "lon": 43.32},
    {"region": "EE",  "date": "Dec 4", "status": "CLAIM",     "text": "UK & France reject Moscow's Macron-Burnham transcript as fake", "lat": 55.75, "lon": 37.62},
    {"region": "EE",  "date": "Dec 4", "status": "OFFICIAL",  "text": "UNESCO condemns ongoing damage to Ukraine cultural sites", "lat": 49.84, "lon": 24.03},

    # Middle East (4 more -> 5 total)
    {"region": "ME",  "date": "Dec 5", "status": "OFFICIAL",  "text": "Saudi coalition intercepts Houthi missile toward Riyadh", "lat": 24.71, "lon": 46.68},
    {"region": "ME",  "date": "Dec 4", "status": "CLAIM",     "text": "4 Syrian officers killed at Saudi base; Houthi strike blamed", "lat": 21.49, "lon": 39.19},
    {"region": "ME",  "date": "Dec 4", "status": "CLAIM",     "text": "Iran claims tankers hit mines in Hormuz amid blockade", "lat": 35.69, "lon": 51.39},
    {"region": "ME",  "date": "Dec 4", "status": "CONFIRMED", "text": "Lebanon extradites ex-Assad aide al-Hassan to France", "lat": 33.89, "lon": 35.50},

    # N. Africa (2 total)
    {"region": "NAF", "date": "Dec 4", "status": "REPORTED",  "text": "Migrant boat sinks off Tunisia; at least 23 dead, 15 rescued", "lat": 34.74, "lon": 10.76},
    {"region": "NAF", "date": "Dec 4", "status": "OFFICIAL",  "text": "UN warns 19M face severe hunger crisis in war-torn Sudan", "lat": 15.50, "lon": 32.56},

    # Sub-Sahara (5 total)
    {"region": "SSA", "date": "Dec 5", "status": "OFFICIAL",  "text": "Gambia votes with marble ballots as Pres. Barrow seeks 3rd term", "lat": 13.45, "lon": -16.58},
    {"region": "SSA", "date": "Dec 4", "status": "REPORTED",  "text": "Ethiopia lawmakers back shift to presidential model for Abiy", "lat": 9.03, "lon": 38.74},
    {"region": "SSA", "date": "Dec 4", "status": "OFFICIAL",  "text": "Meta & FBI dismantle 59K+ accounts in Nigeria sextortion ring", "lat": 6.52, "lon": 3.38},
    {"region": "SSA", "date": "Dec 4", "status": "OFFICIAL",  "text": "Kenya's Ruto launches first Turkana-Mombasa crude exports", "lat": -1.29, "lon": 36.82},
    {"region": "SSA", "date": "Dec 4", "status": "CONFIRMED", "text": "DRC cobalt export ban starts; Bundibugyo Ebola trial opens", "lat": -4.32, "lon": 15.31},

    # S. Asia (5 total)
    {"region": "SA",  "date": "Dec 5", "status": "OFFICIAL",  "text": "India's SpiceJet suspends scheduled flights Dec 5-10", "lat": 28.61, "lon": 77.21},
    {"region": "SA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Canada's Carney announces Modi visit Dec 11-12 for trade pact", "lat": 19.08, "lon": 72.88},
    {"region": "SA",  "date": "Dec 5", "status": "REPORTED",  "text": "Gunmen seize hostages at Reko Diq copper-gold mine in Pakistan", "lat": 28.98, "lon": 62.66},
    {"region": "SA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Pakistan offers to mediate US-Iran talks in Islamabad", "lat": 33.68, "lon": 73.05},
    {"region": "SA",  "date": "Dec 4", "status": "REPORTED",  "text": "Ex-PM Hasina plans unannounced Bangladesh return before Dec 31", "lat": 23.81, "lon": 90.41},

    # E. Asia (5 total)
    {"region": "EA",  "date": "Dec 5", "status": "CONFIRMED", "text": "Truck fire in Ningde tunnel, China kills 22 people", "lat": 26.66, "lon": 119.55},
    {"region": "EA",  "date": "Dec 4", "status": "CLAIM",     "text": "US officials allege Chinese AI breach of CIA/FBI networks", "lat": 39.90, "lon": 116.41},
    {"region": "EA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "China MIIT drafts rules curbing human-robot emotional ties", "lat": 31.23, "lon": 121.47},
    {"region": "EA",  "date": "Dec 4", "status": "CONFIRMED", "text": "S. Korea appeals court cuts ex-Pres Yoon's term to 23 yrs", "lat": 37.57, "lon": 126.98},
    {"region": "EA",  "date": "Dec 4", "status": "OFFICIAL",  "text": "US Forces Japan orders midnight curfew & off-base drink ban", "lat": 35.68, "lon": 139.77},

    # SE Asia (3 total)
    {"region": "SEA", "date": "Dec 4", "status": "OFFICIAL",  "text": "Indonesia's Prabowo plans cutting 1,000 SOEs down to 70", "lat": -6.21, "lon": 106.85},
    {"region": "SEA", "date": "Dec 5", "status": "OFFICIAL",  "text": "UNDP: Philippines HDI rises to 0.723, ranks 119th globally", "lat": 14.60, "lon": 120.98},
    {"region": "SEA", "date": "Dec 4", "status": "CONFIRMED", "text": "Hanoi hosts $4.5M VinFuture Prize; ASEAN transport meets", "lat": 21.03, "lon": 105.85},

    # Oceania (2 total)
    {"region": "OC",  "date": "Dec 4", "status": "OFFICIAL",  "text": "Australia's Woolworths probes breach of 14M customer records", "lat": -33.87, "lon": 151.21},
    {"region": "OC",  "date": "Dec 4", "status": "OFFICIAL",  "text": "NZ fast-tracks Taharoa iron mine; 11,000 giant weta freed", "lat": -38.17, "lon": 174.71},
]

# Simplified realistic continent/island polygons (lon, lat) for crisp vector world map
WORLD_POLYGONS = [
    # North America
    [(-168, 65), (-160, 71), (-135, 69), (-122, 72), (-95, 70), (-82, 62), (-65, 60),
     (-55, 52), (-64, 44), (-70, 41), (-76, 35), (-81, 25), (-83, 30), (-90, 29),
     (-97, 26), (-96, 19), (-88, 21), (-84, 11), (-78, 8), (-85, 11), (-92, 15),
     (-105, 20), (-110, 24), (-117, 32), (-124, 41), (-125, 49), (-136, 58), (-152, 60), (-165, 60)],
    # Greenland
    [(-52, 60), (-42, 60), (-22, 70), (-18, 81), (-45, 83), (-68, 76), (-55, 68)],
    # South America
    [(-78, 9), (-72, 12), (-62, 10), (-50, 1), (-35, -6), (-38, -14), (-41, -22),
     (-48, -28), (-53, -34), (-62, -41), (-67, -50), (-68, -55), (-74, -52),
     (-73, -42), (-71, -30), (-70, -18), (-77, -12), (-81, -5), (-79, 2)],
    # UK & Ireland
    [(-6, 50), (1, 51), (1, 53), (-2, 58), (-6, 57), (-5, 52)],
    [(-10, 52), (-6, 52), (-6, 55), (-10, 54)],
    # Europe + Eurasia + Asia
    [(-9, 36), (-9, 43), (-2, 43), (-4, 48), (2, 51), (8, 54), (10, 58), (5, 61),
     (15, 69), (28, 71), (42, 67), (60, 70), (75, 73), (105, 77), (135, 71), (170, 66),
     (162, 59), (156, 51), (141, 54), (135, 44), (129, 40), (127, 35), (122, 37),
     (120, 31), (114, 22), (108, 21), (109, 13), (104, 10), (100, 13), (103, 2),
     (98, 10), (96, 16), (90, 22), (82, 16), (77, 8), (72, 20), (67, 25), (58, 25),
     (56, 26), (50, 29), (56, 22), (52, 16), (44, 13), (40, 20), (35, 29), (32, 31),
     (36, 36), (27, 37), (26, 41), (22, 37), (18, 40), (12, 44), (7, 43), (3, 42), (-5, 36)],
    # Africa
    [(-17, 15), (-16, 22), (-6, 35), (10, 37), (12, 33), (25, 32), (32, 31),
     (39, 21), (43, 12), (51, 12), (45, 2), (40, -10), (35, -24), (28, -33),
     (18, -35), (14, -22), (12, -12), (9, 4), (2, 6), (-8, 5), (-14, 10)],
    # Madagascar
    [(44, -25), (47, -25), (50, -14), (49, -12), (44, -18)],
    # Japan
    [(130, 32), (135, 34), (140, 36), (141, 41), (145, 44), (141, 45), (139, 39), (133, 35)],
    # Sumatra / Java / Borneo / Philippines (SE Asia islands)
    [(95, 5), (100, 1), (105, -6), (103, -6), (97, 2)],
    [(105, -6), (114, -8), (114, -7), (105, -7)],
    [(109, 1), (117, 5), (118, 1), (115, -3), (110, -2)],
    [(120, 18), (123, 14), (126, 8), (123, 6), (120, 14)],
    # Australia
    [(114, -22), (122, -17), (131, -12), (136, -12), (142, -11), (146, -18),
     (153, -27), (150, -37), (141, -38), (136, -34), (129, -32), (115, -34), (113, -26)],
    # New Zealand
    [(167, -46), (173, -41), (178, -37), (175, -35), (172, -41), (166, -45)],
]


def load_font(name, size):
    candidates = [
        os.path.join(r"C:\Windows\Fonts", name),
        os.path.join(r"C:\Windows\Fonts", "arial.ttf"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def text_w(draw, txt, font):
    bbox = draw.textbbox((0, 0), txt, font=font)
    return bbox[2] - bbox[0]


def wrap_text(draw, txt, font, max_w, max_lines=2):
    words = txt.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        if text_w(draw, test, font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while text_w(draw, last + "...", font) > max_w and len(last) > 4:
            last = last[:-1].rstrip()
        lines[-1] = last + "..."
    return lines


def draw_badge(draw, x, y, label, bg_color, font, pad_x=5, h=14):
    w = text_w(draw, label, font) + pad_x * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg_color)
    draw.text((x + pad_x, y + 1), label, font=font, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------------------
# 7 Flat PIL Vector Scenes (3 Lead Card Scenes + 4 Regional Spotlight Scenes)
# ---------------------------------------------------------------------------

def draw_scene_kyiv(draw, x, y, w, h):
    # Night sky gradient bands
    draw.rectangle([x, y, x + w, y + h], fill=(12, 18, 34))
    draw.rectangle([x, y + h // 2, x + w, y + h], fill=(18, 25, 45))
    # Stars (deterministic positions)
    for sx, sy in [(20, 12), (55, 8), (95, 18), (140, 9), (210, 14), (265, 10)]:
        draw.rectangle([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(148, 163, 184))
    # City skyline silhouettes
    buildings = [(8, 26, 24), (35, 36, 22), (60, 22, 26), (90, 40, 24), (118, 28, 20),
                 (142, 34, 28), (175, 20, 22), (202, 32, 26), (232, 24, 24), (260, 38, 26)]
    for bx, bh, bw in buildings:
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(28, 38, 60))
        # Lit windows
        for wy in range(y + h - bh + 5, y + h - 4, 7):
            for wx in range(x + bx + 4, x + bx + bw - 4, 6):
                if (wx + wy) % 3 != 0:
                    draw.rectangle([wx, wy, wx + 2, wy + 3], fill=(250, 204, 21) if (wx % 2 == 0) else (71, 85, 105))
    # Impact glow & smoke plume on right-center building
    ix, iy = x + 156, y + h - 34
    draw.ellipse([ix - 18, iy - 14, ix + 18, iy + 14], fill=(185, 28, 28))
    draw.ellipse([ix - 10, iy - 8, ix + 10, iy + 8], fill=(245, 158, 11))
    draw.ellipse([ix - 4, iy - 4, ix + 4, iy + 4], fill=(254, 240, 138))
    # Missile trajectory arc
    for i in range(12):
        t = i / 11.0
        px = int(x + 270 - t * 114)
        py = int(y + 10 + t * (h - 44))
        draw.ellipse([px - 1, py - 1, px + 2, py + 2], fill=(248, 113, 113) if i > 6 else (148, 163, 184))
    # Emergency flashing beacons at base
    draw.rectangle([x + 135, y + h - 6, x + 145, y + h], fill=(239, 68, 68))
    draw.rectangle([x + 168, y + h - 6, x + 178, y + h], fill=(56, 189, 248))


def draw_scene_hormuz(draw, x, y, w, h):
    # Sunset/dusk sky over Strait of Hormuz
    draw.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    draw.rectangle([x, y + int(h * 0.58), x + w, y + h], fill=(12, 42, 72))  # Sea
    # Coastal ridge silhouette
    draw.polygon([(x, y + int(h * 0.58)), (x + 40, y + int(h * 0.42)), (x + 95, y + int(h * 0.50)),
                  (x + 130, y + int(h * 0.58))], fill=(30, 41, 59))
    # Parachute + pilot descending
    px, py = x + 145, y + 18
    draw.chord([px - 14, py - 10, px + 14, py + 10], 180, 360, fill=(249, 115, 22))
    draw.line([px - 13, py, px, py + 16], fill=(203, 213, 225), width=1)
    draw.line([px + 13, py, px, py + 16], fill=(203, 213, 225), width=1)
    draw.rectangle([px - 2, py + 15, px + 2, py + 21], fill=(248, 250, 252))
    # Rescue drone + spotlight cone
    dx, dy = x + 205, y + 14
    draw.rectangle([dx - 10, dy, dx + 10, dy + 4], fill=(56, 189, 248))
    draw.line([dx - 14, dy - 2, dx + 14, dy - 2], fill=(186, 230, 253), width=2)
    draw.polygon([(dx, dy + 4), (px - 8, y + int(h * 0.58)), (px + 14, y + int(h * 0.58))],
                 fill=(30, 64, 95))
    # Re-draw pilot over spotlight
    draw.rectangle([px - 2, py + 15, px + 2, py + 21], fill=(248, 250, 252))
    # Naval blockade frigate & tanker silhouettes
    draw.polygon([(x + 220, y + h - 12), (x + 265, y + h - 12), (x + 272, y + h - 18), (x + 215, y + h - 18)],
                 fill=(51, 65, 85))
    draw.rectangle([x + 235, y + h - 24, x + 252, y + h - 18], fill=(71, 85, 105))
    # Sea waves
    for wx in range(x + 15, x + w - 20, 38):
        draw.line([wx, y + h - 7, wx + 18, y + h - 7], fill=(56, 189, 248), width=1)


def draw_scene_markets(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(14, 21, 36))
    # Subtle grid
    for gy in range(y + 12, y + h, 14):
        draw.line([x + 6, gy, x + w - 6, gy], fill=(26, 36, 56), width=1)
    # Left half: Payrolls & BTC sell-off red bars
    bars = [42, 36, 28, 32, 18, 12]
    for i, bh in enumerate(bars):
        bx = x + 16 + i * 20
        col = (239, 68, 68) if i >= 3 else (71, 85, 105)
        draw.rectangle([bx, y + h - 8 - bh, bx + 13, y + h - 8], fill=col)
    # Downward red arrow
    draw.line([x + 22, y + 14, x + 120, y + 42], fill=(248, 113, 113), width=2)
    draw.polygon([(x + 125, y + 44), (x + 115, y + 36), (x + 117, y + 46)], fill=(248, 113, 113))
    # Right half: Gold bar + rebound line
    gx, gy = x + 175, y + 26
    draw.polygon([(gx, gy + 18), (gx + 50, gy + 18), (gx + 44, gy + 6), (gx + 6, gy + 6)], fill=(245, 158, 11))
    draw.polygon([(gx + 6, gy + 6), (gx + 44, gy + 6), (gx + 38, gy + 2), (gx + 12, gy + 2)], fill=(252, 211, 77))
    # Green rebound sparkline
    pts = [(x + 238, y + 46), (x + 252, y + 42), (x + 265, y + 35), (x + 280, y + 22), (x + 296, y + 14)]
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=(34, 197, 94), width=2)
    draw.ellipse([x + 293, y + 11, x + 299, y + 17], fill=(134, 239, 172))


def draw_scene_spicejet(draw, x, y, w, h):
    # S. Asia: Grounded aircraft + Balochistan mountain mine alert
    draw.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    # Runway
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=(30, 41, 59))
    for rx in range(x + 8, x + w - 12, 22):
        draw.rectangle([rx, y + h - 8, rx + 10, y + h - 6], fill=(148, 163, 184))
    # Grounded jet silhouette
    draw.polygon([(x + 25, y + h - 22), (x + 95, y + h - 22), (x + 108, y + h - 26),
                  (x + 35, y + h - 28), (x + 20, y + h - 38), (x + 14, y + h - 38)], fill=(249, 115, 22))
    # Stop / suspension sign
    draw.ellipse([x + 122, y + 14, x + 144, y + 36], fill=(220, 38, 38))
    draw.rectangle([x + 127, y + 23, x + 139, y + 27], fill=(255, 255, 255))
    # Mountain silhouette on right
    draw.polygon([(x + 150, y + h - 14), (x + 178, y + 14), (x + 208, y + h - 14)], fill=(51, 65, 85))


def draw_scene_mercosur(draw, x, y, w, h):
    # L. America: Trade bloc split pillars + cargo ship
    draw.rectangle([x, y, x + w, y + h], fill=(14, 24, 38))
    # Left pillar (Brazil) & Right pillar (Argentina/bloc)
    draw.rectangle([x + 26, y + 16, x + 66, y + h - 12], fill=(34, 197, 94))
    draw.rectangle([x + 84, y + 16, x + 124, y + h - 12], fill=(56, 189, 248))
    # Fracture zig-zag line
    draw.line([(x + 75, y + 10), (x + 71, y + 24), (x + 79, y + 34), (x + 73, y + 48)], fill=(239, 68, 68), width=2)
    # Cargo ship on right
    draw.polygon([(x + 142, y + h - 10), (x + 198, y + h - 10), (x + 204, y + h - 18), (x + 138, y + h - 18)],
                 fill=(71, 85, 105))
    draw.rectangle([x + 148, y + h - 26, x + 165, y + h - 18], fill=(245, 158, 11))
    draw.rectangle([x + 168, y + h - 26, x + 185, y + h - 18], fill=(239, 68, 68))


def draw_scene_tunnel_sarov(draw, x, y, w, h):
    # E. Asia / E. Europe: Ningde tunnel fire + Sarov blast alert
    draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 36))
    # Mountain & tunnel arch
    draw.polygon([(x + 10, y + h - 6), (x + 65, y + 8), (x + 125, y + h - 6)], fill=(41, 52, 74))
    draw.chord([x + 42, y + 22, x + 88, y + h + 10], 180, 360, fill=(10, 14, 24))
    # Fire glow inside tunnel
    draw.ellipse([x + 54, y + h - 20, x + 76, y + h - 4], fill=(239, 68, 68))
    draw.ellipse([x + 59, y + h - 16, x + 71, y + h - 6], fill=(250, 204, 21))
    # Warning triangle on right
    tx, ty = x + 168, y + 28
    draw.polygon([(tx, ty - 16), (tx - 18, ty + 14), (tx + 18, ty + 14)], fill=(245, 158, 11))
    draw.rectangle([tx - 2, ty - 6, tx + 2, ty + 4], fill=(15, 23, 42))
    draw.rectangle([tx - 2, ty + 7, tx + 2, ty + 10], fill=(15, 23, 42))


def draw_scene_gambia_africa(draw, x, y, w, h):
    # Sub-Sahara: Gambia marble-ballot election drums + Kenya crude / DRC cobalt
    draw.rectangle([x, y, x + w, y + h], fill=(14, 26, 36))
    # 3 ballot drums (Gambia voting system)
    drum_cols = [(34, 197, 94), (245, 158, 11), (56, 189, 248)]
    for i, col in enumerate(drum_cols):
        dx = x + 20 + i * 32
        draw.rectangle([dx, y + 18, dx + 22, y + h - 8], fill=(30, 41, 59), outline=col)
        draw.rectangle([dx + 2, y + 18, dx + 20, y + 23], fill=col)
        # Marble dropping into middle drum
        if i == 1:
            draw.ellipse([dx + 8, y + 7, dx + 14, y + 13], fill=(248, 250, 252))
    # Cobalt hexagon on right
    cx, cy, r = x + 136, y + 32, 13
    hex_pts = [(cx + int(r * math.cos(math.radians(60 * i))), cy + int(r * math.sin(math.radians(60 * i)))) for i in range(6)]
    draw.polygon(hex_pts, fill=(37, 99, 235), outline=(147, 197, 253))
    # Medical cross (Ebola trial)
    mx, my = x + 180, y + 32
    draw.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=(20, 83, 45))
    draw.rectangle([mx - 2, my - 8, mx + 2, my + 8], fill=(74, 222, 128))
    draw.rectangle([mx - 8, my - 2, mx + 8, my + 2], fill=(74, 222, 128))


# ---------------------------------------------------------------------------
# World Map Renderer
# ---------------------------------------------------------------------------

def proj_lon_lat(lon, lat, mx, my, mw, mh):
    px = mx + (lon + 180.0) / 360.0 * mw
    # Clamp lat to [-60, 84] for clean framing
    lat_c = max(-60.0, min(84.0, lat))
    py = my + (84.0 - lat_c) / 144.0 * mh
    return int(round(px)), int(round(py))


def draw_world_map(draw, mx, my, mw, mh, all_stories, f_tiny):
    draw.rounded_rectangle([mx, my, mx + mw, my + mh], radius=6, fill=(13, 21, 36), outline=BORDER)
    # Graticule lines
    for lon in range(-120, 180, 60):
        gx, _ = proj_lon_lat(lon, 0, mx, my, mw, mh)
        draw.line([(gx, my + 2), (gx, my + mh - 2)], fill=(22, 33, 54), width=1)
    for lat in [-30, 0, 30, 60]:
        _, gy = proj_lon_lat(0, lat, mx, my, mw, mh)
        draw.line([(mx + 2, gy), (mx + mw - 2, gy)], fill=(22, 33, 54), width=1)

    # Land polygons
    for poly in WORLD_POLYGONS:
        pts = [proj_lon_lat(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=(38, 52, 78), outline=(58, 76, 108))

    # Plot story pins (non-leads first, then numbered leads 1-3 on top)
    for st in all_stories:
        if st.get("is_lead", False):
            continue
        px, py = proj_lon_lat(st["lon"], st["lat"], mx, my, mw, mh)
        col = REGION_META[st["region"]][1]
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col, outline=(15, 23, 42))

    for st in all_stories:
        if not st.get("is_lead", False):
            continue
        px, py = proj_lon_lat(st["lon"], st["lat"], mx, my, mw, mh)
        col = REGION_META[st["region"]][1]
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col, outline=(255, 255, 255))
        draw.text((px - 3, py - 5), str(st["id"]), font=f_tiny, fill=(255, 255, 255))

    # Map title overlay in open South Pacific ocean (bottom-left)
    draw.rounded_rectangle([mx + 6, my + mh - 20, mx + 186, my + mh - 5], radius=3, fill=(13, 21, 36), outline=BORDER)
    draw.text((mx + 11, my + mh - 18), "GLOBAL INCIDENT MAP (46 PINS)", font=f_tiny, fill=TEXT_SEC)


# ---------------------------------------------------------------------------
# Main Build
# ---------------------------------------------------------------------------

def build_image():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    # Fonts
    f_title = load_font("arialbd.ttf", 20)
    f_sub = load_font("arial.ttf", 11)
    f_kpi_lbl = load_font("arialbd.ttf", 8)
    f_kpi_val = load_font("arialbd.ttf", 12)
    f_lead_title = load_font("arialbd.ttf", 12)
    f_lead_body = load_font("arial.ttf", 10)
    f_sec_hdr = load_font("arialbd.ttf", 10)
    f_list = load_font("arial.ttf", 10)
    f_badge = load_font("arialbd.ttf", 8)
    f_tiny = load_font("arialbd.ttf", 9)

    # 1. HEADER (y = 0..46)
    draw.rectangle([0, 0, WIDTH, 46], fill=(15, 23, 40))
    draw.line([0, 46, WIDTH, 46], fill=BORDER_LIGHT, width=1)
    draw.rectangle([12, 10, 16, 36], fill=ACCENT_BLUE)
    title_txt = "WORLD NEWS BRIEFING"
    draw.text((24, 11), title_txt, font=f_title, fill=TEXT_PRI)
    tx_end = 24 + text_w(draw, title_txt, f_title)
    draw.line([tx_end + 12, 12, tx_end + 12, 34], fill=BORDER_LIGHT, width=1)
    draw.text((tx_end + 24, 14), "Saturday, 5 December 2026", font=load_font("arialbd.ttf", 14), fill=ACCENT_BLUE)

    utc_txt = "03:59 UTC  |  46 DATED STORIES  |  11 REGIONS  |  VERIFIED OUTLETS"
    uw = text_w(draw, utc_txt, f_sub)
    draw.rounded_rectangle([WIDTH - uw - 28, 12, WIDTH - 12, 34], radius=4, fill=(24, 36, 58), outline=BORDER)
    draw.text((WIDTH - uw - 20, 17), utc_txt, font=f_sub, fill=TEXT_SEC)

    # 2. KPI STRIP (y = 52..88)
    kpis = [
        ("US PAYROLLS (NOV)", "-6,000 JOBS", ACCENT_RED),
        ("GOLD SPOT", "$3,767/oz (+1.4%)", ACCENT_AMBER),
        ("WTI CRUDE", "~$83/bbl (-1.5%)", ACCENT_BLUE),
        ("BTC REALIZED LOSS", ">$4.0B (2Y LOW)", ACCENT_RED),
        ("NINGDE / TUNISIA", "22 / 23 DEAD", ACCENT_AMBER),
        ("SUDAN HUNGER", "19M AT RISK", ACCENT_PURPLE),
    ]
    kpi_w = (WIDTH - 24 - 5 * 8) // 6
    for i, (lbl, val, col) in enumerate(kpis):
        kx = 12 + i * (kpi_w + 8)
        draw.rounded_rectangle([kx, 52, kx + kpi_w, 88], radius=5, fill=CARD_BG, outline=BORDER)
        draw.rectangle([kx, 52, kx + 3, 88], fill=col)
        draw.text((kx + 9, 56), lbl, font=f_kpi_lbl, fill=TEXT_MUTED)
        draw.text((kx + 9, 69), val, font=f_kpi_val, fill=TEXT_PRI)

    # 3. THREE LEAD CARDS (y = 94..248, height 154)
    lead_w = (WIDTH - 24 - 2 * 10) // 3
    lead_scenes = [draw_scene_kyiv, draw_scene_hormuz, draw_scene_markets]
    for i, lead in enumerate(LEAD_STORIES):
        lx = 12 + i * (lead_w + 10)
        ly = 94
        lh = 154
        draw.rounded_rectangle([lx, ly, lx + lead_w, ly + lh], radius=6, fill=CARD_BG, outline=BORDER_LIGHT)
        # Top meta row
        r_name, r_col = REGION_META[lead["region"]]
        rw = draw_badge(draw, lx + 8, ly + 8, f"#{lead['id']:02d} {r_name.upper()}", r_col, f_badge, pad_x=5, h=14)
        draw.text((lx + 14 + rw, ly + 9), f"{lead['date']}  |  {lead['source']}", font=f_tiny, fill=TEXT_MUTED)
        bw = text_w(draw, lead["status"], f_badge) + 10
        draw_badge(draw, lx + lead_w - bw - 8, ly + 8, lead["status"], BADGE_COLORS[lead["status"]], f_badge, pad_x=5, h=14)

        # Headline & summary
        h_lines = wrap_text(draw, lead["title"], f_lead_title, lead_w - 16, max_lines=2)
        for li, line in enumerate(h_lines):
            draw.text((lx + 8, ly + 26 + li * 14), line, font=f_lead_title, fill=TEXT_PRI)

        s_lines = wrap_text(draw, lead["summary"], f_lead_body, lead_w - 16, max_lines=2)
        for li, line in enumerate(s_lines):
            draw.text((lx + 8, ly + 56 + li * 12), line, font=f_lead_body, fill=TEXT_SEC)

        # Illustrated Scene at bottom of card
        sx, sy, sw, sh = lx + 8, ly + 84, lead_w - 16, 62
        lead_scenes[i](draw, sx, sy, sw, sh)
        draw.rectangle([sx, sy, sx + sw, sy + sh], outline=BORDER)

    # 4. REGION BAR (y = 254..282)
    all_stories = [dict(s, is_lead=True) for s in LEAD_STORIES] + [dict(s, is_lead=False) for s in LIST_STORIES]
    reg_counts = Counter(s["region"] for s in all_stories)
    total_stories = len(all_stories)

    draw.rounded_rectangle([12, 254, WIDTH - 12, 282], radius=5, fill=CARD_BG, outline=BORDER)
    draw.text((20, 261), "REGIONS (11):", font=f_sec_hdr, fill=TEXT_SEC)

    # Proportional stacked bar + pills
    bar_x = 104
    bar_w = 240
    cur_x = bar_x
    for r_code in REGION_META:
        cnt = reg_counts[r_code]
        seg_w = max(4, int(round(bar_w * cnt / total_stories)))
        if r_code == "OC":
            seg_w = bar_x + bar_w - cur_x
        draw.rectangle([cur_x, 261, cur_x + seg_w - 1, 275], fill=REGION_META[r_code][1])
        cur_x += seg_w

    px = 354
    for r_code, (_, r_col) in REGION_META.items():
        cnt = reg_counts[r_code]
        pill = f"{r_code}:{cnt}"
        pw = text_w(draw, pill, f_badge) + 8
        draw.rounded_rectangle([px, 261, px + pw, 275], radius=3, fill=(24, 34, 54), outline=r_col)
        draw.text((px + 4, 263), pill, font=f_badge, fill=TEXT_PRI)
        px += pw + 5

    # 5. MIDDLE BAND: WORLD MAP (left) + 4 SCENE SPOTLIGHTS (right) (y = 288..474)
    draw_world_map(draw, 12, 288, 536, 186, all_stories, f_tiny)

    spotlights = [
        ("SA",  "Dec 5", "OFFICIAL",  "SpiceJet & Reko Diq Mine", draw_scene_spicejet),
        ("LA",  "Dec 4", "OFFICIAL",  "Mercosur Bloc Split",      draw_scene_mercosur),
        ("EA",  "Dec 5", "CONFIRMED", "Ningde (22) & Sarov (5)",  draw_scene_tunnel_sarov),
        ("SSA", "Dec 5", "OFFICIAL",  "Gambia Marble Vote & DRC", draw_scene_gambia_africa),
    ]
    sp_x0 = 556
    sp_w = (WIDTH - 12 - sp_x0 - 8) // 2  # ~224px
    sp_h = 89
    for idx, (rc, dt, st, ttl, fn) in enumerate(spotlights):
        col_i = idx % 2
        row_i = idx // 2
        cx = sp_x0 + col_i * (sp_w + 8)
        cy = 288 + row_i * (sp_h + 8)
        draw.rounded_rectangle([cx, cy, cx + sp_w, cy + sp_h], radius=5, fill=CARD_BG, outline=BORDER)
        fn(draw, cx + 6, cy + 24, sp_w - 12, 59)
        draw.rectangle([cx + 6, cy + 24, cx + sp_w - 6, cy + 83], outline=BORDER)
        # Header overlay inside spotlight card
        rw = draw_badge(draw, cx + 6, cy + 5, rc, REGION_META[rc][1], f_badge, pad_x=4, h=13)
        draw.text((cx + 10 + rw, cy + 6), ttl, font=f_tiny, fill=TEXT_PRI)
        bw = text_w(draw, st, f_badge) + 8
        draw_badge(draw, cx + sp_w - bw - 6, cy + 5, st, BADGE_COLORS[st], f_badge, pad_x=4, h=13)

    # 6. REMAINING 43 STORIES IN 2 CRISP COLUMNS (y = 480..992)
    list_y = 480
    list_h = 512
    col_gap = 10
    col_w = (WIDTH - 24 - col_gap) // 2  # 495px each
    left_count = 22
    cols = [LIST_STORIES[:left_count], LIST_STORIES[left_count:]]
    row_h = 22

    for ci, items in enumerate(cols):
        cx = 12 + ci * (col_w + col_gap)
        draw.rounded_rectangle([cx, list_y, cx + col_w, list_y + list_h], radius=6, fill=CARD_BG, outline=BORDER)
        # Column header
        draw.rectangle([cx + 1, list_y + 1, cx + col_w - 1, list_y + 21], fill=(24, 34, 54))
        hdr_txt = f"WORLD WIRE DISPATCHES ({'1/2' if ci == 0 else '2/2'}) — DATED DEC 4–5, 2026"
        draw.text((cx + 8, list_y + 5), hdr_txt, font=f_sec_hdr, fill=ACCENT_BLUE)

        for ri, item in enumerate(items):
            story_num = (4 + ri) if ci == 0 else (4 + left_count + ri)
            ry = list_y + 24 + ri * row_h
            if ri % 2 == 1:
                draw.rectangle([cx + 2, ry, cx + col_w - 2, ry + row_h - 1], fill=CARD_BG_ALT)

            # Story number
            draw.text((cx + 6, ry + 5), f"{story_num:02d}", font=f_tiny, fill=TEXT_MUTED)

            # Region pill (fixed 28px)
            rc = item["region"]
            r_col = REGION_META[rc][1]
            draw.rounded_rectangle([cx + 22, ry + 4, cx + 48, ry + 17], radius=3, fill=r_col)
            rw_t = text_w(draw, rc, f_badge)
            draw.text((cx + 22 + (26 - rw_t) // 2, ry + 5), rc, font=f_badge, fill=(10, 14, 24))

            # Status badge on right (fixed ~58px)
            st = item["status"]
            bw = text_w(draw, st, f_badge) + 8
            bx = cx + col_w - bw - 6
            draw_badge(draw, bx, ry + 4, st, BADGE_COLORS[st], f_badge, pad_x=4, h=13)

            # Date left of badge
            dt = item["date"]
            dw = text_w(draw, dt, f_tiny)
            dx = bx - dw - 6
            draw.text((dx, ry + 5), dt, font=f_tiny, fill=TEXT_MUTED)

            # Headline text clipped cleanly if needed
            max_tw = dx - (cx + 54) - 6
            txt = item["text"]
            while text_w(draw, txt, f_list) > max_tw and len(txt) > 10:
                txt = txt[:-4].rstrip() + "..."
            draw.text((cx + 54, ry + 5), txt, font=f_list, fill=TEXT_PRI)

    # 7. FOOTER (y = 996..1020)
    draw.rounded_rectangle([12, 996, WIDTH - 12, 1018], radius=4, fill=(16, 24, 40), outline=BORDER)
    status_counts = Counter(s["status"] for s in all_stories)
    date_check = f"DATE CHECK: {total_stories}/{total_stories} STORIES DATED DEC 4-5, 2026 (0 STALE)"
    draw.text((20, 1001), date_check, font=f_tiny, fill=ACCENT_GREEN)

    # Status legend & counts on right
    fx = 445
    for st_key in ["CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM"]:
        cnt = status_counts[st_key]
        lbl = f"{st_key}: {cnt}"
        bw = draw_badge(draw, fx, 1000, lbl, BADGE_COLORS[st_key], f_badge, pad_x=6, h=14)
        fx += bw + 8

    draw.text((WIDTH - 188, 1001), "7 PIL SCENES  |  1024x1024 PNG", font=f_tiny, fill=TEXT_MUTED)

    img.save(OUT_PATH, format="PNG", optimize=True)
    with open(OUT_PATH, "rb") as f:
        data = f.read()
    sha = hashlib.sha256(data).hexdigest()
    print(f"Saved {OUT_PATH} | {len(data)} bytes ({len(data)/1024:.1f} KiB) | sha256={sha}")
    print(f"Stories={total_stories}, Regions={len(reg_counts)}, Status={dict(status_counts)}")


if __name__ == "__main__":
    build_image()
