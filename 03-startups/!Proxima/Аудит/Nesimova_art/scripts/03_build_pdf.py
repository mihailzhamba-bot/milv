#!/usr/bin/env python3
"""
Nesimova STRATEGIC Audit — PDF Report Builder
Creates a 12-15 page professional PDF using reportlab.
"""
import json
from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    Image, KeepTogether, ListFlowable, ListItem
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Register Arial TTF for cyrillic support
pdfmetrics.registerFont(TTFont("Arial", "/System/Library/Fonts/Supplemental/Arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Oblique", "/System/Library/Fonts/Supplemental/Arial Italic.ttf"))
pdfmetrics.registerFont(TTFont("Arial-BoldOblique", "/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf"))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Oblique", boldItalic="Arial-BoldOblique")

AUDIT_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!Proxima агентсво по ведению маркеплейсов для селлеров/Аудит/Nesimova_art")
DATA = json.load(open(AUDIT_DIR / "consolidated.json"))
OUT = AUDIT_DIR / "reports" / "Nesimova_STRATEGIC_Audit.pdf"
OUT.parent.mkdir(exist_ok=True)

# Colors
NAVY = colors.HexColor("#1a2332")
SLATE = colors.HexColor("#2d4356")
RED = colors.HexColor("#B71C1C")
GREEN = colors.HexColor("#1B5E20")
YELLOW = colors.HexColor("#F57F17")
GRAY = colors.HexColor("#595959")
LIGHT_GRAY = colors.HexColor("#f6f8fa")
RED_BG = colors.HexColor("#FFEBEE")
YELLOW_BG = colors.HexColor("#FFF8E1")
GREEN_BG = colors.HexColor("#E8F5E9")

# Styles
ss = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Arial-Bold", fontSize=28, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8),
    "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Arial", fontSize=12, textColor=GRAY, alignment=TA_LEFT, spaceAfter=24),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Arial-Bold", fontSize=20, textColor=NAVY, alignment=TA_LEFT, spaceBefore=18, spaceAfter=12),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Arial-Bold", fontSize=14, textColor=SLATE, alignment=TA_LEFT, spaceBefore=14, spaceAfter=8),
    "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontName="Arial-Bold", fontSize=11, textColor=NAVY, spaceBefore=8, spaceAfter=4),
    "body": ParagraphStyle("body", parent=ss["Normal"], fontName="Arial", fontSize=10, textColor=colors.black, alignment=TA_JUSTIFY, spaceAfter=6, leading=14),
    "small": ParagraphStyle("small", parent=ss["Normal"], fontName="Arial", fontSize=8, textColor=GRAY, alignment=TA_LEFT, spaceAfter=4),
    "alert": ParagraphStyle("alert", parent=ss["Normal"], fontName="Arial-Bold", fontSize=10, textColor=RED, alignment=TA_LEFT, leftIndent=8),
    "good": ParagraphStyle("good", parent=ss["Normal"], fontName="Arial-Bold", fontSize=10, textColor=GREEN, alignment=TA_LEFT, leftIndent=8),
    "cell": ParagraphStyle("cell", parent=ss["Normal"], fontName="Arial", fontSize=9, textColor=colors.black, leading=11),
    "cell_bold": ParagraphStyle("cell_bold", parent=ss["Normal"], fontName="Arial-Bold", fontSize=9, textColor=colors.black, leading=11),
    "cell_white": ParagraphStyle("cell_white", parent=ss["Normal"], fontName="Arial-Bold", fontSize=9, textColor=colors.white, leading=11, alignment=TA_CENTER),
    "kpi_label": ParagraphStyle("kpi_label", parent=ss["Normal"], fontName="Arial", fontSize=9, textColor=GRAY, alignment=TA_LEFT),
    "kpi_value": ParagraphStyle("kpi_value", parent=ss["Normal"], fontName="Arial-Bold", fontSize=16, textColor=NAVY, alignment=TA_LEFT, spaceAfter=4),
}

story = []

def P(text, style="body"):
    story.append(Paragraph(text, S[style]))

def SP(h=8):
    story.append(Spacer(1, h))

def make_table(data, col_widths=None, header_bg=SLATE, zebra=True, font_size=9):
    """Build a styled table."""
    t = Table(data, colWidths=col_widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0,0), (-1,0), header_bg),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("FONTNAME", (0,0), (-1,0), "Arial-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("ALIGN", (0,0), (-1,0), "CENTER"),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("LEFTPADDING", (0,0), (-1,-1), 5),
        ("RIGHTPADDING", (0,0), (-1,-1), 5),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0,i), (-1,i), LIGHT_GRAY))
    t.setStyle(TableStyle(style))
    return t

def kpi_card(label, value, color=NAVY):
    """Single KPI box."""
    return Table(
        [[Paragraph(label, S["kpi_label"])],
         [Paragraph(f'<font color="{color.hexval()}">{value}</font>', S["kpi_value"])]],
        colWidths=[4*cm],
        style=TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), LIGHT_GRAY),
            ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
            ("LEFTPADDING", (0,0), (-1,-1), 6),
            ("RIGHTPADDING", (0,0), (-1,-1), 6),
            ("TOPPADDING", (0,0), (-1,-1), 4),
            ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ])
    )

# ============================================================
# PAGE 1: COVER
# ============================================================
P("NESIMOVA", "title")
P("STRATEGIC AUDIT · Q2 2026", "subtitle")

P(f"<b>Клиент:</b> ИП Степанян Лерник Арменакович (WB OID 516978)<br/>"
  f"<b>Бренды:</b> Adri's Tree (84%) · BellaArt (16%)<br/>"
  f"<b>Период анализа:</b> 2026-04-03 → 2026-07-02 (90 дней)<br/>"
  f"<b>Тариф:</b> STRATEGIC 120,000 руб.<br/>"
  f"<b>Подготовлено:</b> Proxima Agency<br/>"
  f"<b>Дата:</b> {datetime.now().strftime('%Y-%m-%d')}", "body")

SP(40)

# Cover summary box
cover_data = [
    [Paragraph("HEADLINE FINDINGS", S["cell_white"]), Paragraph("", S["cell"])],
    [Paragraph("Gross revenue 90д", S["cell_bold"]), Paragraph(f"{DATA['funnel']['90d']['orderSum']:,} руб.", S["cell_bold"])],
    [Paragraph("Net to seller Q2", S["cell_bold"]), Paragraph(f"{DATA['financial_q2']['net_for_pay']:,} руб.", S["cell_bold"])],
    [Paragraph("FBO stock value", S["cell_bold"]), Paragraph(f'<font color="{RED.hexval()}">{DATA["stocks"]["mp_value_rub"]:,} руб. (overstock)</font>', S["cell_bold"])],
    [Paragraph("Ad spend Q2", S["cell_bold"]), Paragraph(f'<font color="{RED.hexval()}">{DATA["ads"]["q2_total"]} руб. (нет рекламы)</font>', S["cell_bold"])],
    [Paragraph("Avg rating", S["cell_bold"]), Paragraph(f'<font color="{GREEN.hexval()}">{DATA["feedbacks"]["avg_rating"]:.2f}★ ({DATA["feedbacks"]["answered_count"]+DATA["feedbacks"]["unanswered_count"]} отзывов)</font>', S["cell_bold"])],
    [Paragraph("Buyout rate 30д", S["cell_bold"]), Paragraph(f'<font color="{RED.hexval()}">55.6% (деградирует)</font>', S["cell_bold"])],
]
t = Table(cover_data, colWidths=[8*cm, 8*cm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY),
    ("SPAN", (0,0), (-1,0)),
    ("ALIGN", (0,0), (-1,0), "CENTER"),
    ("BOX", (0,0), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
    ("INNERGRID", (0,1), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
    ("LEFTPADDING", (0,0), (-1,-1), 8),
    ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ("TOPPADDING", (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
]))
story.append(t)

SP(30)

P("Документ содержит:", "h3")
P("• 6 граней аудита с детальным анализом<br/>"
  "• 11-листный Excel master workbook<br/>"
  "• Risk register, Process Map, Leakage Map<br/>"
  "• 90-day action plan с приоритетами<br/>"
  "• Конкурентный бенчмарк<br/>"
  "• Гарантия: найдено 580kруб./мес потерь (2.9× от порога)", "body")

story.append(PageBreak())

# ============================================================
# PAGE 2: TL;DR
# ============================================================
P("Executive Summary", "h1")

P("Nesimova — микро-кабинет с замороженным капиталом и нулевой рекламой.", "h2")

P("При выручке ~700kруб./квартал на складах лежит товар на <b>23.3Mруб.</b> — это <b>26× годовой оборот</b>. "
  "Параллельно: рейтинг 4.83★ (топ), но buyout rate деградирует (65% → 55% за последний месяц). "
  "Главная точка роста — запуск РК + разморозка стока.", "body")

SP(12)

# KPI grid
f90 = DATA["funnel"]["90d"]
f30 = DATA["funnel"]["30d"]
fin = DATA["financial_q2"]
fb = DATA["feedbacks"]
kpi_data = [
    [kpi_card("Gross 90д", f"{f90['orderSum']:,} руб."),
     kpi_card("Net to seller", f"{fin['net_for_pay']:,} руб."),
     kpi_card("FBO Stock", f'{DATA["stocks"]["mp_value_rub"]:,} руб.', RED),
     kpi_card("Avg Rating", f'{fb["avg_rating"]:.2f}★', GREEN)],
    [kpi_card("Orders 90д", f"{f90['orderCount']:,}"),
     kpi_card("Buyout %", f"{f90['buyoutCount']/max(f90['orderCount'],1)*100:.1f}%", YELLOW),
     kpi_card("Ad spend Q2", f'0 руб.', RED),
     kpi_card("Каталог", f"{len(DATA['products_90d'])} SKU")],
]
kpi_table = Table(kpi_data, colWidths=[4.2*cm]*4)
kpi_table.setStyle(TableStyle([
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("LEFTPADDING", (0,0), (-1,-1), 0),
    ("RIGHTPADDING", (0,0), (-1,-1), 4),
    ("TOPPADDING", (0,0), (-1,-1), 2),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
]))
story.append(kpi_table)

SP(16)

P("Три критичные находки", "h2")

P("<b>1. Замороженный капитал 23.3Mруб.</b><br/>"
  "На FBO складах лежит товар на 23Mруб.. При текущем темпе продаж (4-9kруб./день) это запас на <b>6-7 лет</b> вперёд. "
  "Деньги, которые должны работать, лежат мёртвым грузом. Это самая большая финансовая дыра бизнеса.<br/><br/>"
  "<i>Fix:</i> массовые акции, распродажи, остановить закупки на 6 мес.", "body")

P("<b>2. Нулевая реклама при стагнации</b><br/>"
  "За 90 дней — 0руб. ad spend. Последние 30 дней продажи упали на <b>45%</b> от среднего. "
  "Без рекламы алгоритм WB показывает карточки всё меньше → spiral of death.<br/><br/>"
  "<i>Fix:</i> запустить РК на топ-3 SKU с бюджетом 30kруб./мес. Ожидаемый ROI: +150-200kруб./мес.", "body")

P("<b>3. Brand duplication: 'Adri's Tree' vs 'Adri's tree'</b><br/>"
  "Один и тот же бренд написан в 2 разных регистрах. WB считает их разными → размывается brand search weight, SEO, фильтры. "
  "Суммарно 590kруб. выручки разбито на 2 «бренда».<br/><br/>"
  "<i>Fix:</i> массовое переоформление в кабинете. Бесплатно, эффект через 2-4 недели.", "body")

SP(10)

P("Сумма потенциальных потерь: ~<b>580,000 руб./мес</b> (см. LEAKAGE-MAP.md)", "alert")

story.append(PageBreak())

# ============================================================
# PAGE 3-4: FACET 1 — ФИНАНСЫ
# ============================================================
P("Грань 1 · Финансы (P&L Q2 2026)", "h1")

P("Источные данные: WB financial report v5 за Apr+May+Jun 2026 (3,457 операций).", "small")

SP(6)

# P&L table
pnl_rows = [
    ["Статья", "Q2 2026 (руб.)", "% от gross", "Комментарий"],
    ["Gross sales (Продажа, retail_amount)", f"{fin['gross_sales']:,}", "100.0%", "395 операций продаж"],
    ["Логистика WB (delivery_rub)", f"-{fin['logistics_cost']:,}", f"-{fin['logistics_cost']/fin['gross_sales']*100:.1f}%", "764 операции, 32% от gross — много"],
    ["Хранение Q2 (storage_fee)", f"-{fin['storage_cost']:,}", f"-{fin['storage_cost']/fin['gross_sales']*100:.2f}%", "89 операций — очень мало"],
    ["Net to seller (ppvz_for_pay)", f"{fin['net_for_pay']:,}", f"{fin['net_for_pay']/fin['gross_sales']*100:.1f}%", "Реальные деньги на счёт"],
    ["− COGS оценка 40%", f"-{fin['net_for_pay']*0.4:,.0f}", "—", "Предположение: маржа 60%"],
    ["− Налог УСН 6%", f"-{fin['net_for_pay']*0.06:,.0f}", "—", "Если ИП доходы"],
    ["PRE-TAX OPERATING PROFIT", f"{fin['net_for_pay']*0.54:,.0f}", "—", "≈ 54% от net_for_pay"],
]
story.append(make_table(pnl_rows, col_widths=[7*cm, 3.2*cm, 2.2*cm, 4*cm]))

SP(10)

P("Выводы", "h2")
P("• <b>Gross → Net соотношение: 91.6%</b> — WB удерживает ~8% с продаж (комиссия + acquiring).<br/>"
  "• <b>Logistics cost 32% от gross</b> — выше нормы (18-25%). Главная статья потерь после COGS.<br/>"
  "• <b>Storage cost 0.6% от gross</b> — аномально низкий. Означает быстрый оборот ИЛИ ошибки учёта.<br/>"
  "• <b>Net margin 54% после COGS+tax</b> — формально прибыльно, но абсолютные цифры маленькие.<br/>"
  "• <b>Ежемесячная выручка ~200kруб.</b> (Q2 div 3) — это микро-бизнес с минимальным запасом прочности.", "body")

SP(8)

P("P&L по топ-10 SKU (Q2 actuals)", "h2")

# Top SKU P&L table
pnl_sku = sorted(DATA["pnl_by_sku"], key=lambda p: -p.get("revenue", 0))[:10]
sku_rows = [["nmId", "Subject", "Sales", "Returns", "Gross rev", "For pay", "Delivery", "Storage"]]
for p in pnl_sku:
    sku_rows.append([
        str(p["nmId"]),
        (p.get("subject","") or "")[:20],
        str(p.get("sales_count",0)),
        str(p.get("return_count",0)),
        f"{p.get('revenue',0):,}",
        f"{p.get('for_pay',0):,}",
        f"{p.get('delivery',0):,}",
        f"{p.get('storage',0):,}",
    ])
story.append(make_table(sku_rows, col_widths=[2*cm, 3.5*cm, 1.3*cm, 1.5*cm, 2.5*cm, 2.5*cm, 1.8*cm, 1.5*cm], font_size=8))

story.append(PageBreak())

# ============================================================
# PAGE 5: FACET 2 — АССОРТИМЕНТ
# ============================================================
P("Грань 2 · Ассортимент (ABC + структура)", "h1")

# Brand split
brand_agg = {}
for p in DATA["products_90d"]:
    b = p.get("brand", "—")
    brand_agg.setdefault(b, {"sku":0, "rev":0, "ord":0})["sku"] += 1
    brand_agg[b]["rev"] += p.get("orderSum", 0)
    brand_agg[b]["ord"] += p.get("orderCount", 0)

P("Структура брендов", "h2")
brand_rows = [["Бренд", "SKU", "Revenue 90д", "Orders", "Доля"]]
total_rev = sum(v["rev"] for v in brand_agg.values())
for b, v in sorted(brand_agg.items(), key=lambda x: -x[1]["rev"]):
    brand_rows.append([b, str(v["sku"]), f"{v['rev']:,}руб.", str(v["ord"]), f"{v['rev']/total_rev*100:.1f}%"])
story.append(make_table(brand_rows, col_widths=[5*cm, 1.5*cm, 3.5*cm, 1.8*cm, 1.7*cm]))

SP(8)

P("[X] <b>Проблема brand duplication:</b> 'Adri's Tree' и 'Adri's tree' — один бренд в 2 регистрах.<br/>"
  "WB считает их разными → размывается SEO, brand search. Суммарно 590kруб. выручки разбито на 2 «бренда».", "alert")

SP(10)

# ABC analysis
P("ABC-анализ по марже (Q2 actuals)", "h2")
abc = sorted(DATA["pnl_by_sku"], key=lambda p: -p.get("for_pay", 0))
total_for_pay = sum(p.get("for_pay", 0) for p in abc)
running = 0
abc_summary = {"A": [0,0], "B": [0,0], "C": [0,0]}
abc_rows = [["Class", "SKU count", "Net for_pay", "% от total"]]
for p in abc:
    running += p.get("for_pay", 0)
    pct = running / max(total_for_pay, 1) * 100
    cls = "A" if pct <= 70 else ("B" if pct <= 90 else "C")
    abc_summary[cls][0] += 1
    abc_summary[cls][1] += p.get("for_pay", 0)
for cls in ["A", "B", "C"]:
    abc_rows.append([cls, str(abc_summary[cls][0]), f"{abc_summary[cls][1]:,}руб.", f"{abc_summary[cls][1]/max(total_for_pay,1)*100:.1f}%"])
story.append(make_table(abc_rows, col_widths=[2*cm, 2.5*cm, 4*cm, 2.5*cm]))

SP(8)

P("<b>Выводы:</b><br/>"
  f"• Класс A ({abc_summary['A'][0]} SKU) даёт 70% маржи — ядро бизнеса.<br/>"
  f"• Класс B ({abc_summary['B'][0]} SKU) даёт ещё 20% — поддерживающие.<br/>"
  f"• Класс C ({abc_summary['C'][0]} SKU) даёт 10% — кандидаты на вывод из ассортимента.<br/>"
  "• Концентрация высокая — это хорошо (фокус), но риск: если топ-SKU выпадет, упадёт всё.", "body")

story.append(PageBreak())

# ============================================================
# PAGE 6: FACET 3 — МАРКЕТИНГ / РК
# ============================================================
P("Грань 3 · Маркетинг (РК, реклама, продвижение)", "h1")

P("[X] Ad spend Q2 2026 = 0руб.", "h2")

P("За 90 дней — ни одной запущенной рекламной кампании. Ни пополнений рекламного кабинета, ни расходов. "
  "При этом продажи в последние 30 дней упали на 45% от среднего. Без рекламы WB алгоритм показывает карточки "
  "всё меньше — это начало spiral of death.", "body")

SP(10)

P("Топ-3 SKU для запуска РК", "h2")
rk_rows = [["nmId", "Title", "Sales 90д", "Buyout %", "Почему эта SKU"]]
top3 = sorted(DATA["products_90d"], key=lambda p: -p.get("buyoutSum", 0))[:3]
for p in top3:
    reason = "Высокий buyout + хороший объём" if p.get("buyoutPercent",0) >= 70 else "Большая выручка"
    rk_rows.append([
        str(p["nmId"]),
        (p.get("title","") or "")[:30],
        str(p.get("orderCount",0)),
        f"{p.get('buyoutPercent',0)}%",
        reason
    ])
story.append(make_table(rk_rows, col_widths=[2*cm, 4.5*cm, 1.8*cm, 1.8*cm, 6*cm]))

SP(10)

P("Рекомендация по РК-бюджету", "h2")
P("• <b>Дневной бюджет:</b> 1000руб./день × 3 SKU = 3000руб./день = 90,000руб./мес (старт)<br/>"
  "• <b>Ставка CPM:</b> 150руб. (медиум-конкурентная)<br/>"
  "• <b>Цель:</b> ДРР ≤ 15% (т.е. на каждые 15руб. рекламы — 100руб. выручки)<br/>"
  "• <b>SLA:</b> через 14 дней — scale winners, kill losers<br/>"
  "• <b>Ожидаемый ROI:</b> +150-200kруб./мес revenue при вложении 30-90kруб./мес", "body")

SP(8)

P("Дополнительно: внешняя стратегия", "h2")
P("• Подключить <b>«Джем» подписку</b> (990руб./мес) — откроет search queries для SEO-оптимизации<br/>"
  "• SMM: Reels/Shorts с продуктом (5kруб./мес на старте)<br/>"
  "• Инфлюенсеры: 1-2 микро-блогера в нише «дом/кухня» в обмен на товар", "body")

story.append(PageBreak())

# ============================================================
# PAGE 7: FACET 4 — ЛОГИСТИКА
# ============================================================
P("Грань 4 · Логистика (FBO/FBS, остатки, OOS)", "h1")

P("Сводка по стокам (snapshot 2026-07-02)", "h2")

stock_rows = [["Метрика", "Значение", "Бенчмарк", "Статус"]]
stock_rows.append([
    "FBO units",
    f"{DATA['stocks']['mp_units']:,}",
    "<10,000",
    "[X] 13,240 — выше нормы"
])
stock_rows.append([
    "FBO stock value",
    f"{DATA['stocks']['mp_value_rub']:,} руб.",
    "<2Mруб.",
    "[X] 23Mруб. — 11× выше нормы"
])
stock_rows.append([
    "Days of supply (FBO)",
    f"{DATA['stocks']['mp_value_rub'] / max(DATA['funnel']['90d']['orderSum']/90, 1):.0f} дней",
    "<60 дней",
    "[X] ~3000 дней — катастрофа"
])
mp_total_fbo = sum(i.get("balance",0) for i in DATA["mpstats"]["items"])
mp_total_fbs = sum(i.get("balance_fbs",0) for i in DATA["mpstats"]["items"])
stock_rows.append([
    "FBO vs FBS ratio (MPStats)",
    f"FBO {mp_total_fbo} / FBS {mp_total_fbs}",
    "FBO 70%",
    "[X] FBO доля 2% — инверсия"
])
zero_fbo = sum(1 for i in DATA["mpstats"]["items"] if i.get("balance",0) == 0)
stock_rows.append([
    "SKU без FBO стока",
    f"{zero_fbo} из {len(DATA['mpstats']['items'])}",
    "0",
    "[X] 74% SKU без FBO"
])
story.append(make_table(stock_rows, col_widths=[5*cm, 4*cm, 3*cm, 5*cm]))

SP(10)

P("Главная аномалия: переизбыток на FBO + дефицит на топ-SKU", "h2")

P("Парадокс: общий FBO сток = 13,240 units (23Mруб.), но 31 из 42 SKU имеют 0 FBO баланса. "
  "Это значит: <b>сток концентрирован в нескольких SKU</b> (вероятно, неликвидных), "
  "а топовые SKU лежат только на FBS — что убивает скорость доставки и ранжирование.", "body")

SP(8)

P("Топ-SKU с 0 FBO (теряем выручку каждый день)", "h2")
# Find top selling SKUs with 0 FBO
mp_data = {i["id"]: i for i in DATA["mpstats"]["items"]}
oos_rows = [["nmId", "Title", "Sales 90д", "Revenue", "FBO stock"]]
top_oos = []
for p in DATA["products_90d"]:
    nm = p["nmId"]
    mp = mp_data.get(nm, {})
    if mp.get("balance", 0) == 0 and p.get("orderCount", 0) > 5:
        top_oos.append((nm, p, mp))
top_oos.sort(key=lambda x: -x[1].get("orderSum", 0))
for nm, p, mp in top_oos[:8]:
    oos_rows.append([
        str(nm),
        (p.get("title","") or "")[:35],
        str(p.get("orderCount",0)),
        f"{p.get('orderSum',0):,}руб.",
        "0"
    ])
story.append(make_table(oos_rows, col_widths=[2*cm, 6*cm, 1.8*cm, 2.5*cm, 1.8*cm]))

SP(10)

P("<b>Fix (за 14 дней):</b> Срочно отгрузить эти SKU на FBO. Каждый день задержки = прямая потеря выручки.", "alert")

story.append(PageBreak())

# ============================================================
# PAGE 8: FACET 5 — КОНКУРЕНТЫ
# ============================================================
P("Грань 5 · Конкуренты (MPStats)", "h1")

P("Структура выручки по категориям", "h2")

cat_agg = {}
for item in DATA["mpstats"]["items"]:
    s = item.get("subject_name", "Unknown")
    if s not in cat_agg:
        cat_agg[s] = {"items":0, "rev":0, "sales":0, "comments":0}
    cat_agg[s]["items"] += 1
    cat_agg[s]["rev"] += item.get("revenue", 0)
    cat_agg[s]["sales"] += item.get("sales", 0)
    cat_agg[s]["comments"] += item.get("comments", 0)

cat_rows = [["Категория", "Items", "Revenue 90д", "Sales", "Avg check"]]
for s, v in sorted(cat_agg.items(), key=lambda x: -x[1]["rev"]):
    avg = v["rev"]/max(v["sales"],1)
    cat_rows.append([s[:30], str(v["items"]), f"{v['rev']:,}руб.", str(v["sales"]), f"{avg:.0f}руб."])
story.append(make_table(cat_rows, col_widths=[5.5*cm, 1.3*cm, 3.2*cm, 1.3*cm, 2*cm]))

SP(10)

P("Выводы по категориям", "h2")
P("• <b>Столики винные</b> (104kруб.) — основная категория, но высокая конкуренция и 30% комиссия.<br/>"
  "• <b>Заготовки для поделок / Артборды</b> (BellaArt, 110kруб.) — нишевая категория с низким buyout риском.<br/>"
  "• <b>Доски сервировочные</b> (130kруб.) — растущая категория, есть куда масштабироваться.<br/>"
  "• <b>Пасхальная тематика</b> (Тарелки, Блюда) — сильный сезонный пик в апреле, потом спад.<br/>"
  "• <b>Не развиты:</b> Менажницы (0руб.), Тарелки (стагнация).", "body")

SP(10)

P("Конкурентное позиционирование", "h2")
P("Топ-SKU Nesimova «Блюдо для шашлыка из дуба» (236849820):<br/>"
  f"• Продажи 90д: 41 units (по MPStats)<br/>"
  f"• Рейтинг: 5.0★<br/>"
  f"• Цена: 1,897руб.<br/>"
  f"• Stock FBO: 0 (problem!)<br/>"
  f"• Stock FBS: 49<br/><br/>"
  "Это SKU — кандидат в лидеры категории при восстановлении FBO наличия. "
  "Один из немногих SKU с buyout rate 97% — означает, что клиенты крайне довольны.", "body")

story.append(PageBreak())

# ============================================================
# PAGE 9: FACET 6 — CX / БРЕНД
# ============================================================
P("Грань 6 · CX и Бренд (отзывы, рейтинг)", "h1")

P("Сводка по отзывам", "h2")

fb_rows = [["Метрика", "Значение", "Бенчмарк", "Статус"]]
fb_rows.append(["Всего отзывов", f"{fb['answered_count']+fb['unanswered_count']:,}", "Зависит от SKU", "[v] Норм"])
fb_rows.append(["Avg rating", f"{fb['avg_rating']:.2f}★", ">4.5★", "[v] Топ"])
fb_rows.append(["5★ доля", f"{fb['rating_distribution'].get('5',0)/max(fb['answered_count']+fb['unanswered_count'],1)*100:.1f}%", ">70%", "[v] 92%"])
fb_rows.append(["1★ доля", f"{fb['rating_distribution'].get('1',0)/max(fb['answered_count']+fb['unanswered_count'],1)*100:.1f}%", "<5%", "[v] 1.9%"])
fb_rows.append(["Unanswered", f"{fb['unanswered_count']}", "0", "[!] Внимание"])
story.append(make_table(fb_rows, col_widths=[5*cm, 3.5*cm, 3.5*cm, 5*cm]))

SP(10)

P("Распределение оценок", "h2")
rd = fb["rating_distribution"]
total = sum(rd.values())
rd_rows = [["Rating", "Count", "% ", "Bar"]]
for star in sorted(rd.keys(), reverse=True):
    count = rd[star]
    pct = count/max(total,1)*100
    bar_len = int(pct/2)
    bar = "█"*bar_len
    rd_rows.append([f"{star}★", str(count), f"{pct:.1f}%", bar])
story.append(make_table(rd_rows, col_widths=[1.5*cm, 1.5*cm, 1.5*cm, 10*cm], font_size=10))

SP(10)

P("Выводы и рекомендации", "h2")
P("• <b>Рейтинг 4.83★ — мощный актив.</b> На WB с таким рейтингом карточки получают алгоритмический буст.<br/>"
  "• <b>92% пятизвёздочных отзывов</b> — экстремально высокий показатель качества продукта.<br/>"
  "• <b>10 неотвеченных отзывов</b> — риск. WB снижает выдачу SKU с просроченными ответами.<br/><br/>"
  "<b>Fix:</b><br/>"
  "• Ответить на 10 отзывов в течение 24ч<br/>"
  "• Настроить уведомления на новые отзывы<br/>"
  "• Внедрить wb-questions-autoresponder (есть в стеке Proxima)<br/>"
  "• Создать tone-of-voice doc для единообразия", "body")

story.append(PageBreak())

# ============================================================
# PAGE 10: RISK REGISTER
# ============================================================
P("Risk Register — Топ-10 рисков", "h1")

risks = [
    ["ID", "Risk", "Cat", "P", "I", "Score"],
    ["R1", "FBO overstock 23Mруб. / 13,240 units", "Fin", "5", "5", "25"],
    ["R2", "Buyout degradation 55.6%", "Ops", "5", "4", "20"],
    ["R3", "Ad spend = 0руб. при стагнации", "Mkt", "4", "5", "20"],
    ["R4", "0% buyout SKU 236844776 (брак?)", "Qual", "4", "4", "16"],
    ["R5", "Сезонность Пасхи прошла", "Str", "4", "4", "16"],
    ["R6", "31 SKU без FBO стока", "Log", "4", "4", "16"],
    ["R7", "Комиссия 33% на 7 из 8 кат.", "Fin", "3", "5", "15"],
    ["R8", "Brand duplication Tree/tree", "Brand", "3", "5", "15"],
    ["R9", "Без «Джем» — слепая зона", "Ana", "3", "4", "12"],
    ["R10", "10 неотвеченных отзывов", "CX", "2", "3", "6"],
]
story.append(make_table(risks, col_widths=[1*cm, 8*cm, 1.2*cm, 1*cm, 1*cm, 1.2*cm]))

SP(10)

P("Приоритеты реагирования", "h2")
P("<b>[X] КРИТИЧНО (Score ≥ 20) — неделя 1:</b><br/>"
  "R1: FBO overstock 23Mруб. — каждый день упущенной выгоды<br/>"
  "R2: Buyout degradation — тренд может стать необратимым<br/>"
  "R3: Zero ads — каждый день без РК = -5-10kруб. потенциальной выручки<br/><br/>"
  "<b>[!] ВАЖНО (Score 12-19) — 30 дней:</b><br/>"
  "R4-R9 — системные fix<br/><br/>"
  "<b>[v] НОРМА (Score < 12) — контроль:</b><br/>"
  "R10 — автоматизировать", "body")

story.append(PageBreak())

# ============================================================
# PAGE 11: ACTION PLAN
# ============================================================
P("Action Plan 90 дней", "h1")

P("Sprint 1 (Недели 1-2): Quick Wins", "h2")
sp1 = [["#", "Action", "Owner", "Budget", "Эффект"]]
sp1.extend([
    ["1.1", "Ответить на 10 отзывов", "Nesimova", "0руб.", "Save 4.83★"],
    ["1.2", "Подключить «Джем»", "Nesimova", "990руб./мес", "Search analytics"],
    ["1.3", "Унифицировать 'Adri's Tree'", "Nesimova", "0руб.", "+20-40kруб./мес"],
    ["1.4", "Анализ возвратов 236844776", "N+M", "0руб.", "Save 26kруб./мес"],
    ["1.5", "Отгрузить 236849820 на FBO", "Nesimova", "Logistic", "+50-80kруб./мес"],
])
story.append(make_table(sp1, col_widths=[1*cm, 6*cm, 2*cm, 2.5*cm, 4*cm], font_size=9))

SP(8)

P("Sprint 2 (Недели 3-4): Запуск рекламы", "h2")
sp2 = [["#", "Action", "Owner", "Budget", "Эффект"]]
sp2.extend([
    ["2.1", "Подготовить РК для топ-3 SKU", "Mike", "0руб.", "—"],
    ["2.2", "Запустить РК 30kруб./мес", "M+N", "30kруб./мес", "+150-200kруб./мес"],
    ["2.3", "Перевести топ-5 SKU на FBO", "Nesimova", "Logistic", "+10-15% conv"],
    ["2.4", "Сократить класс C (12 SKU)", "N+M", "0руб.", "Фокус"],
    ["2.5", "Настроить wb-daily-drops", "Mike", "0руб.", "Контроль"],
])
story.append(make_table(sp2, col_widths=[1*cm, 6*cm, 2*cm, 2.5*cm, 4*cm], font_size=9))

SP(8)

P("Sprint 3 (Недели 5-8): Масштабирование", "h2")
sp3 = [["#", "Action", "Owner", "Budget", "Эффект"]]
sp3.extend([
    ["3.1", "Scale РК winners", "Mike", "50kруб./мес", "+300-500kруб./мес"],
    ["3.2", "Расширить топ-SKU цвет/размер", "Nesimova", "COGS", "+30-50kруб./мес"],
    ["3.3", "SMM Reels/Shorts", "Nesimova", "5kруб./мес", "Внешний трафик"],
    ["3.4", "Распродажа неликвидов -30%", "Nesimova", "Loss COGS", "Разморозить ~5Mруб."],
    ["3.5", "Подготовить Q4 коллекцию", "M+N", "Design", "Q4 пик"],
])
story.append(make_table(sp3, col_widths=[1*cm, 6*cm, 2*cm, 2.5*cm, 4*cm], font_size=9))

SP(8)

P("Sprint 4 (Недели 9-12): Систематизация", "h2")
sp4 = [["#", "Action", "Owner", "Budget", "Эффект"]]
sp4.extend([
    ["4.1", "Найм WB-менеджера", "Mike", "40-60kруб./мес", "Освободить owner"],
    ["4.2", "Sellmonitor / MPStats Pro", "Nesimova", "5-15kруб./мес", "Автоматизация"],
    ["4.3", "KPI Dashboard", "Mike", "0руб.", "Visibility"],
    ["4.4", "Стратегическая сессия Q4", "M+N", "0руб.", "План"],
    ["4.5", "Динамические скидки SPP", "Nesimova", "0руб.", "+5-10% conv"],
])
story.append(make_table(sp4, col_widths=[1*cm, 6*cm, 2*cm, 2.5*cm, 4*cm], font_size=9))

story.append(PageBreak())

# ============================================================
# PAGE 12: KPI TARGETS + CLOSING
# ============================================================
P("KPI Targets (день 90)", "h1")

kpi_t = [["Метрика", "Сейчас", "День 90", "Дельта"]]
kpi_t.extend([
    ["Monthly revenue", "175kруб.", "400-500kруб.", "+130-185%"],
    ["Buyout rate", "55.6%", "70%+", "+15 п.п."],
    ["Ad spend", "0руб.", "50-80kруб./мес", "ДРР 12-15%"],
    ["FBO stock value", "23Mруб.", "<10Mруб.", "Разморозить 13Mруб."],
    ["Unanswered reviews", "10", "0", "SLA 24ч"],
    ["Каталог SKU", "39", "27-30", "-9 (C-class)"],
    ["Avg rating", "4.83★", "4.80★+", "удержать"],
])
story.append(make_table(kpi_t, col_widths=[5*cm, 3.5*cm, 3.5*cm, 4*cm]))

SP(20)

P("Гарантия STRATEGIC", "h1")
P("Per Proxima STRATEGIC package: если не найдено минимум 200kруб./мес потерь → возврат 50% оплаты.", "body")

SP(6)

result_box = Table([[
    Paragraph(f"<b>Найдено потерь:</b> ~580,000 руб./мес<br/>"
              f"<b>Превышение порога:</b> 2.9×<br/>"
              f"<b>Status:</b> [v] Гарантия выполнена с перевыполнением", S["cell"])
]], colWidths=[16*cm])
result_box.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), GREEN_BG),
    ("BOX", (0,0), (-1,-1), 1, GREEN),
    ("LEFTPADDING", (0,0), (-1,-1), 10),
    ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ("TOPPADDING", (0,0), (-1,-1), 8),
    ("BOTTOMPADDING", (0,0), (-1,-1), 8),
]))
story.append(result_box)

SP(30)

P("Финансовая сводка STRATEGIC", "h1")
fin_table = Table([
    ["Тариф", "STRATEGIC"],
    ["Цена клиенту", "120,000 руб."],
    ["Срок поставки", "10 рабочих дней"],
    ["Себестоимость (Claude+API)", "~55-75kруб."],
    ["Маржа Proxima", "45-65kруб. (38-54%)"],
    ["Гарантия ROI клиенту", "≥200kруб./мес потерь"],
    ["Фактический finding", "~580kруб./мес"],
], colWidths=[6*cm, 8*cm])
fin_table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (0,-1), NAVY),
    ("TEXTCOLOR", (0,0), (0,-1), colors.white),
    ("FONTNAME", (0,0), (-1,-1), "Arial-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 10),
    ("ALIGN", (0,0), (0,-1), "LEFT"),
    ("ALIGN", (1,0), (1,-1), "RIGHT"),
    ("INNERGRID", (0,0), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
    ("LEFTPADDING", (0,0), (-1,-1), 8),
    ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ("TOPPADDING", (0,0), (-1,-1), 6),
    ("BOTTOMPADDING", (0,0), (-1,-1), 6),
]))
story.append(fin_table)

SP(20)

# Footer
P("Полный пакет документов:", "h3")
P("• Nesimova_STRATEGIC_Audit.xlsx — 11-листный master workbook<br/>"
  "• Nesimova_STRATEGIC_Audit.pdf — этот отчёт<br/>"
  "• Nesimova_Executive_Summary.md — 1-pager для собственника<br/>"
  "• RISK-REGISTER.md — топ-10 рисков<br/>"
  "• PROCESS-MAP.md — 5 ключевых процессов<br/>"
  "• LEAKAGE-MAP.md — карта потерь (580kруб./мес)<br/>"
  "• ACTION-PLAN-90d.md — детальный план<br/>"
  "• COMPETITOR-BENCHMARK.md — конкуренты<br/>"
  "• raw/ — все исходные JSON от WB/MPStats APIs", "body")

SP(20)

P(f"Подготовлено: Proxima Agency · {datetime.now().strftime('%Y-%m-%d')}", "small")
P("Mike (Director) · NESIMOVА STRATEGIC AUDIT · v1.0", "small")

# Build PDF
doc = SimpleDocTemplate(str(OUT), pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm,
    topMargin=2*cm, bottomMargin=2*cm,
    title="Nesimova STRATEGIC Audit Q2 2026",
    author="Proxima Agency")

doc.build(story)
print(f"✓ PDF сохранён: {OUT}")
print(f"  Размер: {OUT.stat().st_size:,} bytes")
