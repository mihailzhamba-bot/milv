#!/usr/bin/env python3
"""
Nesimova STRATEGIC Audit — Excel Master Workbook Builder
Creates a multi-tab .xlsx with all audit findings.
"""
import json
from pathlib import Path
from datetime import datetime
import xlsxwriter

AUDIT_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!Proxima агентсво по ведению маркеплейсов для селлеров/Аудит/Nesimova_art")
DATA = json.load(open(AUDIT_DIR / "consolidated.json"))
OUT = AUDIT_DIR / "reports" / "Nesimova_STRATEGIC_Audit.xlsx"
OUT.parent.mkdir(exist_ok=True)

wb = xlsxwriter.Workbook(str(OUT))
wb.set_properties({
    "title": "Nesimova STRATEGIC Audit Q2 2026",
    "subject": "WB Audit for OID 516978 (ИП Степанян Лерник Арменакович)",
    "author": "Proxima Agency",
    "company": "Proxima",
    "created": datetime.now(),
})

# ============================================================
# FORMATS
# ============================================================
F = {
    "title": wb.add_format({"bold": True, "font_size": 20, "font_color": "#1a2332"}),
    "subtitle": wb.add_format({"italic": True, "font_size": 11, "font_color": "#595959"}),
    "h1": wb.add_format({"bold": True, "font_size": 14, "font_color": "white", "bg_color": "#1a2332", "align": "left", "valign": "vcenter"}),
    "h2": wb.add_format({"bold": True, "font_size": 12, "font_color": "#1a2332", "bottom": 2, "border_color": "#1a2332"}),
    "th": wb.add_format({"bold": True, "font_color": "white", "bg_color": "#2d4356", "align": "center", "valign": "vcenter", "text_wrap": True, "border": 1, "border_color": "white"}),
    "td": wb.add_format({"border": 1, "border_color": "#d0d7de", "valign": "top", "text_wrap": True}),
    "td_num": wb.add_format({"border": 1, "border_color": "#d0d7de", "align": "right", "num_format": "#,##0"}),
    "td_money": wb.add_format({"border": 1, "border_color": "#d0d7de", "align": "right", "num_format": "#,##0\"₽\""}),
    "td_pct": wb.add_format({"border": 1, "border_color": "#d0d7de", "align": "right", "num_format": "0.0\"%\""}),
    "td_date": wb.add_format({"border": 1, "border_color": "#d0d7de", "align": "right", "num_format": "yyyy-mm-dd"}),
    "kpi_label": wb.add_format({"bold": True, "font_size": 11, "font_color": "#595959", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "left", "valign": "vcenter"}),
    "kpi_value": wb.add_format({"bold": True, "font_size": 16, "font_color": "#1a2332", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "#,##0"}),
    "kpi_value_money": wb.add_format({"bold": True, "font_size": 16, "font_color": "#1a2332", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "#,##0\"₽\""}),
    "kpi_value_pct": wb.add_format({"bold": True, "font_size": 16, "font_color": "#1a2332", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "0.0\"%\""}),
    "alert_red": wb.add_format({"bg_color": "#ffEBEE", "font_color": "#B71C1C", "bold": True, "border": 1, "border_color": "#FFCDD2"}),
    "alert_yellow": wb.add_format({"bg_color": "#FFF8E1", "font_color": "#F57F17", "bold": True, "border": 1, "border_color": "#FFECB3"}),
    "alert_green": wb.add_format({"bg_color": "#E8F5E9", "font_color": "#1B5E20", "bold": True, "border": 1, "border_color": "#C8E6C9"}),
    "comment": wb.add_format({"italic": True, "font_color": "#595959", "font_size": 10, "text_wrap": True, "valign": "top"}),
}

def write_table(ws, row, col, headers, rows, col_widths=None, money_cols=None, pct_cols=None, num_cols=None):
    money_cols = money_cols or []
    pct_cols = pct_cols or []
    num_cols = num_cols or []
    # Headers
    for j, h in enumerate(headers):
        ws.write(row, col + j, h, F["th"])
    ws.set_row(row, 30)
    # Data
    for i, r in enumerate(rows):
        for j, val in enumerate(r):
            fmt = F["td"]
            if j in money_cols: fmt = F["td_money"]
            elif j in pct_cols: fmt = F["td_pct"]
            elif j in num_cols: fmt = F["td_num"]
            if isinstance(val, (int, float)):
                ws.write_number(row + 1 + i, col + j, val, fmt)
            else:
                ws.write_string(row + 1 + i, col + j, str(val) if val is not None else "", fmt)
    if col_widths:
        for j, w in enumerate(col_widths):
            ws.set_column(col + j, col + j, w)
    return row + 1 + len(rows)

# ============================================================
# SHEET 0: DASHBOARD
# ============================================================
ws = wb.add_worksheet("00_Dashboard")
ws.set_tab_color("#1a2332")
ws.hide_gridlines(2)
ws.set_column("A:A", 3)
ws.set_column("B:B", 35)
ws.set_column("C:C", 22)
ws.set_column("D:D", 3)
ws.set_column("E:E", 35)
ws.set_column("F:F", 22)

ws.write("B2", "NESIMOVA — STRATEGIC AUDIT", F["title"])
ws.write("B3", "WB OID 516978 · ИП Степанян Лерник Арменакович · Бренды: Adri's Tree + BellaArt", F["subtitle"])
ws.write("B4", f"Период: 2026-04-03 → 2026-07-02 (90 дней) · Сгенерировано: {datetime.now().strftime('%Y-%m-%d %H:%M')}", F["subtitle"])

ws.write("B6", "📊 ПЕРИОД Q2 (90 ДНЕЙ) — HEADLINE METRICS", F["h1"])
ws.merge_range("B6:F6", "📊 ПЕРИОД Q2 (90 ДНЕЙ) — HEADLINE METRICS", F["h1"])
ws.set_row(5, 28)

# KPI grid 2x4
f30, f90 = DATA["funnel"]["30d"], DATA["funnel"]["90d"]
fin = DATA["financial_q2"]
fb = DATA["feedbacks"]

ws.write("B8", "Gross orders (90д)", F["kpi_label"])
ws.write("C8", f90["orderCount"], F["kpi_value"])
ws.write("E8", "Net to seller Q2 (факт)", F["kpi_label"])
ws.write("F8", fin["net_for_pay"], F["kpi_value_money"])

ws.write("B9", "Gross revenue (orderSum)", F["kpi_label"])
ws.write("C9", f90["orderSum"], F["kpi_value_money"])
ws.write("E9", "Buyout rate (90д)", F["kpi_label"])
ws.write("F9", f90["buyoutCount"]/max(f90["orderCount"],1)*100, F["kpi_value_pct"])

kpi_rating = wb.add_format({"bold": True, "font_size": 16, "font_color": "#1a2332", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "0.00\"★\""})
kpi_red_money = wb.add_format({"bold": True, "font_size": 16, "font_color": "#B71C1C", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "#,##0\"₽\""})
kpi_red = wb.add_format({"bold": True, "font_size": 16, "font_color": "#B71C1C", "bg_color": "#f6f8fa", "border": 1, "border_color": "#d0d7de", "align": "right", "valign": "vcenter", "num_format": "#,##0"})

ws.write("B10", "Реальная выручка (buyoutSum)", F["kpi_label"])
ws.write("C10", f90["buyoutSum"], F["kpi_value_money"])
ws.write("E10", "Avg rating", F["kpi_label"])
ws.write("F10", fb["avg_rating"], kpi_rating)

ws.write("B11", "FBO stock value (now)", F["kpi_label"])
ws.write("C11", DATA["stocks"]["mp_value_rub"], F["kpi_value_money"])
ws.write("E11", "Ad spend Q2 (0₽!)", F["kpi_label"])
ws.write("F11", DATA["ads"]["q2_total"], kpi_red_money)

ws.write("B12", "Каталог SKU", F["kpi_label"])
ws.write("C12", len(DATA["products_90d"]), F["kpi_value"])
ws.write("E12", "Unanswered reviews", F["kpi_label"])
ws.write("F12", fb["unanswered_count"], kpi_red if fb["unanswered_count"] >= 5 else F["kpi_value"])

# Net P&L estimate
ws.merge_range("B14:F14", "💰 ПРЕДВАРИТЕЛЬНЫЙ P&L Q2 (по факту WB financial report)", F["h1"])
ws.set_row(13, 28)

pnl_rows = [
    ["Gross sales (Продажа)", fin["gross_sales"], " сумма retail_amount"],
    ["− Логистика WB", -fin["logistics_cost"], "delivery_rub итог"],
    ["− Хранение Q2", -fin["storage_cost"], "storage_fee"],
    ["Net to seller (ppvz_for_pay)", fin["net_for_pay"], "ИТОГО на счёт продавца"],
    ["− COGS оценка 40% от net", -fin["net_for_pay"] * 0.40, "Предположение: себестоимость = 40%"],
    ["− Налог (УСН 6%)", -fin["net_for_pay"] * 0.06, "Если ИП на УСН доход"],
    ["PRE-TAX OPERATING PROFIT", fin["net_for_pay"] * 0.54, "≈ 54% от net_for_pay после COGS+налог"],
]
for i, (label, val, note) in enumerate(pnl_rows):
    ws.write(14 + i, 1, label, F["kpi_label"])
    ws.write_number(14 + i, 2, val, F["kpi_value_money"] if val > 1000 else F["td_money"])
    ws.write(14 + i, 4, note, F["comment"])

# Red flags summary
ws.merge_range("B23:F23", "🔴 TOP RED FLAGS (5)", F["h1"])
ws.set_row(22, 28)
red_flags = [
    ("1", "Ad spend Q2 = 0₽", "Никогда не запускали рекламу. Рост только органический.", "HIGH"),
    ("2", "FBO overstock: 13,240 units / 23.3M₽", "Замороженный капитал. При текущем темпе продаж 26× годовой запас.", "CRITICAL"),
    ("3", "Buyout rate degraded 30d: 55.6%", "Упало с 65.2% за 90д. Последний месяц — резкий спад.", "HIGH"),
    ("4", "0% buyout на SKU 236844776", "5 заказов, 0 выкупов за 30д. Брак или фото/товар несоответствие.", "HIGH"),
    ("5", "31 of 42 SKU без FBO стока", "Алгоритм WB penalizes — приоритет у FBO-товаров.", "HIGH"),
]
write_table(ws, 24, 1,
    ["#", "RED FLAG", "DETAIL", "SEVERITY"],
    red_flags,
    col_widths=[6, 35, 60, 12])

# Opportunities
ws.merge_range("B31:F31", "✅ TOP OPPORTUNITIES (5)", F["h1"])
ws.set_row(30, 28)
opps = [
    ("1", "Запустить РК на топ-3 SKU", "236849820 (Блюдо шашлык), 153130305 (Тарелка пасх.), 298116240 (Артборд). Бюджет 30-50k₽/мес.", "+150-200k₽/мес"),
    ("2", "Перевести сток FBS→FBO", "13240 units на MP — раздуть по складам. Снизит время доставки и поднимет конверсию.", "+10-15% конверсия"),
    ("3", "Расширить топ-SKU 236849820", "97% buyout, 41 sale, но stock=0 FBO. Срочно восстановить наличие.", "+50-80k₽/мес"),
    ("4", "Унифицировать бренд 'Adri's Tree'", "Сейчас split на 'Tree'/'tree' = 2 разных бренда на WB. Объединить = +13% brand search weight.", "+20-40k₽/мес"),
    ("5", "Подключить 'Джем' подписку", "Откроет search queries, CSV reports, детальную аналитику. 990₽/мес.", "ROI 100×"),
]
write_table(ws, 32, 1,
    ["#", "OPPORTUNITY", "DETAIL", "P&L IMPACT"],
    opps,
    col_widths=[6, 35, 60, 18])

ws.set_row(38, 30)
ws.write("B40", "→ См. остальные вкладки для детализации. Главные: 01_PnL_by_SKU, 03_ABC_Analysis, 08_Risk_Register.", F["comment"])

# ============================================================
# SHEET 1: P&L BY SKU
# ============================================================
ws = wb.add_worksheet("01_PnL_by_SKU")
ws.set_tab_color("#0F9D58")
ws.set_column("A:A", 3)
ws.merge_range("B2:K2", "P&L по SKU — Q2 2026 (по financial report v5)", F["h1"])
ws.set_row(1, 28)

# Build rows from pnl_by_sku
pnl = DATA["pnl_by_sku"]
# Augment with funnel data
funnel_90d = {p["nmId"]: p for p in DATA["products_90d"]}
for item in pnl:
    f_data = funnel_90d.get(item["nmId"], {})
    item["title"] = f_data.get("title", item.get("name", ""))
    item["orderCount"] = f_data.get("orderCount", 0)
    item["buyoutCount"] = f_data.get("buyoutCount", 0)
    item["buyoutPercent"] = f_data.get("buyoutPercent", 0)
    item["openCount"] = f_data.get("openCount", 0)
    item["cartCount"] = f_data.get("cartCount", 0)

pnl.sort(key=lambda x: -x.get("revenue", 0))

headers = ["nmId", "Subject", "Brand", "Title", "Sales", "Returns", "Gross rev", "For pay", "Commission", "Delivery", "Storage", "Open→Cart→Order→Buyout"]
rows = []
for p in pnl:
    rows.append([
        p["nmId"], p.get("subject",""), p.get("brand",""), p.get("title","")[:50],
        p.get("sales_count",0), p.get("return_count",0), p.get("revenue",0), p.get("for_pay",0),
        p.get("commission",0), p.get("delivery",0), p.get("storage",0),
        f"{p.get('openCount',0)}/{p.get('cartCount',0)}/{p.get('orderCount',0)}/{p.get('buyoutCount',0)}"
    ])
write_table(ws, 4, 1,
    headers, rows,
    col_widths=[12, 22, 14, 35, 7, 8, 12, 12, 12, 10, 10, 22],
    money_cols=[6, 7, 8, 9, 10], num_cols=[4, 5])

# Totals row
total_row = 5 + len(rows)
ws.write(total_row, 1, "TOTAL Q2", F["h2"])
totals = ["", "", "", "",
    sum(p.get("sales_count",0) for p in pnl),
    sum(p.get("return_count",0) for p in pnl),
    sum(p.get("revenue",0) for p in pnl),
    sum(p.get("for_pay",0) for p in pnl),
    sum(p.get("commission",0) for p in pnl),
    sum(p.get("delivery",0) for p in pnl),
    sum(p.get("storage",0) for p in pnl), ""]
for j, v in enumerate(totals):
    if isinstance(v, (int, float)):
        ws.write_number(total_row, 1 + j, v, F["td_money"] if j >= 6 else F["td_num"])
    else:
        ws.write_string(total_row, 1 + j, str(v), F["h2"])

ws.freeze_panes(5, 0)

# ============================================================
# SHEET 2: TOP SKU 90D (from funnel)
# ============================================================
ws = wb.add_worksheet("02_Top_SKU_90d")
ws.set_tab_color("#3F51B5")
ws.set_column("A:A", 3)
ws.merge_range("B2:L2", "TOP SKU по выручке (90д funnel)", F["h1"])
ws.set_row(1, 28)

products = sorted(DATA["products_90d"], key=lambda p: -p.get("orderSum", 0))
headers = ["nmId", "Brand", "Subject", "Title", "Stocks WB", "Stocks MP", "Open", "Cart", "Orders", "Buyouts", "Buyout %", "Revenue"]
rows = []
for p in products:
    rows.append([
        p["nmId"], p.get("brand",""), p.get("subject",""), p.get("title","")[:50],
        p.get("stocks_wb",0), p.get("stocks_mp",0), p.get("openCount",0), p.get("cartCount",0),
        p.get("orderCount",0), p.get("buyoutCount",0), p.get("buyoutPercent",0), p.get("orderSum",0)
    ])
end_row = write_table(ws, 4, 1,
    headers, rows,
    col_widths=[12, 14, 22, 35, 9, 9, 8, 8, 8, 9, 9, 12],
    money_cols=[11], pct_cols=[10], num_cols=[4,5,6,7,8,9])
ws.freeze_panes(5, 0)

# Conditional formatting on buyout % column (column K = index 10 in table = column letter K)
ws.conditional_format(5, 10, end_row-1, 10, {
    "type": "cell", "criteria": "<", "value": 50, "format": F["alert_red"]
})
ws.conditional_format(5, 10, end_row-1, 10, {
    "type": "cell", "criteria": "between", "minimum": 50, "maximum": 70, "format": F["alert_yellow"]
})
ws.conditional_format(5, 10, end_row-1, 10, {
    "type": "cell", "criteria": ">=", "value": 70, "format": F["alert_green"]
})

# ============================================================
# SHEET 3: ABC ANALYSIS
# ============================================================
ws = wb.add_worksheet("03_ABC_Analysis")
ws.set_tab_color("#9C27B0")
ws.set_column("A:A", 3)
ws.merge_range("B2:I2", "ABC-анализ по марже (Q2 actuals)", F["h1"])
ws.set_row(1, 28)

# Sort by for_pay descending (real margin proxy)
abc = sorted(pnl, key=lambda p: -p.get("for_pay", 0))
total_for_pay = sum(p.get("for_pay", 0) for p in abc)
running = 0
abc_rows = []
for i, p in enumerate(abc):
    running += p.get("for_pay", 0)
    pct = running / max(total_for_pay, 1) * 100
    cls = "A" if pct <= 70 else ("B" if pct <= 90 else "C")
    abc_rows.append([
        p["nmId"], p.get("title","")[:50], p.get("subject",""),
        p.get("for_pay",0), p.get("for_pay",0)/max(total_for_pay,1)*100, pct, cls,
        p.get("sales_count",0), p.get("return_count",0)
    ])

write_table(ws, 4, 1,
    ["nmId", "Title", "Subject", "Net (for_pay)", "% от total", "Cumulative %", "ABC", "Sales", "Returns"],
    abc_rows,
    col_widths=[12, 35, 22, 12, 10, 13, 6, 8, 9],
    money_cols=[3], pct_cols=[4, 5], num_cols=[7, 8])

# Summary by class
ws.write(5 + len(abc_rows) + 2, 1, "ABC Summary", F["h2"])
abc_summary = []
for cls in ["A", "B", "C"]:
    items = [r for r in abc_rows if r[6] == cls]
    abc_summary.append([cls, len(items), sum(r[3] for r in items), sum(r[3] for r in items)/max(total_for_pay,1)*100])
write_table(ws, 5 + len(abc_rows) + 3, 1,
    ["Класс", "Кол-во SKU", "Сумма for_pay", "% от total"],
    abc_summary,
    col_widths=[6, 12, 18, 12],
    num_cols=[1], money_cols=[2], pct_cols=[3])

ws.freeze_panes(5, 0)

# ============================================================
# SHEET 4: STOCKS HEALTH
# ============================================================
ws = wb.add_worksheet("04_Stocks_Health")
ws.set_tab_color("#FF9800")
ws.set_column("A:A", 3)
ws.merge_range("B2:H2", "Stocks Health — FBO vs FBS (из MPStats)", F["h1"])
ws.set_row(1, 28)

# Combine funnel data with MPStats
mp_data = {i["id"]: i for i in DATA["mpstats"]["items"]}
stock_rows = []
for p in sorted(DATA["products_90d"], key=lambda p: -p.get("balance_sum", 0)):
    nm = p["nmId"]
    mp = mp_data.get(nm, {})
    fbo = mp.get("balance", 0) or p.get("stocks_wb", 0)
    fbs = mp.get("balance_fbs", 0) or p.get("stocks_mp", 0)
    rating = mp.get("rating", 0)
    price = mp.get("final_price", 0)
    sales_90 = mp.get("sales", 0)
    stock_health = "🔴 OOS FBO" if fbo == 0 else ("🟡 LOW FBO" if fbo < 10 else "✅ OK")
    stock_rows.append([
        nm, p.get("title","")[:45], fbo, fbs, sales_90, price, rating, stock_health
    ])

write_table(ws, 4, 1,
    ["nmId", "Title", "FBO", "FBS", "Sales 90d", "Price", "Rating", "Status"],
    stock_rows,
    col_widths=[12, 35, 8, 8, 10, 10, 8, 18],
    num_cols=[2, 3, 4, 6], money_cols=[5])

ws.freeze_panes(5, 0)

# ============================================================
# SHEET 5: BRAND ANALYSIS
# ============================================================
ws = wb.add_worksheet("05_Brand_Analysis")
ws.set_tab_color("#0097A7")
ws.set_column("A:A", 3)
ws.merge_range("B2:F2", "Brand Analysis — Adri's Tree vs Adri's tree vs BellaArt", F["h1"])
ws.set_row(1, 28)

brand_agg = {}
for p in DATA["products_90d"]:
    b = p.get("brand", "—")
    if b not in brand_agg:
        brand_agg[b] = {"sku": 0, "revenue": 0, "orders": 0, "buyouts": 0, "wishlist": 0}
    brand_agg[b]["sku"] += 1
    brand_agg[b]["revenue"] += p.get("orderSum", 0)
    brand_agg[b]["orders"] += p.get("orderCount", 0)
    brand_agg[b]["buyouts"] += p.get("buyoutCount", 0)
    brand_agg[b]["wishlist"] += p.get("addToWishlist", 0)

brand_rows = []
for b, v in sorted(brand_agg.items(), key=lambda x: -x[1]["revenue"]):
    brand_rows.append([b, v["sku"], v["revenue"], v["orders"], v["buyouts"], v["wishlist"]])

write_table(ws, 4, 1,
    ["Бренд", "SKU", "Revenue 90d", "Orders", "Buyouts", "Wishlist"],
    brand_rows,
    col_widths=[20, 8, 15, 10, 10, 10],
    num_cols=[1, 3, 4, 5], money_cols=[2])

ws.merge_range(f"B{5+len(brand_rows)+2}:F{5+len(brand_rows)+2}", "🔴 ПРОБЛЕМА: 'Adri's Tree' и 'Adri's tree' — один бренд написан по-разному.", F["alert_red"])
ws.merge_range(f"B{5+len(brand_rows)+3}:F{5+len(brand_rows)+3}", "WB считает это 2 разными брендами → размывается brand search weight, SEO, фильтры.", F["comment"])
ws.merge_range(f"B{5+len(brand_rows)+4}:F{5+len(brand_rows)+4}", "Действие: унифицировать регистр во ВСЕХ карточках. Можно через массовое редактирование в кабинете.", F["comment"])

# ============================================================
# SHEET 6: FEEDBACKS SUMMARY
# ============================================================
ws = wb.add_worksheet("06_Feedbacks")
ws.set_tab_color("#E91E63")
ws.set_column("A:A", 3)
ws.merge_range("B2:F2", "Feedbacks — 1761 answered + 10 unanswered (avg 4.83★)", F["h1"])
ws.set_row(1, 28)

# Rating distribution
ws.write("B4", "Rating Distribution", F["h2"])
rd = DATA["feedbacks"]["rating_distribution"]
total = sum(rd.values())
rd_rows = [[f"{star}★", count, count/max(total,1)*100] for star, count in sorted(rd.items(), reverse=True)]
write_table(ws, 5, 1, ["Rating", "Count", "% "], rd_rows, col_widths=[10, 10, 10], num_cols=[1], pct_cols=[2])

# Negative reviews by SKU
ws.write("I4", "Negative Reviews by SKU (1-3★)", F["h2"])
neg = []
for nm, info in DATA["feedbacks"]["by_sku"].items():
    neg_count = len(info.get("recent_negative", []))
    if neg_count > 0:
        neg.append([nm, info["count"], neg_count, info["recent_negative"][0]["text"][:60] if info["recent_negative"] else ""])
write_table(ws, 5, 8, ["nmId", "Total reviews", "Negative (1-3★)", "Latest negative text"], neg,
            col_widths=[12, 14, 14, 50], num_cols=[1, 2])

# ============================================================
# SHEET 7: TARIFFS
# ============================================================
ws = wb.add_worksheet("07_Tariffs")
ws.set_tab_color("#795548")
ws.set_column("A:A", 3)
ws.merge_range("B2:F2", "Tariffs — Komиссии WB по категориям Nesimova", F["h1"])
ws.set_row(1, 28)

tariff_rows = [[s, t["mp"], t["fbs"], t["express"], "✅ Норм" if t["mp"] <= 25 else ("🟡 Выше среднего" if t["mp"] <= 30 else "🔴 Высокая")]
               for s, t in DATA["tariffs"]["our_categories"].items()]
write_table(ws, 4, 1,
    ["Категория", "MP %", "FBS %", "Express %", "Оценка"],
    tariff_rows,
    col_widths=[28, 8, 8, 10, 18],
    pct_cols=[1, 2, 3])

# ============================================================
# SHEET 8: RISK REGISTER
# ============================================================
ws = wb.add_worksheet("08_Risk_Register")
ws.set_tab_color("#F44336")
ws.set_column("A:A", 3)
ws.merge_range("B2:G2", "Risk Register — Топ-10 рисков", F["h1"])
ws.set_row(1, 28)

risks = [
    ["R1", "FBO overstock 23M₽ / 13,240 units", "Financial", 5, 5, 25, "Распределить по складам / запустить акции / сократить закупки на 6 мес"],
    ["R2", "Buyout rate degrading (55.6% в 30d)", "Operations", 5, 4, 20, "Анализ причин возвратов по топ-SKU, проверка качества и описаний"],
    ["R3", "Ad spend = 0₽ при стагнации продаж", "Marketing", 4, 5, 20, "Запустить РК на топ-3 SKU с бюджетом 30k₽/мес"],
    ["R4", "Brand duplication 'Tree'/'tree'", "Brand", 3, 5, 15, "Унифицировать регистр во всех карточках"],
    ["R5", "SKU 236844776 0% buyout (брак?)", "Quality", 4, 4, 16, "Проверить отзывы, сравнить фото vs товар, возможно снять с продажи"],
    ["R6", "Без подписки «Джем» — слепая зона", "Analytics", 3, 4, 12, "Подключить Джем базовый за 990₽/мес — откроет search queries, CSV"],
    ["R7", "Сезонность Пасхи прошла — пик пройден", "Strategy", 4, 4, 16, "Подготовить линейку к следующему сезону, расширить не-сезонные SKU"],
    ["R8", "Высокая комиссия WB 33% (7 из 8 кат.)", "Financial", 3, 5, 15, "Перевести больше на FBS (25%), или повышать чек"],
    ["R9", "31 SKU без FBO — потеря ранжирования", "Logistics", 4, 4, 16, "Срочно отгрузить топ-SKU на FBO склады"],
    ["R10", "10 неотвеченных отзывов", "CX", 2, 3, 6, "Ответить в течение 24ч, настроить автоответчик"],
]
write_table(ws, 4, 1,
    ["ID", "Risk", "Category", "Prob (1-5)", "Impact (1-5)", "Score", "Mitigation"],
    risks,
    col_widths=[5, 38, 14, 11, 12, 8, 50],
    num_cols=[3, 4, 5])

ws.conditional_format(5, 5, 4+len(risks), 5, {
    "type": "cell", "criteria": ">=", "value": 20, "format": F["alert_red"]
})
ws.conditional_format(5, 5, 4+len(risks), 5, {
    "type": "cell", "criteria": "between", "minimum": 12, "maximum": 19, "format": F["alert_yellow"]
})
ws.conditional_format(5, 5, 4+len(risks), 5, {
    "type": "cell", "criteria": "<", "value": 12, "format": F["alert_green"]
})

# ============================================================
# SHEET 9: 90-DAY ACTION PLAN
# ============================================================
ws = wb.add_worksheet("09_Action_Plan_90d")
ws.set_tab_color="#4CAF50"
ws.set_column("A:A", 3)
ws.merge_range("B2:G2", "90-Day Action Plan — приоритизированный", F["h1"])
ws.set_row(1, 28)

actions = [
    ["W1", "Запустить РК на топ-3 SKU (236849820, 153130305, 298116240)", "Marketing", "HIGH", "30k₽ budget", "+150-200k₽/мес revenue", "Mike + Nesimova"],
    ["W1", "Унифицировать бренд 'Adri's Tree' во всех карточках", "Brand", "HIGH", "0₽", "+20-40k₽ brand search", "Nesimova"],
    ["W1", "Ответить на 10 необработанных отзывов", "CX", "MED", "0₽", "Сохранить рейтинг 4.83★", "Nesimova"],
    ["W1", "Подключить подписку «Джем» базовый", "Analytics", "MED", "990₽/мес", "Откроет search queries", "Nesimova"],
    ["W2", "Перевести сток FBS→FBO для топ-5 SKU", "Logistics", "HIGH", "Логистика", "+10-15% конверсия", "Nesimova"],
    ["W2", "Анализ возвратов SKU 236844776 (0% buyout)", "Quality", "HIGH", "0₽", "Сэкономить 26k₽/мес возвратов", "Nesimova"],
    ["W2", "ABC: вывести из ассортимента класс C (12 SKU)", "Strategy", "MED", "0₽", "Сфокусировать ресурсы", "Mike"],
    ["W3-4", "Расширить топ-SKU 236849820 цветами/размерами", "Product", "MED", "COGS", "+30-50k₽/мес", "Nesimova"],
    ["W3-4", "SMM: запустить Reels/Shorts с продуктом", "Marketing", "LOW", "5k₽/мес", "Внешний трафик", "Nesimova"],
    ["W5-8", "Подготовить秋冬нюю коллекцию (сезон Q4)", "Strategy", "HIGH", "Зависит", "+200-400k₽ в Q4", "Mike + Nesimova"],
    ["W5-8", "Масштабировать РК с 30k до 80k при положительном ROI", "Marketing", "HIGH", "50k₽/мес", "+300-500k₽/мес", "Mike"],
    ["W9-12", "Найм менеджера WB / маркетолога", "Operations", "MED", "40-60k₽/мес", "Освободить owner", "Mike"],
    ["W9-12", "Автоматизация: подключить Sellmonitor / MPStats Pro", "Analytics", "MED", "5-15k₽/мес", "Снизить manual work", "Nesimova"],
]
write_table(ws, 4, 1,
    ["Когда", "Действие", "Категория", "Приоритет", "Бюджет", "Ожидаемый эффект", "Owner"],
    actions,
    col_widths=[6, 45, 14, 12, 16, 22, 16])

# ============================================================
# SHEET 10: COMPETITOR BENCHMARK
# ============================================================
ws = wb.add_worksheet("10_Competitors")
ws.set_tab_color("#607D8B")
ws.set_column("A:A", 3)
ws.merge_range("B2:H2", "Competitor Benchmark — по топовым категориям (MPStats)", F["h1"])
ws.set_row(1, 28)

# Use MPStats categories data
cats = DATA.get("mpstats", {}).get("items", [])
cat_agg = {}
for item in cats:
    s = item.get("subject_name", "Unknown")
    if s not in cat_agg:
        cat_agg[s] = {"items": 0, "rev": 0, "sales": 0, "comments": 0}
    cat_agg[s]["items"] += 1
    cat_agg[s]["rev"] += item.get("revenue", 0)
    cat_agg[s]["sales"] += item.get("sales", 0)
    cat_agg[s]["comments"] += item.get("comments", 0)

cat_rows = [[s, v["items"], v["rev"], v["sales"], v["comments"], v["rev"]/max(v["sales"],1)]
            for s, v in sorted(cat_agg.items(), key=lambda x: -x[1]["rev"])]
write_table(ws, 4, 1,
    ["Subject", "Items", "Revenue 90d", "Sales 90d", "Comments", "Avg check"],
    cat_rows,
    col_widths=[30, 8, 14, 10, 10, 12],
    num_cols=[1, 3, 4], money_cols=[2, 5])

ws.freeze_panes(5, 0)

wb.close()
print(f"✓ Excel сохранён: {OUT}")
print(f"  Размер: {OUT.stat().st_size:,} bytes")
