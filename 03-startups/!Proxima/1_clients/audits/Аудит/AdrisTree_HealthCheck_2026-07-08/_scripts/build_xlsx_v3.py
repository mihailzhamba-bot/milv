#!/usr/bin/env python3
"""FINANCIAL-MODEL.xlsx v3 - core baseline 184k (не 192), сценарии 250/300/350."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import os

wb = openpyxl.Workbook()

# Палитра
BG_WHITE = "FFFFFF"
BG_LIGHT = "F7F5F2"
BG_PHASE_1 = "E8F5E9"
BG_PHASE_2 = "FFF8E1"
BG_PHASE_3 = "FCE4EC"
TEXT_DARK = "1A1A1A"
TEXT_GREY = "555555"
TEXT_LIGHT_GREY = "888888"
ACCENT_GOLD = "B8956A"
GREEN_DARK = "2E7D32"
RED_DARK = "C62828"
YELLOW_DARK = "B58900"
BORDER_GREY = "D5D5D5"

title_font = Font(name='Helvetica Neue', bold=True, size=14, color=TEXT_DARK)
subtitle_font = Font(name='Helvetica Neue', bold=True, size=11, color=ACCENT_GOLD)
header_font = Font(name='Helvetica Neue', bold=True, size=10, color="FFFFFF")
data_font = Font(name='Helvetica Neue', size=10, color=TEXT_DARK)
data_strong = Font(name='Helvetica Neue', size=10, bold=True, color=TEXT_DARK)
data_italic = Font(name='Helvetica Neue', size=9, italic=True, color=TEXT_LIGHT_GREY)
positive_font = Font(name='Helvetica Neue', size=10, bold=True, color=GREEN_DARK)
negative_font = Font(name='Helvetica Neue', size=10, bold=True, color=RED_DARK)
accent_font = Font(name='Helvetica Neue', size=10, bold=True, color=ACCENT_GOLD)

header_fill = PatternFill(start_color="2C3E50", end_color="2C3E50", fill_type="solid")
zebra_light = PatternFill(start_color=BG_LIGHT, end_color=BG_LIGHT, fill_type="solid")
zebra_white = PatternFill(start_color=BG_WHITE, end_color=BG_WHITE, fill_type="solid")
total_fill = PatternFill(start_color=ACCENT_GOLD, end_color=ACCENT_GOLD, fill_type="solid")

thin = Side(border_style="thin", color=BORDER_GREY)
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal='center', vertical='center', wrap_text=True)
left = Alignment(horizontal='left', vertical='center', wrap_text=True)

def H(c):
    c.font = header_font
    c.fill = header_fill
    c.alignment = center
    c.border = border

# Sheet 1
ws = wb.active
ws.title = "AdrisTree Financial Model"
ws.sheet_view.showGridLines = False

ws.merge_cells('A1:F1')
ws['A1'] = "AdrisTree · Финансовая модель · 09.07.2026 (скорректировано после аудита)"
ws['A1'].font = title_font
ws['A1'].fill = zebra_white
ws.row_dimensions[1].height = 30

ws.merge_cells('A2:F2')
ws['A2'] = "Core baseline = 184k₽/мес (без пасхальных). Прогнозы 250/300/350 вместо 280/364/450."
ws['A2'].font = data_italic
ws['A2'].fill = zebra_white

# Assumptions
row = 4
ws.cell(row=row, column=1).value = "ВВОДНЫЕ"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

assumptions = [
    ("Текущая выручка (core)", "184 000 ₽/мес", "Без пасхальных SKU"),
    ("Historical peak (core)", "270 000 ₽/мес", "Q1 2026 без пасхальных"),
    ("Historical peak (с пасх.)", "364 000 ₽/мес", "Не повторится без Q4"),
    ("Базовая маржа", "20%", "От Mike"),
    ("WB commission", "~25%", "Категория Посуда"),
    ("Логистика FBO", "~10%", "Негабарит"),
    ("Замороженный капитал", "22.7M₽ (7.5M dead)", "33% в 16 dead SKU"),
    ("Dead SKU", "16 из 39 (41%)", "0 продаж за 90д"),
]
for i, (label, value, note) in enumerate(assumptions):
    r = row + i
    fill = zebra_light if i % 2 == 0 else zebra_white

    ws.cell(row=r, column=1).value = label
    ws.cell(row=r, column=1).font = data_strong
    ws.cell(row=r, column=1).fill = fill
    ws.cell(row=r, column=1).alignment = left
    ws.cell(row=r, column=1).border = border

    ws.cell(row=r, column=2).value = value
    ws.cell(row=r, column=2).font = accent_font
    ws.cell(row=r, column=2).fill = fill
    ws.cell(row=r, column=2).alignment = center
    ws.cell(row=r, column=2).border = border

    ws.cell(row=r, column=3).value = note
    ws.cell(row=r, column=3).font = data_italic
    ws.cell(row=r, column=3).fill = fill
    ws.cell(row=r, column=3).alignment = left
    ws.cell(row=r, column=3).border = border
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=6)
    for c in range(4, 7):
        ws.cell(row=r, column=c).fill = fill
        ws.cell(row=r, column=c).border = border
row += len(assumptions) + 2

# Pricing
ws.cell(row=row, column=1).value = "PRICING МОДЕЛИ"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

ws.cell(row=row, column=1).value = "Сценарий"
ws.cell(row=row, column=2).value = "Выручка/мес"
ws.cell(row=row, column=3).value = "A: 100k фикс"
ws.cell(row=row, column=4).value = "B: 50k + 15% >200k"
ws.cell(row=row, column=5).value = "C: 15% revshare"
ws.cell(row=row, column=6).value = "Net до Proxima (20%)"
for col in range(1, 7):
    H(ws.cell(row=row, column=col))
ws.row_dimensions[row].height = 32
row += 1

scenarios = [
    ('Текущий core', 184, BG_PHASE_1),
    ('🔴 Conservative', 250, BG_PHASE_2),
    ('🟡 Base', 300, BG_PHASE_3),
    ('🟢 Optimistic', 350, BG_PHASE_1),
]

def calc_fee_a(rev): return 100
def calc_fee_b(rev): return 50 + max(0, (rev - 200) * 0.15)
def calc_fee_c(rev): return rev * 0.15

base_margin = 0.20
results = {}

for i, (scen_name, rev, bg) in enumerate(scenarios):
    fee_a = calc_fee_a(rev)
    fee_b = calc_fee_b(rev)
    fee_c = calc_fee_c(rev)
    net_before = rev * base_margin

    results[scen_name] = {
        'rev': rev, 'fee_a': fee_a, 'fee_b': fee_b, 'fee_c': fee_c,
        'net_a': net_before - fee_a, 'net_b': net_before - fee_b, 'net_c': net_before - fee_c,
    }

    row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")

    ws.cell(row=row, column=1).value = scen_name
    ws.cell(row=row, column=1).font = data_strong
    ws.cell(row=row, column=1).fill = row_fill
    ws.cell(row=row, column=1).alignment = left
    ws.cell(row=row, column=1).border = border

    ws.cell(row=row, column=2).value = f"{rev}k ₽"
    ws.cell(row=row, column=2).font = data_font
    ws.cell(row=row, column=2).fill = row_fill
    ws.cell(row=row, column=2).alignment = center
    ws.cell(row=row, column=2).border = border

    for col, fee in zip([3, 4, 5], [fee_a, fee_b, fee_c]):
        ws.cell(row=row, column=col).value = f"{fee:.0f}k ₽"
        ws.cell(row=row, column=col).font = data_font
        ws.cell(row=row, column=col).fill = row_fill
        ws.cell(row=row, column=col).alignment = center
        ws.cell(row=row, column=col).border = border

    ws.cell(row=row, column=6).value = f"+{net_before:.0f}k ₽"
    ws.cell(row=row, column=6).font = positive_font
    ws.cell(row=row, column=6).fill = row_fill
    ws.cell(row=row, column=6).alignment = center
    ws.cell(row=row, column=6).border = border
    row += 1

row += 1

# Net profit клиента
ws.cell(row=row, column=1).value = "NET PROFIT КЛИЕНТА / МЕС (₽) · маржа 20%"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

ws.cell(row=row, column=1).value = "Сценарий"
ws.cell(row=row, column=2).value = "Выручка"
ws.cell(row=row, column=3).value = "A: 100k фикс"
ws.cell(row=row, column=4).value = "B: Performance"
ws.cell(row=row, column=5).value = "C: Revenue share"
for col in range(1, 6):
    H(ws.cell(row=row, column=col))
row += 1

for i, (scen_name, rev, bg) in enumerate(scenarios):
    r = results[scen_name]
    row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")

    ws.cell(row=row, column=1).value = scen_name
    ws.cell(row=row, column=1).font = data_strong
    ws.cell(row=row, column=1).fill = row_fill
    ws.cell(row=row, column=1).alignment = left
    ws.cell(row=row, column=1).border = border

    ws.cell(row=row, column=2).value = f"{rev}k ₽"
    ws.cell(row=row, column=2).font = data_font
    ws.cell(row=row, column=2).fill = row_fill
    ws.cell(row=row, column=2).alignment = center
    ws.cell(row=row, column=2).border = border

    for col, net in zip([3, 4, 5], [r['net_a'], r['net_b'], r['net_c']]):
        c = ws.cell(row=row, column=col)
        c.value = f"{net:+.0f}k ₽"
        c.font = negative_font if net < 0 else positive_font
        c.fill = row_fill
        c.alignment = center
        c.border = border
    row += 1

row += 1

# Breakeven
ws.cell(row=row, column=1).value = "ТОЧКИ БЕЗУБЫТОЧНОСТИ"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

ws.cell(row=row, column=1).value = "Маржа"
ws.cell(row=row, column=2).value = "A: 100k фикс"
ws.cell(row=row, column=3).value = "B: 50k+15%"
ws.cell(row=row, column=4).value = "C: 15% revshare"
ws.cell(row=row, column=5).value = "Комментарий"
for col in range(1, 6):
    H(ws.cell(row=row, column=col))
row += 1

breakeven_data = [
    (20, "500k₽ (недостижимо)", "399k₽", "Всегда в плюсе", "Даже Optimistic 350k < 500k", RED_DARK),
    (30, "333k₽ (близко к Base)", "133k₽ (всегда)", "Всегда в плюсе", "Marja 30%+ - фикс работает", YELLOW_DARK),
    (40, "250k₽ (Conservative)", "80k₽", "Всегда в плюсе", "Marja 40% = фикс 100k норм", GREEN_DARK),
]
for margin, a, b, c, comment, color in breakeven_data:
    ws.cell(row=row, column=1).value = f"{margin}%"
    ws.cell(row=row, column=1).font = Font(name='Helvetica Neue', size=10, bold=True, color=color)
    ws.cell(row=row, column=1).alignment = center
    ws.cell(row=row, column=1).border = border
    ws.cell(row=row, column=1).fill = zebra_white

    for col, val in zip([2, 3, 4], [a, b, c]):
        ws.cell(row=row, column=col).value = val
        ws.cell(row=row, column=col).font = data_font
        ws.cell(row=row, column=col).alignment = center
        ws.cell(row=row, column=col).border = border
        ws.cell(row=row, column=col).fill = zebra_white

    ws.cell(row=row, column=5).value = comment
    ws.cell(row=row, column=5).font = data_italic
    ws.cell(row=row, column=5).alignment = left
    ws.cell(row=row, column=5).border = border
    ws.cell(row=row, column=5).fill = zebra_white
    row += 1

row += 1

# Sensitivity
ws.cell(row=row, column=1).value = "SENSITIVITY: NET КЛИЕНТА ПРИ РАЗНЫХ МАРЖАХ"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

ws.cell(row=row, column=1).value = "Маржа / Сценарий"
ws.cell(row=row, column=2).value = "Текущий 184k"
ws.cell(row=row, column=3).value = "Conservative 250k"
ws.cell(row=row, column=4).value = "Base 300k"
ws.cell(row=row, column=5).value = "Optimistic 350k"
for col in range(1, 6):
    H(ws.cell(row=row, column=col))
row += 1

for pricing_label, calc_fn, bg in [
    ("A: 100k фикс", calc_fee_a, BG_PHASE_3),
    ("B: 50k+15%", calc_fee_b, BG_PHASE_2),
    ("C: 15% revshare", calc_fee_c, BG_PHASE_1)
]:
    for j, margin in enumerate([0.20, 0.30, 0.40]):
        row_fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid") if j == 0 else zebra_white

        ws.cell(row=row, column=1).value = f"{pricing_label} · marja {int(margin*100)}%"
        ws.cell(row=row, column=1).font = data_strong
        ws.cell(row=row, column=1).fill = row_fill
        ws.cell(row=row, column=1).alignment = left
        ws.cell(row=row, column=1).border = border

        for col, (scen_name, rev, _) in zip([2, 3, 4, 5], scenarios):
            net = rev * margin - calc_fn(rev)
            c = ws.cell(row=row, column=col)
            c.value = f"{net:+.0f}k"
            c.font = negative_font if net < 0 else positive_font
            c.fill = row_fill
            c.alignment = center
            c.border = border
        row += 1

row += 1

# Годовая выручка Proxima
ws.cell(row=row, column=1).value = "ГОДОВАЯ ВЫРУЧКА PROXIMA"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

ws.cell(row=row, column=1).value = "Модель"
ws.cell(row=row, column=2).value = "Min (184k весь год)"
ws.cell(row=row, column=3).value = "Базовый сценарий"
ws.cell(row=row, column=4).value = "Max (350k весь год)"
ws.cell(row=row, column=5).value = "Средний год"
for col in range(1, 6):
    H(ws.cell(row=row, column=col))
row += 1

base_months = [184, 184, 184, 250, 250, 250, 300, 300, 300, 350, 350, 350]
for i, (label, fn) in enumerate([
    ("A: 100k фикс", calc_fee_a),
    ("B: 50k фикс + 15%", calc_fee_b),
    ("C: 15% revenue share", calc_fee_c)
]):
    row_fill = zebra_light if i % 2 == 0 else zebra_white
    min_year = fn(184) * 12
    max_year = fn(350) * 12
    base_year = sum(fn(r) for r in base_months)

    ws.cell(row=row, column=1).value = label
    ws.cell(row=row, column=1).font = data_strong
    ws.cell(row=row, column=1).fill = row_fill
    ws.cell(row=row, column=1).alignment = left
    ws.cell(row=row, column=1).border = border

    for col, val, is_bold in [(2, min_year, False), (3, base_year, True), (4, max_year, False), (5, base_year, False)]:
        ws.cell(row=row, column=col).value = f"{val:.0f}k ₽"
        ws.cell(row=row, column=col).font = data_strong if is_bold else data_font
        ws.cell(row=row, column=col).fill = row_fill
        ws.cell(row=row, column=col).alignment = center
        ws.cell(row=row, column=col).border = border
    row += 1

row += 1
ws.cell(row=row, column=1).value = "*Средний год = 3 мес 184k + 3 мес 250k + 3 мес 300k + 3 мес 350k. Реалистичная траектория с ростом."
ws.cell(row=row, column=1).font = data_italic
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
row += 2

# Recommendation
ws.cell(row=row, column=1).value = "РЕКОМЕНДАЦИЯ"
ws.cell(row=row, column=1).font = subtitle_font
ws.cell(row=row, column=1).fill = zebra_white
row += 1

recs = [
    ("Главная: проверить реальную маржу клиента", "Если 30%+ - можно 100k фикс. Если 20% - только B или C.", "red"),
    ("Recommended: Модель B (50k фикс + 15%)", "Справедливо. Год Proxima 600-900k₽.", "green"),
    ("Если Mike хочет фикс 100k", "Только при marje 30%+ ИЛИ pilot 60k 3 мес.", "yellow"),
    ("НЕ обещать клиентам +100k за 60 дней", "Core peak 270k, цель 292k недостижима", "red"),
    ("Гарантия: Conservative 250k за 90 дней", "Реалистичная планка, достижимая", "green"),
]
color_map = {"red": RED_DARK, "green": GREEN_DARK, "yellow": YELLOW_DARK}
for label, note, color in recs:
    ws.cell(row=row, column=1).value = "●"
    ws.cell(row=row, column=1).font = Font(name='Helvetica Neue', size=12, bold=True, color=color_map[color])
    ws.cell(row=row, column=1).alignment = center
    ws.cell(row=row, column=1).border = border
    ws.cell(row=row, column=1).fill = zebra_white

    ws.cell(row=row, column=2).value = label
    ws.cell(row=row, column=2).font = data_strong
    ws.cell(row=row, column=2).alignment = left
    ws.cell(row=row, column=2).border = border
    ws.cell(row=row, column=2).fill = zebra_white

    ws.cell(row=row, column=3).value = note
    ws.cell(row=row, column=3).font = data_italic
    ws.cell(row=row, column=3).alignment = left
    ws.cell(row=row, column=3).border = border
    ws.cell(row=row, column=3).fill = zebra_white
    ws.merge_cells(start_row=row, start_column=3, end_row=row, end_column=6)
    for c in range(4, 7):
        ws.cell(row=row, column=c).fill = zebra_white
        ws.cell(row=row, column=c).border = border
    row += 1

ws.column_dimensions['A'].width = 36
ws.column_dimensions['B'].width = 22
ws.column_dimensions['C'].width = 24
ws.column_dimensions['D'].width = 24
ws.column_dimensions['E'].width = 24
ws.column_dimensions['F'].width = 30

# Save
output_path = "/Users/mikezhamba/Desktop/MILV/03-startups/!Proxima/Аудит/AdrisTree_HealthCheck_2026-07-08/FINANCIAL-MODEL.xlsx"
wb.save(output_path)
print(f"Saved: {output_path}")
print(f"Size: {os.path.getsize(output_path):,} bytes")
