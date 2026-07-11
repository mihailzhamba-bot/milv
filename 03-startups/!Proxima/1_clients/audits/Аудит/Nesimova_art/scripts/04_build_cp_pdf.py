#!/usr/bin/env python3
"""Nesimova Commercial Proposal — PDF Builder (5-7 pages)."""
import json
from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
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
OUT = AUDIT_DIR / "reports" / "Nesimova_Commercial_Proposal.pdf"

NAVY = colors.HexColor("#1a2332")
SLATE = colors.HexColor("#2d4356")
RED = colors.HexColor("#B71C1C")
GREEN = colors.HexColor("#1B5E20")
YELLOW = colors.HexColor("#F57F17")
GOLD = colors.HexColor("#B8860B")
GRAY = colors.HexColor("#595959")
LIGHT = colors.HexColor("#f6f8fa")
RED_BG = colors.HexColor("#FFEBEE")
GREEN_BG = colors.HexColor("#E8F5E9")
GOLD_BG = colors.HexColor("#FFF8DC")

ss = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Arial-Bold", fontSize=32, textColor=NAVY, alignment=TA_LEFT, spaceAfter=4),
    "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Arial", fontSize=14, textColor=GOLD, alignment=TA_LEFT, spaceAfter=20),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Arial-Bold", fontSize=18, textColor=NAVY, alignment=TA_LEFT, spaceBefore=14, spaceAfter=10),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Arial-Bold", fontSize=13, textColor=SLATE, spaceBefore=12, spaceAfter=6),
    "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontName="Arial-Bold", fontSize=11, textColor=NAVY, spaceBefore=8, spaceAfter=4),
    "body": ParagraphStyle("body", parent=ss["Normal"], fontName="Arial", fontSize=10, textColor=colors.black, alignment=TA_JUSTIFY, spaceAfter=6, leading=14),
    "small": ParagraphStyle("small", parent=ss["Normal"], fontName="Arial-Oblique", fontSize=8, textColor=GRAY),
    "quote": ParagraphStyle("quote", parent=ss["Normal"], fontName="Arial-Oblique", fontSize=11, textColor=NAVY, alignment=TA_LEFT, leftIndent=12, rightIndent=12, spaceAfter=8, spaceBefore=8),
    "cell": ParagraphStyle("cell", parent=ss["Normal"], fontName="Arial", fontSize=9, leading=11),
    "cell_b": ParagraphStyle("cell_b", parent=ss["Normal"], fontName="Arial-Bold", fontSize=9, leading=11),
    "cell_w": ParagraphStyle("cell_w", parent=ss["Normal"], fontName="Arial-Bold", fontSize=9, textColor=colors.white, alignment=TA_CENTER, leading=11),
}

story = []
def P(t, s="body"): story.append(Paragraph(t, S[s]))
def SP(h=8): story.append(Spacer(1, h))

def table(data, widths=None, header_bg=NAVY, zebra=True, font_size=9):
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0,0), (-1,0), header_bg),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("FONTNAME", (0,0), (-1,0), "Arial-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("ALIGN", (0,0), (-1,0), "CENTER"),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#d0d7de")),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ]
    if zebra:
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0,i), (-1,i), LIGHT))
    t.setStyle(TableStyle(style))
    return t

# ============================================================
# PAGE 1: COVER + TL;DR
# ============================================================
P("Proxima Retainer", "title")
P("Коммерческое предложение · Nesimova", "subtitle")

P(f"<b>Кому:</b> ИП Степанян Лерник Арменакович<br/>"
  f"<b>Бренды:</b> Adri's Tree · BellaArt<br/>"
  f"<b>От:</b> Mike, Director — Proxima Agency<br/>"
  f"<b>Дата:</b> {datetime.now().strftime('%Y-%m-%d')}<br/>"
  f"<b>Действует до:</b> 2026-08-01", "body")

SP(16)

# Hero box — main offer
hero = Table([[
    Paragraph(
        '<font color="white" size="11"><b>Proxima Retainer STANDARD</b></font><br/>'
        '<font color="white" size="22"><b>125,000 руб./мес</b></font><br/><br/>'
        '<font color="white" size="10">Вы инвестируете 125kруб./мес.</font><br/>'
        '<font color="white" size="10">Мы возвращаем 200,000–300,000 руб./мес доп. выручки.</font><br/>'
        '<font color="white" size="10"><b>Net upside: +75,000–175,000 руб./мес.</b></font>',
        S["body"])
]], colWidths=[16*cm])
hero.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("LEFTPADDING", (0,0), (-1,-1), 16),
    ("RIGHTPADDING", (0,0), (-1,-1), 16),
    ("TOPPADDING", (0,0), (-1,-1), 14),
    ("BOTTOMPADDING", (0,0), (-1,-1), 14),
]))
story.append(hero)

SP(16)

P("Ситуация сейчас", "h2")
P("По итогам STRATEGIC аудита Q2 2026 — нашли серьёзные точки роста. "
  "Все цифры ниже — реальные, из WB financial report (3,457 операций за 90 дней) и MPStats.", "body")

SP(6)

# Key metrics box
metrics = [
    [Paragraph("Метрика", S["cell_w"]), Paragraph("Значение", S["cell_w"]), Paragraph("Статус", S["cell_w"])],
    [Paragraph("Gross revenue 90д", S["cell_b"]), Paragraph("700,171 руб.", S["cell_b"]), Paragraph("Микро-объём", S["cell"])],
    [Paragraph("Net to seller Q2 (реальные деньги)", S["cell_b"]), Paragraph("340,168 руб.", S["cell_b"]), Paragraph("49% от gross", S["cell"])],
    [Paragraph("Avg rating", S["cell_b"]), Paragraph("4.83★ (1,771 отзывов)", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>[v] Топ</b></font>', S["cell"])],
    [Paragraph("FBO overstock", S["cell_b"]), Paragraph("23.3Mруб. заморожено", S["cell_b"]), Paragraph('<font color="#B71C1C"><b>[X] Критично</b></font>', S["cell"])],
    [Paragraph("Ad spend Q2", S["cell_b"]), Paragraph("0 руб.", S["cell_b"]), Paragraph('<font color="#B71C1C"><b>[X] Нет рекламы</b></font>', S["cell"])],
    [Paragraph("<b>Найдено потерь (всего)</b>", S["cell_b"]), Paragraph("<b>~580,000 руб./мес</b>", S["cell_b"]), Paragraph('<font color="#B71C1C"><b>[X] 2.9× гарантии</b></font>', S["cell"])],
]
story.append(table(metrics, widths=[6*cm, 5*cm, 5*cm]))

SP(12)

P("Где теряете деньги (топ-5)", "h2")
leak = [
    [Paragraph("Канал потерь", S["cell_w"]), Paragraph("руб./мес", S["cell_w"])],
    [Paragraph("Замороженный капитал в FBO (23.3Mруб.)", S["cell"]), Paragraph("150,000", S["cell_b"])],
    [Paragraph("Упущенная выручка от 0руб. ad spend", S["cell"]), Paragraph("200,000", S["cell_b"])],
    [Paragraph("Упущенная выручка от OOS топ-SKU 236849820", S["cell"]), Paragraph("80,000", S["cell_b"])],
    [Paragraph("Brand duplication 'Tree' / 'tree'", S["cell"]), Paragraph("30,000", S["cell_b"])],
    [Paragraph("Возвраты выше нормы + низкий чек", S["cell"]), Paragraph("120,000", S["cell_b"])],
]
story.append(table(leak, widths=[12*cm, 4*cm]))

story.append(PageBreak())

# ============================================================
# PAGE 2: WHAT WE OFFER + ROI
# ============================================================
P("Что мы предлагаем", "h1")

P("Proxima Retainer STANDARD — 125,000 руб./мес · 6 месяцев", "h2")

P("<b>Срок старта:</b> минимально 3 месяца (стартовый контрак)<br/>"
  "<b>Рекомендуемая длительность:</b> 6 месяцев (для Q4 strategy)<br/>"
  "<b>Формат:</b> удалённо, еженедельные sync, daily-брифинги", "body")

SP(8)

P("Что входит в retainer", "h2")

scope = [
    [Paragraph("Блок", S["cell_w"]), Paragraph("Что делаем", S["cell_w"]), Paragraph("Частота", S["cell_w"])],
    [Paragraph(" Daily Monitoring", S["cell_b"]), Paragraph("Утренний брифинг по продажам/просадкам/остаткам", S["cell"]), Paragraph("Ежедневно", S["cell"])],
    [Paragraph(" РК-менеджмент", S["cell_b"]), Paragraph("Старт, оптимизация, масштабирование РК на топ-SKU", S["cell"]), Paragraph("Ежедневно", S["cell"])],
    [Paragraph(" Финанс контроль", S["cell_b"]), Paragraph("P&L по SKU, маржа, ROI, ДРР", S["cell"]), Paragraph("Еженедельно", S["cell"])],
    [Paragraph(" Stocks & Replenishment", S["cell_b"]), Paragraph("Контроль FBO/FBS, предупреждение OOS, ABC", S["cell"]), Paragraph("Еженедельно", S["cell"])],
    [Paragraph(" CX & Отзывы", S["cell_b"]), Paragraph("Ответы (SLA 24ч), мониторинг рейтинга", S["cell"]), Paragraph("Ежедневно", S["cell"])],
    [Paragraph(" SEO & Контент", S["cell_b"]), Paragraph("Оптимизация карточек, A/B тесты обложек", S["cell"]), Paragraph("По плану", S["cell"])],
    [Paragraph(" Strategy Review", S["cell_b"]), Paragraph("1ч sync с собственником, корректировка плана", S["cell"]), Paragraph("Еженедельно", S["cell"])],
    [Paragraph(" Отчётность", S["cell_b"]), Paragraph("Performance dashboard + executive summary", S["cell"]), Paragraph("Еженедельно", S["cell"])],
    [Paragraph(" Q4 Preparation", S["cell_b"]), Paragraph("Подготовка коллекции к сезонному пику", S["cell"]), Paragraph("С месяца 2", S["cell"])],
]
story.append(table(scope, widths=[4*cm, 9*cm, 3*cm]))

SP(14)

# ROI table
P("ROI расчёт для Nesimova", "h2")

roi = [
    [Paragraph("Метрика", S["cell_w"]), Paragraph("Без retainer", S["cell_w"]), Paragraph("С retainer", S["cell_w"])],
    [Paragraph("Monthly revenue (текущий темп)", S["cell"]), Paragraph("175,000 руб.", S["cell"]), Paragraph("175,000 руб.", S["cell"])],
    [Paragraph("РК (запуск)", S["cell"]), Paragraph("0", S["cell"]), Paragraph('<font color="#1B5E20"><b>+150,000 руб.</b></font>', S["cell"])],
    [Paragraph("FBO replenishment топ-SKU", S["cell"]), Paragraph("0", S["cell"]), Paragraph('<font color="#1B5E20"><b>+80,000 руб.</b></font>', S["cell"])],
    [Paragraph("Brand unify (после 2 мес)", S["cell"]), Paragraph("0", S["cell"]), Paragraph('<font color="#1B5E20"><b>+30,000 руб.</b></font>', S["cell"])],
    [Paragraph("Распродажа неликвидов (cash)", S["cell"]), Paragraph("0", S["cell"]), Paragraph("+1,000,000 руб. (ед.)", S["cell"])],
    [Paragraph("<b>Доп revenue/мес</b>", S["cell_b"]), Paragraph("<b>0</b>", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>+260,000 руб.</b></font>', S["cell_b"])],
    [Paragraph("− Retainer Proxima", S["cell"]), Paragraph("0", S["cell"]), Paragraph("-125,000 руб.", S["cell"])],
    [Paragraph("− Доп budget на РК", S["cell"]), Paragraph("0", S["cell"]), Paragraph("-30,000 руб.", S["cell"])],
    [Paragraph("<b>NET UPSIDE / МЕСЯЦ</b>", S["cell_b"]), Paragraph("<b>0</b>", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>+105,000 руб.</b></font>', S["cell_b"])],
]
story.append(table(roi, widths=[6*cm, 4*cm, 6*cm]))

SP(10)

P("<b>За 6 месяцев:</b> +630,000 руб. net + 1,000,000 руб. размороженного капитала = <b>~1.6Mруб. общего upside</b>", "body")
P("<b>ROI на retainer:</b> 108%", "h3")

story.append(PageBreak())

# ============================================================
# PAGE 3: GUARANTEE + ROADMAP
# ============================================================
P("Гарантия", "h1")

SP(8)

guarantee = Table([[
    Paragraph(
        '<font color="#1B5E20" size="11"><b> Performance Guarantee</b></font><br/><br/>'
        '<font color="black" size="11">Если по итогам <b>60 дней retainer</b> мы не вышли на <b>+100,000 руб./мес additional revenue</b> —<br/>'
        '<b>следующий месяц бесплатно.</b></font><br/><br/>'
        '<font size="9" color="#595959"><i>Условия: соблюдение наших рекомендаций по закупкам и контенту, своевременная отгрузка на FBO по плану, бюджет на РК ≥ 30,000 руб./мес.</i></font>',
        S["body"])
]], colWidths=[16*cm])
guarantee.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), GREEN_BG),
    ("BOX", (0,0), (-1,-1), 1.5, GREEN),
    ("LEFTPADDING", (0,0), (-1,-1), 14),
    ("RIGHTPADDING", (0,0), (-1,-1), 14),
    ("TOPPADDING", (0,0), (-1,-1), 12),
    ("BOTTOMPADDING", (0,0), (-1,-1), 12),
]))
story.append(guarantee)

SP(16)

P("Roadmap 90 дней", "h1")

P("Sprint 1 (Недели 1-2) — Quick Wins · Investment: ~30kруб. · Эффект: +50-80kруб./мес", "h2")
P("[v] Ответить на 10 необработанных отзывов<br/>"
  "[v] Подключить подписку «Джем» (990руб./мес — за счёт клиента)<br/>"
  "[v] Унифицировать бренд 'Adri's Tree' во всех карточках<br/>"
  "[v] Анализ возвратов SKU 236844776 (0% buyout)<br/>"
  "[v] Срочно отгрузить топ-SKU 236849820 на FBO", "body")

SP(8)

P("Sprint 2 (Недели 3-4) — РК-запуск · Investment: 30kруб. ad · Эффект: +150-200kруб./мес", "h2")
P(" Подготовка РК кампаний для топ-3 SKU<br/>"
  " Запуск с дневным бюджетом 1,000руб./SKU<br/>"
  " Перевод топ-5 SKU на FBO<br/>"
  " Сокращение ассортимента (вывод C-класса)<br/>"
  " Настройка daily monitoring", "body")

SP(8)

P("Sprint 3 (Недели 5-8) — Масштабирование · Investment: 50kруб. ad · Эффект: +300-500kруб./мес", "h2")
P(" Scale РК-winners, kill losers<br/>"
  " Расширение топ-SKU цвет/размер<br/>"
  " SMM Reels/Shorts с продуктом<br/>"
  " Распродажа неликвидов -30%<br/>"
  " Подготовка осенне-зимней коллекции", "body")

SP(8)

P("Sprint 4 (Недели 9-12) — Систематизация", "h2")
P(" Найм WB-менеджера (с нашей поддержкой)<br/>"
  " Автоматизация (Sellmonitor / MPStats Pro)<br/>"
  " KPI Dashboard<br/>"
  " Динамические скидки SPP", "body")

story.append(PageBreak())

# ============================================================
# PAGE 4: PACKAGES + TEAM
# ============================================================
P("Опции контракта", "h1")

SP(6)

packages = [
    [Paragraph("Опция", S["cell_w"]), Paragraph("Срок", S["cell_w"]), Paragraph("Цена", S["cell_w"]), Paragraph("Что входит", S["cell_w"])],
    [Paragraph("MINI", S["cell_b"]), Paragraph("3 мес", S["cell_b"]), Paragraph("80,000 руб./мес", S["cell_b"]),
     Paragraph("Daily monitoring + РК + CX. Без Q4 prep.", S["cell"])],
    [Paragraph('<font color="#B8860B"><b>STANDARD * </b></font>', S["cell_b"]), Paragraph("6 мес", S["cell_b"]), Paragraph('<font color="#B8860B"><b>125,000 руб./мес</b></font>', S["cell_b"]),
     Paragraph("<b>Всё из MINI + Q4 strategy + brand build + team hire</b>", S["cell"])],
    [Paragraph("PREMIUM", S["cell_b"]), Paragraph("12 мес", S["cell_b"]), Paragraph("180,000 руб./мес", S["cell_b"]),
     Paragraph("Всё из STANDARD + content + influencers + priority", S["cell"])],
    [Paragraph("PILOT (Trial)", S["cell_b"]), Paragraph("1 мес", S["cell_b"]), Paragraph("125,000 руб.", S["cell_b"]),
     Paragraph("Полный retainer на 1 месяц. Если не зайдёт — расходимся.", S["cell"])],
]
story.append(table(packages, widths=[3*cm, 1.5*cm, 3*cm, 8.5*cm]))

SP(12)

# Recommended box
rec = Table([[
    Paragraph(
        '<font color="#1a2332" size="11"><b>*  Рекомендация: STANDARD Retainer 6 мес × 125,000 руб./мес</b></font><br/><br/>'
        '<font size="9">3 месяца — слишком мало для Q4 strategy.<br/>'
        '12 месяцев — рискованно для первого контракта.<br/>'
        '<b>6 месяцев — оптимально</b>: Sprint 1-4 + peaks Q4 (сент-дек).</font>',
        S["body"])
]], colWidths=[16*cm])
rec.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), GOLD_BG),
    ("BOX", (0,0), (-1,-1), 1.5, GOLD),
    ("LEFTPADDING", (0,0), (-1,-1), 14),
    ("RIGHTPADDING", (0,0), (-1,-1), 14),
    ("TOPPADDING", (0,0), (-1,-1), 10),
    ("BOTTOMPADDING", (0,0), (-1,-1), 10),
]))
story.append(rec)

SP(14)

P("Оплата", "h2")
P("• Ежемесячно, предоплата за 1 месяц<br/>"
  "• <b>Скидка 10%</b> при оплате 3+ месяцев вперёд (экономия 37,500 руб.)<br/>"
  "• <b>Скидка 15%</b> при оплате 6 месяцев вперёд (экономия <b>112,500 руб.</b>)", "body")

SP(14)

P("Команда Proxima на проекте", "h1")

team = [
    [Paragraph("Роль", S["cell_w"]), Paragraph("Кто", S["cell_w"]), Paragraph("Время/нед", S["cell_w"])],
    [Paragraph("Strategic Lead", S["cell_b"]), Paragraph("Mike (Director)", S["cell"]), Paragraph("4-6 ч", S["cell"])],
    [Paragraph("WB Operations", S["cell_b"]), Paragraph("Аналитик Proxima", S["cell"]), Paragraph("8-12 ч", S["cell"])],
    [Paragraph("РК-специалист", S["cell_b"]), Paragraph("Performance-менеджер", S["cell"]), Paragraph("4-6 ч", S["cell"])],
    [Paragraph("Content / SEO", S["cell_b"]), Paragraph("Контент-менеджер", S["cell"]), Paragraph("2-4 ч", S["cell"])],
    [Paragraph("Backup", S["cell_b"]), Paragraph("Кристина (Ops Director)", S["cell"]), Paragraph("по необх.", S["cell"])],
]
story.append(table(team, widths=[4*cm, 7*cm, 5*cm]))

SP(10)

P("Команда работает в Telegram-чате с клиентом + еженедельный Zoom sync.", "small")

story.append(PageBreak())

# ============================================================
# PAGE 5: COMPARE + NEXT STEPS
# ============================================================
P("Сравнение с альтернативами", "h1")

comp = [
    [Paragraph("", S["cell_w"]),
     Paragraph('<font color="white"><b>Proxima STANDARD</b></font>', S["cell_w"]),
     Paragraph("Шольчев", S["cell_w"]),
     Paragraph("WebCanape", S["cell_w"]),
     Paragraph("Сам-ль", S["cell_w"])],
    [Paragraph("Цена/мес", S["cell_b"]), Paragraph("125kруб.", S["cell"]), Paragraph("200-300kруб.", S["cell"]), Paragraph("50-80kруб.", S["cell"]), Paragraph("0 (60-80ч работы)", S["cell"])],
    [Paragraph("Глубина", S["cell_b"]), Paragraph("Premium", S["cell"]), Paragraph("Premium", S["cell"]), Paragraph("Базовая", S["cell"]), Paragraph("Зависит", S["cell"])],
    [Paragraph("РК-менеджмент", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>[v]</b></font>', S["cell"]), Paragraph('<font color="#1B5E20"><b>[v]</b></font>', S["cell"]), Paragraph("❌", S["cell"]), Paragraph("Отд. подрядчик", S["cell"])],
    [Paragraph("Strategy consulting", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>[v]</b></font>', S["cell"]), Paragraph('<font color="#1B5E20"><b>[v]</b></font>', S["cell"]), Paragraph("❌", S["cell"]), Paragraph("❌", S["cell"])],
    [Paragraph("Q4 prep", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>[v]</b></font>', S["cell"]), Paragraph("💲 доплата", S["cell"]), Paragraph("❌", S["cell"]), Paragraph("Своя агентия", S["cell"])],
    [Paragraph("Гарантия ROI", S["cell_b"]), Paragraph('<font color="#1B5E20"><b>[v] 60 дней</b></font>', S["cell"]), Paragraph("❌", S["cell"]), Paragraph("❌", S["cell"]), Paragraph("—", S["cell"])],
]
story.append(table(comp, widths=[3.5*cm, 3.5*cm, 3*cm, 3*cm, 3*cm]))

SP(10)

P("Вывод:", "h3")
P("Proxima STANDARD — единственный пакет с гарантией ROI на рынке для микро/mid-market WB-селлеров. "
  "При 125kруб./мес вы получаете comparable depth к Шольчеву (200-300kруб./мес) + performance guarantee.", "body")

SP(16)

P("Next Steps", "h1")

ns = [
    [Paragraph("Шаг", S["cell_w"]), Paragraph("Когда", S["cell_w"]), Paragraph("Действие", S["cell_w"])],
    [Paragraph("1", S["cell_b"]), Paragraph("Сегодня", S["cell_b"]), Paragraph("Решение по КП. Изучить. Задать вопросы (call 30 мин — бесплатно).", S["cell"])],
    [Paragraph("2", S["cell_b"]), Paragraph("На неделе", S["cell_b"]), Paragraph("Подписание договора. Предоплата 1 месяца (125,000 руб.). Onboarding — 24ч.", S["cell"])],
    [Paragraph("3", S["cell_b"]), Paragraph("С недели 1", S["cell_b"]), Paragraph("Активная работа. Sprint 1 запущен. Daily брифинги. Еженедельные sync.", S["cell"])],
]
story.append(table(ns, widths=[1*cm, 3*cm, 12*cm]))

SP(20)

# Closing
closing = Table([[
    Paragraph(
        '<font color="white" size="10"><b>Respect the data. We do.</b></font><br/><br/>'
        '<font color="white" size="9">Это КП основано на реальных данных вашего кабинета WB за Q2 2026.<br/>'
        'Не на общих рассуждениях. Не на «у нас есть опыт». На ваших цифрах:<br/>'
        '<b>700kруб. revenue · 23Mруб. overstock · 580kруб./мес потерь.</b></font><br/><br/>'
        '<font color="white" size="9"><i>Если мы не сможем вернуть вам хотя бы 125kруб./мес —<br/>'
        'мы не заслуживаем ваших денег.</i></font><br/><br/>'
        '<font color="white" size="10"><b>— Mike, Proxima</b></font>',
        S["body"])
]], colWidths=[16*cm])
closing.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), NAVY),
    ("LEFTPADDING", (0,0), (-1,-1), 16),
    ("RIGHTPADDING", (0,0), (-1,-1), 16),
    ("TOPPADDING", (0,0), (-1,-1), 14),
    ("BOTTOMPADDING", (0,0), (-1,-1), 14),
]))
story.append(closing)

SP(16)

P("Контакты", "h1")
P("<b>Mike</b> — Director, Proxima Agency<br/>"
  "Telegram: <b>@mikezhamba</b><br/>"
  "Email: mike@proxima.agency<br/>"
  "Звонок: по договорённости<br/><br/>"
  "<i>Время ответа: 24ч в будни, 48ч в выходные.</i>", "body")

SP(20)

P(f"Документ подготовлен 2026-07-02. Действителен 30 дней до 2026-08-01.", "small")
P("Полный STRATEGIC audit (12 страниц) — отдельно в отчёте Proxima.", "small")

# Build PDF
doc = SimpleDocTemplate(str(OUT), pagesize=A4,
    leftMargin=2*cm, rightMargin=2*cm, topMargin=1.8*cm, bottomMargin=1.8*cm,
    title="Proxima Retainer — Commercial Proposal Nesimova",
    author="Proxima Agency / Mike")

doc.build(story)
print(f"✓ КП PDF сохранён: {OUT}")
print(f"  Размер: {OUT.stat().st_size:,} bytes")
