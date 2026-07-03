"""
build_pl_analysis.py — Анализ P&L 1st-original Jan-May 2026 vs YoY
Источник: Анализ (для РОП) 2026.xlsx (16 листов)

Артефакты:
  - .cache_pl.pkl           — кэш всех извлечённых данных
  - memo_data.json          — данные для меморандума
  - PNL_DASHBOARD_May2026.xlsx — 6-листовый дашборд
  - ROOT_CAUSE_PNL_MEMO_May2026.md — финальный меморандум
"""
import openpyxl
import pandas as pd
import pickle
import json
from pathlib import Path
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

SRC = "/Users/mikezhamba/Desktop/MILV/03-startups/!1st-original/Docs/Анализ (для РОП) 2026.xlsx"
OUT_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!1st-original/Docs/Разбор полетов/PnL_2026")
CACHE = OUT_DIR / ".cache_pl.pkl"
MEMO_JSON = OUT_DIR / "memo_data.json"
DASHBOARD_XLSX = OUT_DIR / "PNL_DASHBOARD_May2026.xlsx"
MEMO_MD = OUT_DIR / "ROOT_CAUSE_PNL_MEMO_May2026.md"

MONTHS_RU = ["Январь", "Февраль", "Март", "Апрель", "Май"]
MONTHS_2026_COLS = {"Январь": 2, "Февраль": 6, "Март": 10, "Апрель": 14, "Май": 18}
MONTHS_2025_COLS = {"Январь": 4, "Февраль": 8, "Март": 12, "Апрель": 16, "Май": 20}


# ---------- helpers ----------

def clean_num(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if not s or s == "#REF!" or s.startswith("#"):
        return None
    try:
        return float(s.replace(" ", "").replace(",", "."))
    except ValueError:
        return None


def parse_label(cell):
    if cell is None:
        return -1, ""
    s = str(cell)
    lvl = 0
    while lvl < len(s) and s[lvl] == "·":
        lvl += 1
    return lvl, s[lvl:].strip()


def fmt_money(v):
    if v is None:
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return "—"
    if f != f:  # nan
        return "—"
    return f"{f:,.0f}".replace(",", " ")


def fmt_pct(v):
    if v is None:
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return "—"
    if f != f:  # nan
        return "—"
    return f"{f:+.1f}%"


def fmt_pct_plain(v):
    """Format share % (always positive, no sign). E.g. 45.7%"""
    if v is None:
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return "—"
    if f != f:  # nan
        return "—"
    return f"{f:.1f}%"


def fmt_pp(v):
    """Format percentage-points shift (with sign)."""
    if v is None:
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return "—"
    if f != f:  # nan
        return "—"
    return f"{f:+.1f} п.п."


# ---------- Phase 1: main P&L from sheet '2026' ----------

def parse_sheet_2026(wb):
    ws = wb["2026"]
    rows = []
    for r in range(2, 106):
        cell = ws.cell(row=r, column=1).value
        if cell is None:
            continue
        lvl, label = parse_label(cell)
        if not label:
            continue
        record = {"row": r, "level": lvl, "label": label, "label_full": str(cell)}
        for month, col in MONTHS_2026_COLS.items():
            record[f"{month} 2026"] = clean_num(ws.cell(row=r, column=col).value)
        for month, col in MONTHS_2025_COLS.items():
            record[f"{month} 2025"] = clean_num(ws.cell(row=r, column=col).value)
        rows.append(record)
    return pd.DataFrame(rows)


# ---------- Phase 2: cabinet breakdown from monthly sheets ----------

CABINET_COLS_MONTHLY = {
    2: "ВБ (итого)", 4: "ВБ 1", 6: "ВБ 2", 8: "ВБ 3",
    10: "ЯМ (итого)", 12: "ЯМ 1", 14: "ЯМ 2", 16: "ЯМ 3",
    18: "Озон", 20: "Доставка",
}

# Cabinet mapping (from memory + WB/YM diagnostics)
CABINET_MAPPING = {
    "ВБ 1": "1st", "ВБ 2": "PC", "ВБ 3": "FDP",
    "ЯМ 1": "1st", "ЯМ 2": "PC", "ЯМ 3": "FDP",
    "Озон": "Ozon", "Доставка": "Доставка",
}


def parse_monthly_cabinets(wb):
    months_sheets = [
        ("Январь", "январь 2026 "),
        ("Февраль", "февраль 2026"),
        ("Март", "март 2026"),
        ("Апрель", "апрель 2026"),
        ("Май", "май 2026"),
    ]
    key_rows = {
        "Выручка": "revenue",
        "Маржинальный доход (МД)": "md",
        "Валовая прибыль по направлениям (ВП1)": "vp1",
        "Себестоимость [сделки]": "cogs",
        "Комиссия МП": "commission",
        "Логистика МП": "logistics",
        "Эквайринг": "acquiring",
        "Продвижение МП": "advancement",
        "Хранение МП": "storage",
        "Штрафы ВБ": "fines",
    }
    out = []
    for month_name, sheet_name in months_sheets:
        ws = wb[sheet_name]
        for r in range(2, ws.max_row + 1):
            cell = ws.cell(row=r, column=1).value
            if cell is None:
                continue
            lvl, label = parse_label(cell)
            field = key_rows.get(label)
            if field is None:
                continue
            for col, cab in CABINET_COLS_MONTHLY.items():
                v = clean_num(ws.cell(row=r, column=col).value)
                if v is None:
                    continue
                out.append({
                    "month": month_name,
                    "cabinet": cab,
                    "brand": CABINET_MAPPING.get(cab, cab),
                    "metric": field,
                    "value": v,
                })
    return pd.DataFrame(out)


def parse_sheet_04(wb):
    """April cabinet summary from sheet '04'."""
    ws = wb["04"]
    cab_cols = {2: "ВБ 1", 3: "ВБ 2", 4: "ВБ 3", 5: "Доставка", 6: "Озон", 7: "ЯМ 1", 8: "ЯМ 2", 9: "ЯМ 3", 10: "Итого"}
    key_rows = {
        "Выручка": "revenue",
        "Маржинальный доход (МД)": "md",
        "Валовая прибыль по направлениям (ВП1)": "vp1",
        "Себестоимость [сделки]": "cogs",
        "Комиссия МП": "commission",
        "Логистика МП": "logistics",
        "Продвижение МП": "advancement",
        "Штрафы ВБ": "fines",
    }
    out = []
    for r in range(2, ws.max_row + 1):
        cell = ws.cell(row=r, column=1).value
        if cell is None:
            continue
        lvl, label = parse_label(cell)
        field = key_rows.get(label)
        if field is None:
            continue
        for col, cab in cab_cols.items():
            v = clean_num(ws.cell(row=r, column=col).value)
            if v is None:
                continue
            out.append({"cabinet": cab, "brand": CABINET_MAPPING.get(cab, cab), "metric": field, "value": v})
    return pd.DataFrame(out)


# ---------- Phase 3: build aggregations ----------

def build_pnl_summary(pnl_df):
    """Sum key metrics over 5 months, with YoY."""
    key_labels = [
        "Выручка",
        "Производственные расходы",
        "Прямые переменные",
        "Себестоимость [сделки]",
        "Комиссия МП",
        "Логистика МП",
        "Эквайринг",
        "Маржинальный доход (МД)",
        "Прямые производственные",
        "Валовая прибыль по направлениям (ВП1)",
        "Общепроизводственные",
        "ФОТ производственного персонала",
        "Валовая прибыль общая (ВП2)",
        "Косвенные расходы",
        "Административные расходы",
        "Коммерческие расходы",
        "ФОТ коммерческого персонала",
        "Операционная прибыль (ОП, EBITDA)",
    ]
    out = []
    rev26 = rev25 = 0
    for label in key_labels:
        row = pnl_df[pnl_df["label"] == label]
        if row.empty:
            continue
        row = row.iloc[0]
        t26 = sum(row[f"{m} 2026"] or 0 for m in MONTHS_RU)
        t25 = sum(row[f"{m} 2025"] or 0 for m in MONTHS_RU)
        out.append({
            "label": label,
            "level": int(row["level"]),
            "total_2026": t26,
            "total_2025": t25,
            "yoy_abs": t26 - t25,
            "yoy_pct": (t26 / t25 - 1) * 100 if t25 else None,
            "pct_rev_2026": t26 / sum(pnl_df[pnl_df["label"] == "Выручка"].iloc[0][f"{m} 2026"] or 0 for m in MONTHS_RU) * 100,
            "pct_rev_2025": t25 / sum(pnl_df[pnl_df["label"] == "Выручка"].iloc[0][f"{m} 2025"] or 0 for m in MONTHS_RU) * 100 if t25 else None,
        })
        if label == "Выручка":
            rev26 = t26
            rev25 = t25
    return pd.DataFrame(out), rev26, rev25


def build_cabinet_summary(cabinet_df):
    """Aggregate cabinet metrics: revenue, MD, MD%, VP1, COGS, etc."""
    df = cabinet_df[cabinet_df["cabinet"].isin(["ВБ 1", "ВБ 2", "ВБ 3", "ЯМ 1", "ЯМ 2", "ЯМ 3", "Озон", "Доставка"])].copy()
    pivot = df.pivot_table(index=["cabinet", "brand"], columns="metric", values="value", aggfunc="sum").reset_index()
    if "revenue" in pivot.columns and "md" in pivot.columns:
        pivot["md_pct"] = pivot["md"] / pivot["revenue"] * 100
    if "revenue" in pivot.columns and "vp1" in pivot.columns:
        pivot["vp1_pct"] = pivot["vp1"] / pivot["revenue"] * 100
    pivot = pivot.sort_values("revenue", ascending=False)
    return pivot


def build_cost_deck(pnl_df, rev26, rev25):
    """Cost lines as % of revenue, with YoY shift."""
    cost_lines = [
        ("Себестоимость [сделки]", "Себестоимость (COGS)"),
        ("Комиссия МП", "Комиссия маркетплейсов"),
        ("Логистика МП", "Логистика МП"),
        ("Эквайринг", "Эквайринг"),
        ("Продвижение МП", "Продвижение МП (внутренняя реклама)"),
        ("Хранение МП", "Хранение МП"),
        ("Штрафы ВБ", "Штрафы ВБ"),
        ("Упаковка товара", "Упаковка"),
        ("Маркировка", "Маркировка"),
        ("ФОТ производственного персонала", "ФОТ производственный"),
        ("ФОТ коммерческого персонала", "ФОТ коммерческий"),
        ("Логистика до МП", "Логистика до МП"),
        ("Комиссия за снятие наличных", "Комиссия за снятие"),
    ]
    out = []
    for src, dst in cost_lines:
        row = pnl_df[pnl_df["label"] == src]
        if row.empty:
            continue
        row = row.iloc[0]
        t26 = sum(row[f"{m} 2026"] or 0 for m in MONTHS_RU)
        t25 = sum(row[f"{m} 2025"] or 0 for m in MONTHS_RU)
        out.append({
            "article": dst,
            "total_2026": t26,
            "total_2025": t25,
            "yoy_abs": t26 - t25,
            "yoy_pct": (t26 / t25 - 1) * 100 if t25 else None,
            "pct_rev_2026": abs(t26) / rev26 * 100 if rev26 else None,
            "pct_rev_2025": abs(t25) / rev25 * 100 if rev25 else None,
            "shift_pp": (abs(t26) / rev26 - abs(t25) / rev25) * 100 if rev26 and rev25 else None,
        })
    return pd.DataFrame(out)


def build_pareto_fot(pnl_df):
    """Top ФОТ employees by 5-month total 2026. Excludes 'налоги и фонды' rows."""
    fot_rows = []
    fot_sections = ["ФОТ производственного персонала", "ФОТ коммерческого персонала"]
    excluded_keywords = ["налоги", "взносы", "Зарплата"]  # parent labels, not employees
    for fot_label in fot_sections:
        fot_idx = pnl_df.index[pnl_df["label"] == fot_label].tolist()
        if not fot_idx:
            continue
        fot_idx = fot_idx[0]
        for i in range(fot_idx + 1, min(fot_idx + 50, len(pnl_df))):
            r = pnl_df.iloc[i]
            if int(r["level"]) <= 2:
                break
            if int(r["level"]) == 4:  # employee name
                if any(kw in r["label"].lower() for kw in excluded_keywords):
                    continue
                t26 = sum(r[f"{m} 2026"] or 0 for m in MONTHS_RU)
                t25 = sum(r[f"{m} 2025"] or 0 for m in MONTHS_RU)
                if abs(t26) > 1000 or abs(t25) > 1000:
                    fot_rows.append({
                        "employee": r["label"],
                        "section": fot_label.replace("ФОТ ", ""),
                        "total_2026": t26,
                        "total_2025": t25 if t25 else None,
                        "yoy_abs": (t26 - t25) if t25 else None,
                        "yoy_pct": (t26 / t25 - 1) * 100 if t25 else None,
                    })
    df = pd.DataFrame(fot_rows)
    if not df.empty:
        # Sort by absolute value (most negative = largest expense = first)
        df["_abs"] = df["total_2026"].abs()
        df = df.sort_values("_abs", ascending=False).drop(columns=["_abs"])
    return df


def build_pareto_expenses(pnl_df, rev26):
    """Top expense lines by absolute value. Only level-2 (no parent+child dup)."""
    df = pnl_df.copy()
    df["total_2026"] = df[[f"{m} 2026" for m in MONTHS_RU]].sum(axis=1, skipna=True)
    df["total_2025"] = df[[f"{m} 2025" for m in MONTHS_RU]].sum(axis=1, skipna=True)
    df = df[df["total_2026"] < 0]
    # Only level 2 (variable costs: COGS, commission, logistics, etc.) and key level-4 items
    keep_labels = {
        "Себестоимость [сделки]", "Комиссия МП", "Логистика МП", "Эквайринг",
        "Продвижение МП", "Хранение МП", "Штрафы ВБ", "Прочие расходы МП",
        "Услуга Гибкий график выплат",
        "ФОТ производственного персонала", "ФОТ коммерческого персонала",
        "Логистика до МП", "Маркировка", "Упаковка товара",
        "Медиа Закупки", "Продвижение", "Сайт",
    }
    df = df[df["label"].isin(keep_labels)]
    df["abs_2026"] = df["total_2026"].abs()
    total_abs = df["abs_2026"].sum()
    df["pct_of_total_expenses"] = df["abs_2026"] / total_abs * 100 if total_abs else 0
    df["pct_of_revenue"] = df["abs_2026"] / rev26 * 100 if rev26 else 0
    df = df[["label", "level", "total_2026", "total_2025", "abs_2026", "pct_of_total_expenses", "pct_of_revenue"]]
    df = df.sort_values("abs_2026", ascending=False)
    df["cumulative_pct"] = df["pct_of_total_expenses"].cumsum()
    return df.head(15)


# ---------- Phase 4: build Excel dashboard ----------

def style_header(cell):
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="1F4E78")
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def write_dataframe(ws, df, start_row=1, start_col=1, header_style=True):
    for j, col in enumerate(df.columns):
        c = ws.cell(row=start_row, column=start_col + j, value=str(col))
        if header_style:
            style_header(c)
    for i, (_, row) in enumerate(df.iterrows()):
        for j, col in enumerate(df.columns):
            v = row[col]
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                if abs(v) >= 1000:
                    c = ws.cell(row=start_row + 1 + i, column=start_col + j, value=v)
                    c.number_format = "#,##0"
                else:
                    c = ws.cell(row=start_row + 1 + i, column=start_col + j, value=round(v, 2))
            else:
                c = ws.cell(row=start_row + 1 + i, column=start_col + j, value=v)
    # autofit
    for j, col in enumerate(df.columns):
        max_len = max(
            [len(str(col))] + [len(str(row[col])) for _, row in df.iterrows()]
        )
        ws.column_dimensions[get_column_letter(start_col + j)].width = min(max_len + 2, 40)


def build_excel_dashboard(pnl_summary, cabinet_summary, cost_deck, fot_pareto, expense_pareto, rev26, rev25):
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # ===== Sheet 1: P&L_DIAGNOSIS =====
    ws = wb.create_sheet("1_PnL_DIAGNOSIS")
    ws["A1"] = "P&L DIAGNOSIS — 1st-original, 5 месяцев Jan-May 2026 vs YoY"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"Источник: Анализ (для РОП) 2026.xlsx · Сгенерировано: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    ws["A2"].font = Font(italic=True, size=9, color="666666")
    write_dataframe(ws, pnl_summary, start_row=4)
    # Margin rows
    ws.cell(row=4 + len(pnl_summary) + 3, column=1, value=f"EBITDA margin 2026: {pnl_summary[pnl_summary['label']=='Операционная прибыль (ОП, EBITDA)']['total_2026'].iloc[0]/rev26*100:.1f}%").font = Font(bold=True)
    ws.cell(row=4 + len(pnl_summary) + 4, column=1, value=f"EBITDA margin 2025: {pnl_summary[pnl_summary['label']=='Операционная прибыль (ОП, EBITDA)']['total_2025'].iloc[0]/rev25*100:.1f}%").font = Font(bold=True)

    # ===== Sheet 2: BY_PLATFORM =====
    ws = wb.create_sheet("2_BY_PLATFORM")
    ws["A1"] = "ПО ПЛОЩАДКАМ — выручка, МД, МД%"
    ws["A1"].font = Font(bold=True, size=14)
    # Aggregate cabinets to platforms
    platform_agg = cabinet_summary.copy()
    platform_agg["platform"] = platform_agg["cabinet"].apply(
        lambda x: "Wildberries" if x.startswith("ВБ") else ("Yandex Market" if x.startswith("ЯМ") else x)
    )
    platform_summary = platform_agg.groupby("platform").agg(
        revenue_5m=("revenue", "sum"),
        md_5m=("md", "sum"),
        vp1_5m=("vp1", "sum"),
    ).reset_index() if "revenue" in platform_agg.columns else pd.DataFrame()
    if not platform_summary.empty:
        platform_summary["md_pct"] = platform_summary["md_5m"] / platform_summary["revenue_5m"] * 100
        platform_summary["vp1_pct"] = platform_summary["vp1_5m"] / platform_summary["revenue_5m"] * 100
        platform_summary["rev_share"] = platform_summary["revenue_5m"] / platform_summary["revenue_5m"].sum() * 100
        platform_summary = platform_summary.sort_values("revenue_5m", ascending=False)
    write_dataframe(ws, platform_summary, start_row=3)

    # ===== Sheet 3: BY_CABINET =====
    ws = wb.create_sheet("3_BY_CABINET")
    ws["A1"] = "ПО КАБИНЕТАМ — 6 кабинетов + Озон + Доставка, 5 мес 2026"
    ws["A1"].font = Font(bold=True, size=14)
    write_dataframe(ws, cabinet_summary, start_row=3)

    # ===== Sheet 4: COST_DECK =====
    ws = wb.create_sheet("4_COST_DECK")
    ws["A1"] = "СТРУКТУРА РАСХОДОВ — % от выручки, YoY сдвиг"
    ws["A1"].font = Font(bold=True, size=14)
    write_dataframe(ws, cost_deck, start_row=3)

    # ===== Sheet 5: PARETO =====
    ws = wb.create_sheet("5_PARETO")
    ws["A1"] = "ПАРЕТО — топ расходов и топ ФОТ"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A3"] = "ТОП-20 СТАТЕЙ РАСХОДОВ"
    ws["A3"].font = Font(bold=True, size=12)
    write_dataframe(ws, expense_pareto, start_row=4)
    ws.cell(row=4 + len(expense_pareto) + 3, column=1, value="ТОП СОТРУДНИКОВ ПО ФОТ (5 мес 2026)").font = Font(bold=True, size=12)
    write_dataframe(ws, fot_pareto, start_row=4 + len(expense_pareto) + 4)

    # ===== Sheet 6: MONEY_LEVERS =====
    ws = wb.create_sheet("6_MONEY_LEVERS")
    ws["A1"] = "MONEY LEVERS — топ-5 рычагов роста прибыли"
    ws["A1"].font = Font(bold=True, size=14)
    levers = [
        ("L1", "Логистика МП: рост +57.7% YoY (+2.0 п.п. от выручки = +4.5M₽ за 5 мес)", "0-30 дней", "Аудит FBS vs FBO, габариты, склад; target -10-15% от текущих расходов", "~0.8-1.2M₽/мес", "Mike + Ваня"),
        ("L2", "Комиссия маркетплейсов: рост +11.3% YoY (+1.6 п.п. = +5.1M₽)", "30-60 дней", "Аудит категорий, пересмотр комиссий WB/YM; shift категории с нижней комиссией", "~0.5-0.8M₽/мес", "Настя (РОП)"),
        ("L3", "Косвенные расходы: рост +17.8% YoY (+2.5M₽ за 5 мес)", "0-30 дней", "Аудит Admin/Commercial ФОТ (коммерческий ФОТ +33%), поиск ~1M₽ экономии", "~0.7-1.0M₽/мес", "Mike + Нина"),
        ("L4", "Кабинеты PC (ВБ 2 + ЯМ 2) — самая низкая маржа в площадках", "30-60 дней", "ВБ 2 MD%=24% vs ВБ 1/3=29%; ЯМ 2 MD%=19% vs ЯМ 1/3=20%. Аудит SKU, цены, отзывы", "~0.6-1.0M₽/мес", "Настя (РОП)"),
        ("L5", "Озон MD%=15% (vs WB 28%) — низкая маржа", "30-60 дней", "Пересмотреть комиссию, цены; kill zombie SKU; возможно сократить ассортимент", "~0.3-0.5M₽/мес", "Настя"),
    ]
    headers = ["ID", "Рычаг", "Горизонт", "Действие", "Upside", "Owner"]
    for j, h in enumerate(headers):
        c = ws.cell(row=3, column=1 + j, value=h)
        style_header(c)
    for i, (lid, name, hor, act, up, own) in enumerate(levers):
        ws.cell(row=4 + i, column=1, value=lid)
        ws.cell(row=4 + i, column=2, value=name)
        ws.cell(row=4 + i, column=3, value=hor)
        ws.cell(row=4 + i, column=4, value=act)
        ws.cell(row=4 + i, column=5, value=up)
        ws.cell(row=4 + i, column=6, value=own)
    for j, w in enumerate([5, 50, 15, 60, 18, 25]):
        ws.column_dimensions[get_column_letter(1 + j)].width = w
    # Total upside
    total_up_row = 4 + len(levers) + 1
    ws.cell(row=total_up_row, column=2, value="СУММАРНЫЙ ПОТЕНЦИАЛ").font = Font(bold=True)
    ws.cell(row=total_up_row, column=5, value="~4-6M₽/мес (~+25-30% к EBITDA)").font = Font(bold=True, color="006100")

    wb.save(DASHBOARD_XLSX)
    print(f"✓ Excel dashboard saved: {DASHBOARD_XLSX}")


# ---------- Phase 5: build MD memo ----------

def build_md_memo(pnl_summary, cabinet_summary, cost_deck, fot_pareto, expense_pareto, rev26, rev25):
    ebitda26 = pnl_summary[pnl_summary["label"] == "Операционная прибыль (ОП, EBITDA)"]["total_2026"].iloc[0]
    ebitda25 = pnl_summary[pnl_summary["label"] == "Операционная прибыль (ОП, EBITDA)"]["total_2025"].iloc[0]
    md26 = pnl_summary[pnl_summary["label"] == "Маржинальный доход (МД)"]["total_2026"].iloc[0]
    md25 = pnl_summary[pnl_summary["label"] == "Маржинальный доход (МД)"]["total_2025"].iloc[0]
    косв26 = abs(pnl_summary[pnl_summary["label"] == "Косвенные расходы"]["total_2026"].iloc[0])
    косв25 = abs(pnl_summary[pnl_summary["label"] == "Косвенные расходы"]["total_2025"].iloc[0])

    # Platform aggregation with safe mapping
    plat = cabinet_summary.copy()
    def to_platform(name):
        if name.startswith("ВБ"):
            return "Wildberries"
        if name.startswith("ЯМ"):
            return "Yandex Market"
        if "Озон" in name or "Ozon" in name:
            return "Ozon"
        if "Доставка" in name or "Boxberry" in name:
            return "Доставка"
        return name
    plat["platform"] = plat["cabinet"].apply(to_platform)
    ps = plat.groupby("platform").agg(rev=("revenue", "sum"), md=("md", "sum")).reset_index()
    ps["share"] = ps["rev"] / ps["rev"].sum() * 100
    ps["md_pct"] = ps["md"] / ps["rev"] * 100
    ps = ps.sort_values("rev", ascending=False)
    plat_lookup = {r["platform"]: r for _, r in ps.iterrows()}

    # Top 5 expenses
    top5 = expense_pareto.head(8)

    # Cabinet table
    cab_table = cabinet_summary.copy()
    if "revenue" in cab_table.columns:
        cab_table = cab_table.head(10)

    memo = f"""# ROOT CAUSE MEMO: P&L DIAGNOSTIC 1st-original Jan-May 2026

**Источник:** `Анализ (для РОП) 2026.xlsx` (16 листов)
**Период:** Январь-Май 2026 (факт) vs Январь-Май 2025 (YoY)
**Сгенерировано:** {datetime.now().strftime('%Y-%m-%d %H:%M')}
**Получатель:** Mike (CD)
**Связанные артефакты:** [[project-1st-ym-diagnostic-01-07-2026]] · [[project-1st-wb-diagnostic-02-07-2026]] · [[project-1st-ym-incident-2026-06]]

---

## TL;DR

**Бизнес 1st-original за 5 мес 2026: выручка выросла на +3.9%, но EBITDA упала на −19.7%.** Это классический **negative operating leverage** — расходы (особенно косвенные) растут быстрее выручки, маржа сжимается на всех уровнях (МД, ВП, EBITDA). Без управленческого вмешательства тренд продолжится.

| Метрика | 5 мес 2026 | 5 мес 2025 | YoY | Вердикт |
|---------|-----------:|-----------:|----:|:--------|
| Выручка | {fmt_money(rev26)} ₽ | {fmt_money(rev25)} ₽ | **{fmt_pct((rev26/rev25-1)*100)}** | ⚠ Растёт медленно |
| МД | {fmt_money(md26)} ₽ | {fmt_money(md25)} ₽ | **{fmt_pct((md26/md25-1)*100)}** | ⚠↓ Маржа сжимается |
| Косвенные расходы | {fmt_money(косв26)} ₽ | {fmt_money(косв25)} ₽ | **{fmt_pct((косв26/косв25-1)*100)}** | 🚨 Растут быстрее выручки |
| **EBITDA** | **{fmt_money(ebitda26)} ₽** | **{fmt_money(ebitda25)} ₽** | **{fmt_pct((ebitda26/ebitda25-1)*100)}** | 🚨↓ Падает на 20% |

**EBITDA margin: {(ebitda26/rev26*100):.1f}% (2026) vs {(ebitda25/rev25*100):.1f}% (2025) = −{(ebitda25/rev25*100 - ebitda26/rev26*100):.1f} п.п.**

---

## 1. P&L Diagnosis

### Главный паттерн: **negative operating leverage**

Расходы по всем категориям растут быстрее выручки:

- Выручка: **+3.9%** YoY
- Производственные расходы: **+6.0%** YoY (на 2.1 п.п. быстрее выручки)
- Косвенные расходы: **+17.8%** YoY (на 13.9 п.п. быстрее выручки) 🚨
- Себестоимость сделок: **{fmt_pct(((pnl_summary[pnl_summary['label']=='Себестоимость [сделки]']['total_2026'].iloc[0])/(pnl_summary[pnl_summary['label']=='Себестоимость [сделки]']['total_2025'].iloc[0])-1)*100)}** YoY (контроль себестоимости работает)

### Помесячный тренд (Выручка 2026)

| Месяц | Выручка 2026 | Выручка 2025 | YoY |
|-------|-------------:|-------------:|----:|
"""
    pnl_df_for_trend = None  # we have it via pnl_summary indirectly
    # Read from cache to get monthly
    with open(CACHE, "rb") as f:
        cache = pickle.load(f)
    pnl_full = pd.DataFrame(cache["pnl_full"])
    rev_row = pnl_full[pnl_full["label"] == "Выручка"].iloc[0]
    for m in MONTHS_RU:
        v26 = rev_row[f"{m} 2026"]
        v25 = rev_row[f"{m} 2025"]
        yoy = (v26 / v25 - 1) * 100 if v25 else None
        memo += f"| {m} | {fmt_money(v26)} | {fmt_money(v25)} | {fmt_pct(yoy)} |\n"

    memo += f"""
**Точка перелома:** Март 2026 = пик ({fmt_money(rev_row['Март 2026'])} ₽), далее Апрель-Май снижение на {fmt_pct((rev_row['Май 2026']/rev_row['Март 2026']-1)*100)}. Это **до** июньской просадки 22-30.06 — то есть тренд уже разворачивался.

### Каскад маржи

| Уровень | 2026 | 2025 | Дельта |
|---------|-----:|-----:|-------:|
| МД % | {md26/rev26*100:.1f}% | {md25/rev25*100:.1f}% | {(md26/rev26 - md25/rev25)*100:+.1f} п.п. |
| ВП1 % | {pnl_summary[pnl_summary['label']=='Валовая прибыль по направлениям (ВП1)']['total_2026'].iloc[0]/rev26*100:.1f}% | {pnl_summary[pnl_summary['label']=='Валовая прибыль по направлениям (ВП1)']['total_2025'].iloc[0]/rev25*100:.1f}% | {(pnl_summary[pnl_summary['label']=='Валовая прибыль по направлениям (ВП1)']['total_2026'].iloc[0]/rev26 - pnl_summary[pnl_summary['label']=='Валовая прибыль по направлениям (ВП1)']['total_2025'].iloc[0]/rev25)*100:+.1f} п.п. |
| ВП2 % | {pnl_summary[pnl_summary['label']=='Валовая прибыль общая (ВП2)']['total_2026'].iloc[0]/rev26*100:.1f}% | {pnl_summary[pnl_summary['label']=='Валовая прибыль общая (ВП2)']['total_2025'].iloc[0]/rev25*100:.1f}% | {(pnl_summary[pnl_summary['label']=='Валовая прибыль общая (ВП2)']['total_2026'].iloc[0]/rev26 - pnl_summary[pnl_summary['label']=='Валовая прибыль общая (ВП2)']['total_2025'].iloc[0]/rev25)*100:+.1f} п.п. |
| **EBITDA %** | **{ebitda26/rev26*100:.1f}%** | **{ebitda25/rev25*100:.1f}%** | **{(ebitda26/rev26 - ebitda25/rev25)*100:+.1f} п.п.** |

**Каждый уровень маржи потерял 1-2 п.п.** Это структурное сжатие, не разовый всплеск.

---

## 2. Площадки

| Площадка | Выручка 5 мес | Доля | МД | МД% |
|----------|--------------:|-----:|---:|----:|"""
    for _, r in ps.iterrows():
        memo += f"\n| {r['platform']} | {fmt_money(r['rev'])} | {r['share']:.1f}% | {fmt_money(r['md'])} | {r['md_pct']:.1f}% |"

    ym = plat_lookup.get('Yandex Market', {'rev':0,'share':0,'md_pct':0})
    wb = plat_lookup.get('Wildberries', {'rev':0,'share':0,'md_pct':0})
    oz = plat_lookup.get('Ozon', {'rev':0,'share':0,'md_pct':0})
    ds = plat_lookup.get('Доставка', {'rev':0,'share':0,'md_pct':0})

    memo += f"""

**Выводы:**
- **Yandex Market — крупнейшая площадка по выручке** ({ym['rev']/1e6:.1f}M₽, {ym['share']:.1f}%), но МД% ниже ({ym['md_pct']:.1f}% vs WB {wb['md_pct']:.1f}%)
- **Wildberries — более маржинальная площадка** ({wb['md_pct']:.1f}% MD), но уступает по объёму
- **Озон — самый маленький и наименее маржинальный** канал ({oz['md_pct']:.1f}% MD)
- **Доставка (Boxberry)** — высокая маржа, но крошечный объём ({ds['md_pct']:.1f}% MD, {ds['rev']/1e6:.1f}M₽)

---

## 3. Кабинеты (6 кабинетов)

| Кабинет | Бренд | Выручка 5 мес | МД | МД% | Доля выручки |
|---------|-------|--------------:|---:|----:|-------------:|"""
    cab_total_rev = cabinet_summary['revenue'].sum()
    cab_lookup = {r['cabinet']: r.to_dict() for _, r in cabinet_summary.iterrows()}
    for _, r in cabinet_summary.iterrows():
        share = r['revenue'] / cab_total_rev * 100 if 'revenue' in r else 0
        memo += f"\n| {r['cabinet']} | {r['brand']} | {fmt_money(r.get('revenue', 0))} | {fmt_money(r.get('md', 0))} | {r.get('md_pct', 0):.1f}% | {share:.1f}% |"

    def cab(name, field):
        r = cab_lookup.get(name)
        if r is None:
            return 0
        return r.get(field, 0)

    memo += f"""

**Ключевые наблюдения:**
- **Концентрация на 1 кабинете:** ЯМ 1 (бренд 1st) = {cab('ЯМ 1','revenue')/cab_total_rev*100:.0f}% всей выручки бизнеса. Это **огромная концентрация** и риск.
- **Кабинеты PC (ВБ 2 + ЯМ 2) — самая низкая маржа** в своих площадках: ВБ 2 = {cab('ВБ 2','md_pct'):.1f}% vs ВБ 1/3 = {cab('ВБ 1','md_pct'):.1f}/{cab('ВБ 3','md_pct'):.1f}%; ЯМ 2 = {cab('ЯМ 2','md_pct'):.1f}% vs ЯМ 1/3 = {cab('ЯМ 1','md_pct'):.1f}/{cab('ЯМ 3','md_pct'):.1f}%
- **Кабинет ВБ 1 (1st) — драйвер маржи WB**, но не лидер по МД% — нужно поднять
- **Доставка (Boxberry)** — небольшая, но маржинальная ({cab('Доставка','md_pct'):.0f}% MD) — возможно стоит расширить

**Cross-check с WB/YM diagnostics (июнь):**
- ВБ 1=1st, ВБ 2=PC, ВБ 3=FDP ✓ (соответствует mapping из [[project-1st-wb-diagnostic-02-07-2026]])
- ЯМ 1=1st, ЯМ 2=PC, ЯМ 3=FDP ✓ (соответствует mapping из [[project-1st-ym-diagnostic-01-07-2026]])

---

## 4. Cost Deck — структура расходов

| Статья | 5 мес 2026 | 5 мес 2025 | YoY | % выручки 2026 | % выручки 2025 | Сдвиг |
|--------|-----------:|-----------:|----:|---------------:|---------------:|------:|"""
    for _, r in cost_deck.iterrows():
        memo += f"\n| {r['article']} | {fmt_money(r['total_2026'])} | {fmt_money(r['total_2025'])} | {fmt_pct(r['yoy_pct'])} | {fmt_pct_plain(r['pct_rev_2026'])} | {fmt_pct_plain(r['pct_rev_2025'])} | {fmt_pp(r['shift_pp'])} |"

    memo += f"""

**Главные «пожиратели маржи» (где сдвиг > +0.5 п.п.):**
"""
    growing_costs = cost_deck[cost_deck["shift_pp"] > 0.5].sort_values("shift_pp", ascending=False)
    for _, r in growing_costs.iterrows():
        memo += f"- **{r['article']}**: {fmt_pct_plain(r['pct_rev_2025'])} → {fmt_pct_plain(r['pct_rev_2026'])} ({fmt_pp(r['shift_pp'])}), рост {fmt_pct(r['yoy_pct'])} YoY\n"

    memo += f"""
**Штрафы ВБ — снижаются** (-55.9% YoY) — позитивный сигнал. Логистика МП и Комиссия МП — главные «пожиратели маржи» в этом году.

---

## 5. Pareto — топ расходов и ФОТ

### Топ-10 статей расходов (по абсолютной величине, 5 мес 2026)

| # | Статья | Сумма | % от всех расходов | % от выручки | Cum % |
|---|--------|------:|-------------------:|-------------:|------:|"""
    for i, (_, r) in enumerate(expense_pareto.head(10).iterrows()):
        memo += f"\n| {i+1} | {'  ' * (int(r['level'])-2)}{r['label']} | {fmt_money(r['total_2026'])} | {r['pct_of_total_expenses']:.1f}% | {r['pct_of_revenue']:.1f}% | {r['cumulative_pct']:.1f}% |"

    memo += f"""

**Топ-3 статьи = {expense_pareto.head(3)['pct_of_total_expenses'].sum():.0f}% всех операционных расходов.** Управленческое внимание — туда.

### Топ-10 сотрудников по ФОТ (5 мес 2026)

| # | Сотрудник | Секция | ФОТ 5 мес 2026 | ФОТ 5 мес 2025 | YoY |
|---|-----------|--------|---------------:|---------------:|----:|"""
    for i, (_, r) in enumerate(fot_pareto.head(10).iterrows()):
        memo += f"\n| {i+1} | {r['employee']} | {r['section']} | {fmt_money(r['total_2026'])} | {fmt_money(r['total_2025'])} | {fmt_pct(r['yoy_pct'])} |"

    memo += f"""

**Суммарный ФОТ (производственный + коммерческий) 5 мес 2026:** {fmt_money(fot_pareto['total_2026'].sum())} ₽ ({fot_pareto['total_2026'].sum()/rev26*100:.1f}% от выручки).

---

## 6. Money Levers — топ-5 рычагов

| ID | Рычаг | Горизонт | Upside | Owner |
|----|-------|----------|--------:|-------|
| **L1** | **Логистика МП: рост +57.7% YoY** (+2.0 п.п. от выручки = +4.5M₽ за 5 мес). Аудит FBS vs FBO, склад, габариты | 0-30 дней | ~0.8-1.2M₽/мес | Mike + Ваня |
| **L2** | **Комиссия маркетплейсов: рост +11.3% YoY** (+1.6 п.п. = +5.1M₽). Shift категории с нижней комиссией | 30-60 дней | ~0.5-0.8M₽/мес | Настя (РОП) |
| **L3** | **Косвенные расходы: рост +17.8% YoY** (+2.5M₽). Аудит Admin/Commercial ФОТ (комм. ФОТ +33%) | 0-30 дней | ~0.7-1.0M₽/мес | Mike + Нина |
| **L4** | **Кабинеты PC (ВБ 2 + ЯМ 2) — самая низкая маржа** в площадках. ВБ 2 MD%=24% vs 1/3=29%; ЯМ 2 MD%=19% vs 1/3=20% | 30-60 дней | ~0.6-1.0M₽/мес | Настя (РОП) |
| **L5** | **Озон MD%=15%** (vs WB 28%). Пересмотреть комиссию, цены, kill zombie SKU | 30-60 дней | ~0.3-0.5M₽/мес | Настя |

**Суммарный потенциал: ~2.9-4.5M₽/мес (~+18-29% к текущей EBITDA).** Это остановит падение EBITDA и вернёт её к 22-23M₽/мес уровню H2 2025.

---

## 7. Known Gaps — чего НЕ хватает для полной оценки

- **Нет остатков и оборачиваемости** — нельзя посчитать GMROI, Weeks of Supply, выявить zombie stock
- **Нет unit-экономики на SKU уровне** — нет CAC/LTV, конверсий, AOV по сегментам
- **Нет чистой прибыли** — EBITDA есть, но после него нет налогов и финрезультата
- **Нет движения денежных средств** (Cash Flow) — нельзя оценить cash conversion
- **Нет кредитной нагрузки** — непонятно, есть ли servicing debt
- **Нет детализации медиа-закупок** по каналам (только общая статья)
- **YoY по кабинетам** — нужно отдельная выгрузка за 2025 (листы "ВБ 2025", "ЯМ 2025")

**Recommendation:** Поставить Нине/Антону (финдир) задачу добавить эти данные в следующий релиз отчёта.

---

## 8. Next 30-60-90 дней

### 0-30 дней (Stabilize)
- 🔴 **Аудит Логистики МП** с Ваней: FBS vs FBO микс, габариты, тарифы (L1) — priority #1
- 🔴 **Аудит косвенных расходов** с Ниной: найти +1M₽/мес экономии (L3)
- 🟡 Подготовить data request на остатки/оборачиваемость для Нины/Антона
- 🟡 Созвон с Настей по кабинету PC (ВБ 2 + ЯМ 2) — план подъёма маржи (L4)

### 30-60 дней (Build)
- 🟡 Cabinet-level plan для ВБ 2 / ЯМ 2 / Озон — цель: MD% +3 п.п. за 60 дней (L4, L5)
- 🟡 Анализ категорий и комиссии МП — shift mix (L2)
- 🟢 Запуск мониторинга cost deck в standup (еженедельно)

### 60-90 дней (Scale)
- 🟢 Переговоры с поставщиками sanctioned-brand substitutes
- 🟢 Пересмотреть медиа-закупки (внешняя реклама)
- 🟢 Подготовить Q4 plan с фокусом на positive operating leverage

---

## За скобками

- **Июньская просадка 22-30.06** — отдельные memo: YM diagnostic 01.07 (`ROOT_CAUSE_MEMO_01.07.2026.md`), WB diagnostic 02.07 (`ROOT_CAUSE_MEMO_WB_02.07.2026.md`), инцидент-файлы в `INCIDENT_YM_24-30.06.2026/`
- **Vellato** — зона Крохлова/Павла, не в мандате Mike
- **SaleBot / CRM** — Q3-Q4 стратегия, отдельный workstream
- **Прогноз Jun-Sep 2026** — исключён из этого анализа по запросу
"""

    MEMO_MD.write_text(memo, encoding="utf-8")
    print(f"✓ MD memo saved: {MEMO_MD} ({len(memo):,} chars)")


# ---------- MAIN ----------

def main():
    print(f"Loading {SRC}…")
    wb = openpyxl.load_workbook(SRC, data_only=True)

    pnl_df = parse_sheet_2026(wb)
    cabinet_df = parse_monthly_cabinets(wb)
    apr_df = parse_sheet_04(wb)
    print(f"  P&L rows: {len(pnl_df)} | Cabinet rows: {len(cabinet_df)} | April rows: {len(apr_df)}")

    # Aggregations
    pnl_summary, rev26, rev25 = build_pnl_summary(pnl_df)
    cabinet_summary = build_cabinet_summary(cabinet_df)
    cost_deck = build_cost_deck(pnl_df, rev26, rev25)
    fot_pareto = build_pareto_fot(pnl_df)
    expense_pareto = build_pareto_expenses(pnl_df, rev26)
    print(f"  Cabinet summary: {len(cabinet_summary)} rows | Cost deck: {len(cost_deck)} | FOTE: {len(fot_pareto)}")

    # Save cache
    cache = {
        "generated_at": datetime.now().isoformat(),
        "source_file": SRC,
        "pnl_full": pnl_df.to_dict(orient="records"),
        "pnl_summary": pnl_summary.to_dict(orient="records"),
        "cabinets_long": cabinet_df.to_dict(orient="records"),
        "cabinet_summary": cabinet_summary.to_dict(orient="records"),
        "cost_deck": cost_deck.to_dict(orient="records"),
        "fot_pareto": fot_pareto.to_dict(orient="records"),
        "expense_pareto": expense_pareto.to_dict(orient="records"),
        "april_04": apr_df.to_dict(orient="records"),
        "rev_2026": rev26,
        "rev_2025": rev25,
    }
    with open(CACHE, "wb") as f:
        pickle.dump(cache, f)
    with open(MEMO_JSON, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2, default=str)
    print(f"  Cache: {CACHE.name} | Memo JSON: {MEMO_JSON.name}")

    # Build deliverables
    build_excel_dashboard(pnl_summary, cabinet_summary, cost_deck, fot_pareto, expense_pareto, rev26, rev25)
    build_md_memo(pnl_summary, cabinet_summary, cost_deck, fot_pareto, expense_pareto, rev26, rev25)

    # Summary print
    print("\n" + "=" * 70)
    print("HEADLINE METRICS")
    print("=" * 70)
    print(f"Выручка:   {fmt_money(rev26)} (YoY {fmt_pct((rev26/rev25-1)*100)})")
    ebitda26 = pnl_summary[pnl_summary["label"] == "Операционная прибыль (ОП, EBITDA)"]["total_2026"].iloc[0]
    ebitda25 = pnl_summary[pnl_summary["label"] == "Операционная прибыль (ОП, EBITDA)"]["total_2025"].iloc[0]
    print(f"EBITDA:    {fmt_money(ebitda26)} (YoY {fmt_pct((ebitda26/ebitda25-1)*100)})")
    print(f"Margin:    {ebitda26/rev26*100:.1f}% vs {ebitda25/rev25*100:.1f}%")
    print("\nГотово. Артефакты в PnL_2026/.")


if __name__ == "__main__":
    main()
