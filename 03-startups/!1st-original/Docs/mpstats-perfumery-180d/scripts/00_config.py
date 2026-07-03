"""Конфигурация анализа парфюмерии WB (180 дней)."""
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

MPSTATS_TOKEN = os.environ.get("MPSTATS_TOKEN", "")
MPSTATS_BASE_URL = os.environ.get("MPSTATS_BASE_URL", "https://mpstats.io/api/")

if not MPSTATS_TOKEN:
    raise RuntimeError(
        "MPSTATS_TOKEN не задан. Положите его в .env (см. .env.example)"
    )

D1 = "2025-12-31"
D2 = "2026-06-29"
D_RECENT_START = "2026-05-30"
D_RECENT_END = "2026-06-29"

PERFUMERY_CATEGORIES = [
    "Красота/Парфюмерия/Женские ароматы",
    "Красота/Парфюмерия/Мужские ароматы",
    "Красота/Парфюмерия/Ароматы унисекс",
    "Красота/Парфюмерия/Детские ароматы",
    "Красота/Парфюмерия/Парфюмерные наборы",
]

# Чистые предметы парфюмерии (без дезодорантов/бытовой химии)
PERFUMERY_SUBJECTS = [
    {"id": 356, "name": "Духи"},
    {"id": 96, "name": "Туалетная вода"},
    {"id": 1952, "name": "Парфюмерная вода"},
    {"id": 5522, "name": "Селективный парфюм"},
    {"id": 8336, "name": "Пробники парфюмерные"},
    {"id": 341, "name": "Парфюмерные наборы"},
    {"id": 444, "name": "Одеколон"},
]

PRICE_SEGMENTS = [
    ("mass", 500, 2000),
    ("mid", 2000, 5000),
    ("premium", 5000, 15000),
    ("selective", 15000, 1000000),
]

SANCTIONED_GROUND_TRUTH = [
    "Dior", "Chanel", "Hermès", "Hermes", "Tom Ford", "Givenchy",
    "Yves Saint Laurent", "YSL", "Versace", "Giorgio Armani", "Armani",
    "Jean Paul Gaultier", "Lancôme", "Lancome", "Guerlain",
    "Creed", "Bvlgari", "Bulgari", "Paco Rabanne", "Thierry Mugler",
    "Carolina Herrera", "Calvin Klein", "Lacoste", "Boucheron",
    "Roberto Cavalli", "Diesel", "Narciso Rodriguez", "Viktor&Rolf",
]

DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
REPORTS_DIR = BASE_DIR / "reports"
CHARTS_DIR = BASE_DIR / "charts"

for d in [DATA_DIR, RAW_DIR, REPORTS_DIR, CHARTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)
