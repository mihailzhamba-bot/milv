"""
DASHBOARD v2 — бизнес-формат: pivot-таблица + KPI + BCG + Action + Scenarios + Gap.

Использует DataTables.js (CDN) для интерактивной сортировки/фильтрации.
Один HTML-файл, открывается в браузере без сервера.
"""
import sys
import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def fmt_money(n):
    if pd.isna(n) or n == 0: return "—"
    n = float(n)
    if abs(n) >= 1e9: return f"{n/1e9:.2f} млрд"
    if abs(n) >= 1e6: return f"{n/1e6:.1f} млн"
    if abs(n) >= 1e3: return f"{n/1e3:.0f}K"
    return f"{n:.0f}"


def fmt_money_full(n):
    if pd.isna(n) or n == 0: return "—"
    return f"{int(n):,}".replace(",", " ")


def main():
    market = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")
    bcg = pd.read_csv(config.DATA_DIR / "bcg_action_matrix.csv")
    skus = pd.read_csv(config.DATA_DIR / "action_list_sku.csv")
    gap = pd.read_csv(config.DATA_DIR / "gap_analysis_1st_original.csv")
    scenarios = json.loads((config.DATA_DIR / "scenarios_summary.json").read_text())
    prices = pd.read_csv(config.DATA_DIR / "price_segments_summary.csv")

    # ============ KPI BAR ============
    total_market_rev = market["revenue_180d"].sum()
    declining_count = len(market[market["growth_pct"] < -20])
    median_growth = market["growth_pct"].median()
    in_portfolio = len(gap[gap["status"] != "NOT_IN_TOP"])
    declining_in_1st = len(gap[gap["status"].isin(["IN_MARKET_HARD_BLOCK", "IN_MARKET_IP_RISK", "IN_MARKET_DECLINING"])])
    add_candidates = len(bcg[(bcg["action"] == "ADD") & (bcg["priority"] == "HIGH")])
    expand_candidates = len(bcg[(bcg["action"] == "EXPAND")])
    divert_candidates = len(bcg[(bcg["action"] == "DIVERT")])
    fbs_share = prices[prices["_fbs"] == 1]["revenue"].sum() / prices["revenue"].sum() * 100

    kpi_html = f"""
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-value">{len(market):,}</div><div class="kpi-label">Брендов в рынке</div><div class="kpi-sub">объём {fmt_money(total_market_rev)} ₽</div></div>
      <div class="kpi kpi-red"><div class="kpi-value">{declining_count}</div><div class="kpi-label">Падающих (>-20%)</div><div class="kpi-sub">медиана {median_growth:+.0f}%</div></div>
      <div class="kpi kpi-blue"><div class="kpi-value">{in_portfolio}</div><div class="kpi-label">Из них у 1st-original</div><div class="kpi-sub">из 435 брендов</div></div>
      <div class="kpi kpi-red"><div class="kpi-value">{declining_in_1st}</div><div class="kpi-label">Падающих у 1st-original</div><div class="kpi-sub">{declining_in_1st/in_portfolio*100:.0f}% портфеля</div></div>
      <div class="kpi kpi-green"><div class="kpi-value">{expand_candidates + add_candidates}</div><div class="kpi-label">Кандидатов expansion</div><div class="kpi-sub">{expand_candidates} расш. + {add_candidates} нов.</div></div>
      <div class="kpi kpi-orange"><div class="kpi-value">{divert_candidates}</div><div class="kpi-label">На вывод (DIVERT)</div><div class="kpi-sub">~1500 SKU сократить</div></div>
      <div class="kpi"><div class="kpi-value">{fbs_share:.0f}%</div><div class="kpi-label">Доля FBS в выручке</div><div class="kpi-sub">тренд маркетплейса</div></div>
      <div class="kpi kpi-red"><div class="kpi-value">−{scenarios['status_quo_loss_90d_mln']} млн</div><div class="kpi-label">Потери за 90д (status quo)</div><div class="kpi-sub">если не реагировать</div></div>
    </div>
    """

    # ============ BCG MATRIX (plotly) ============
    bcg_plot = bcg[bcg["revenue_180d"].notna() & (bcg["revenue_180d"] > 0)].copy()
    # Для BCG берём только топ-300 чтобы график читался
    bcg_top = bcg_plot.sort_values("revenue_180d", ascending=False).head(300)

    fig_bcg = px.scatter(
        bcg_top, x="growth_pct", y="revenue_180d",
        color="bcg",
        size="items_total",
        hover_name="brand",
        hover_data={"sku_count_1st": True, "in_1st_portfolio": True, "action": True, "revenue_180d": ":,", "growth_pct": ":.1f"},
        color_discrete_map={
            "STAR": "#1f77b4",
            "CASH_COW": "#2ca02c",
            "QUESTION_MARK": "#ff7f0e",
            "DOG": "#d62728",
            "STABLE_SMALL": "#7f7f7f",
            "DECLINING_SMALL": "#9467bd",
        },
        labels={"growth_pct": "Рост за 30д, %", "revenue_180d": "Выручка 180д, ₽", "bcg": "BCG квадрант"},
        title="BCG-матрица брендов: Выручка × Рост (топ-300). Размер точки = SKU на рынке",
        height=600,
    )
    fig_bcg.add_vline(x=0, line_dash="dash", line_color="gray")
    fig_bcg.add_vline(x=20, line_dash="dot", line_color="green", annotation_text="порог STAR")
    fig_bcg.add_vline(x=-20, line_dash="dot", line_color="red", annotation_text="порог DOG")
    fig_bcg.add_hline(y=5_000_000, line_dash="dot", line_color="orange", annotation_text="порог размера")
    fig_bcg.update_yaxes(type="log")
    bcg_html = fig_bcg.to_html(full_html=False, include_plotlyjs=False, div_id="bcg")

    # ============ PLOT: Сценарии ============
    scenarios_data = pd.DataFrame([
        {"scenario": "Status Quo", "loss_90d": -scenarios["status_quo_loss_90d_mln"], "color": "#d62728"},
        {"scenario": "Defensive\n(распродать топ-20)", "loss_90d": scenarios["defensive_save_90d_mln"] - scenarios["status_quo_loss_90d_mln"] * 0.7, "color": "#ff7f0e"},
        {"scenario": "Offensive\n(5М в закупку)", "loss_90d": scenarios["offensive_profit_90d_mln"], "color": "#2ca02c"},
        {"scenario": "Hybrid", "loss_90d": scenarios["hybrid_net_90d_mln"], "color": "#1f77b4"},
    ])
    fig_scen = go.Figure(data=[go.Bar(
        x=scenarios_data["scenario"],
        y=scenarios_data["loss_90d"],
        marker_color=scenarios_data["color"],
        text=scenarios_data["loss_90d"].apply(lambda x: f"{x:+.0f} млн ₽"),
        textposition="outside",
    )])
    fig_scen.update_layout(
        title="Сценарии за 90 дней (млн ₽) — что делать",
        yaxis_title="₽, миллионов",
        height=400,
        showlegend=False,
    )
    fig_scen.add_hline(y=0, line_color="black", line_width=1)
    scenarios_html = fig_scen.to_html(full_html=False, include_plotlyjs=False, div_id="scen")

    # ============ GAP ANALYSIS (Bar top-20 DIVERT) ============
    gap_decl = gap[gap["status"].isin(["IN_MARKET_HARD_BLOCK", "IN_MARKET_IP_RISK", "IN_MARKET_DECLINING"])].copy()
    gap_decl = gap_decl.sort_values("market_revenue_180d", ascending=False).head(20)
    gap_decl["brand_short"] = gap_decl["as_in_1st"].astype(str).str.split(" / ").str[0].str[:25]

    fig_gap = px.bar(
        gap_decl,
        x="market_revenue_180d",
        y="brand_short",
        color="growth_pct_30d",
        orientation="h",
        color_continuous_scale=["#d62728", "#ff7f0e", "#ffff00", "#2ca02c"],
        labels={"market_revenue_180d": "Выручка 180д, ₽", "brand_short": "Бренд (в портфеле 1st)", "growth_pct_30d": "Рост 30д, %"},
        title="ТОП-20 брендов портфеля 1st-original — кандидаты на вывод (падение > -20%)",
        height=600,
    )
    fig_gap.update_yaxes(autorange="reversed")
    gap_html = fig_gap.to_html(full_html=False, include_plotlyjs=False, div_id="gap")

    # ============ PIVOT TABLE (DataTables) ============
    # Готовим данные: топ-100 брендов + колонки для фильтра
    pivot = bcg.sort_values("revenue_180d", ascending=False).head(200).copy()
    pivot["brand_safe"] = pivot["brand"].astype(str).str.replace('"', '', regex=False).str.replace('<', '', regex=False)
    pivot_rows = []
    for _, r in pivot.iterrows():
        in_1st = "✓ ДА" if r["in_1st_portfolio"] else "— нет"
        pivot_rows.append({
            "rank": int(r["rank"]),
            "brand": r["brand_safe"],
            "in_1st": in_1st,
            "sku_1st": int(r["sku_count_1st"]) if r["sku_count_1st"] else 0,
            "rev_180d": fmt_money_full(r["revenue_180d"]),
            "rev_num": int(r["revenue_180d"]) if pd.notna(r["revenue_180d"]) else 0,
            "growth": f"{r['growth_pct']:+.1f}%" if pd.notna(r["growth_pct"]) else "—",
            "growth_num": float(r["growth_pct"]) if pd.notna(r["growth_pct"]) else 0,
            "items": int(r["items_total"]) if pd.notna(r["items_total"]) else 0,
            "price": fmt_money(r["avg_price"]),
            "bcg": r["bcg"],
            "action": r["action"],
            "priority": r["priority"],
        })

    pivot_json = json.dumps(pivot_rows, ensure_ascii=False)

    # ============ ACTION LIST SKU (top-30 HIGH) ============
    skus_high = skus[skus["action_priority"] == "HIGH"].head(30).copy()
    sku_rows = []
    for _, r in skus_high.iterrows():
        name = str(r["name"])[:50]
        sku_rows.append({
            "brand": str(r["brand"])[:25],
            "name": name,
            "price": fmt_money_full(r["final_price"]),
            "sales": int(r["sales"]) if pd.notna(r["sales"]) else 0,
            "revenue": fmt_money_full(r["revenue"]),
            "country": str(r.get("country", "—"))[:15],
            "segment": r["price_segment"],
        })
    sku_json = json.dumps(sku_rows, ensure_ascii=False)

    # ============ Сборка HTML ============
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>Парфюмерия WB — бизнес-анализ для 1st-original (180 дней)</title>
<link rel="stylesheet" href="https://cdn.datatables.net/1.13.7/css/jquery.dataTables.min.css">
<style>
* {{ box-sizing: border-box; }}
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; margin: 0; padding: 20px; background: #f5f5f7; color: #1d1d1f; }}
h1 {{ color: #1d1d1f; margin: 0 0 5px 0; font-size: 26px; }}
.subtitle {{ color: #6e6e73; font-size: 13px; margin-bottom: 25px; }}
h2 {{ color: #1d1d1f; font-size: 18px; margin: 30px 0 12px 0; padding-bottom: 8px; border-bottom: 2px solid #007aff; }}
section {{ background: white; padding: 24px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }}
.kpi-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }}
.kpi {{ background: #f8f9fa; padding: 18px; border-radius: 8px; border-left: 4px solid #007aff; }}
.kpi-red {{ border-left-color: #d62728; }}
.kpi-green {{ border-left-color: #2ca02c; }}
.kpi-blue {{ border-left-color: #007aff; }}
.kpi-orange {{ border-left-color: #ff7f0e; }}
.kpi-value {{ font-size: 26px; font-weight: 700; color: #1d1d1f; line-height: 1.1; }}
.kpi-label {{ font-size: 12px; color: #6e6e73; text-transform: uppercase; margin-top: 4px; letter-spacing: 0.3px; }}
.kpi-sub {{ font-size: 11px; color: #86868b; margin-top: 2px; }}
table.dataTable {{ font-size: 12px; border-collapse: collapse; width: 100% !important; }}
table.dataTable th {{ background: #f0f0f3; padding: 8px 10px; text-align: left; border-bottom: 2px solid #d2d2d7; font-weight: 600; }}
table.dataTable td {{ padding: 6px 10px; border-bottom: 1px solid #e5e5ea; }}
table.dataTable tbody tr:hover {{ background: #f5f5f7; }}
.priority-HIGH {{ background: #ffeaea !important; color: #d62728; font-weight: 600; }}
.priority-MEDIUM {{ background: #fff4e6 !important; color: #ff7f0e; }}
.priority-LOW {{ background: #f0f0f3 !important; color: #6e6e73; }}
.bcg-STAR {{ color: #007aff; font-weight: 600; }}
.bcg-DOG {{ color: #d62728; font-weight: 600; }}
.bcg-CASH_COW {{ color: #2ca02c; }}
.bcg-QUESTION_MARK {{ color: #ff7f0e; }}
.insight {{ background: #fff8dc; padding: 14px 18px; border-radius: 8px; border-left: 4px solid #ffcc00; margin: 12px 0; font-size: 13px; }}
.insight strong {{ color: #1d1d1f; }}
.scenario-table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
.scenario-table th {{ background: #f0f0f3; padding: 10px; text-align: left; }}
.scenario-table td {{ padding: 10px; border-bottom: 1px solid #e5e5ea; }}
.scenario-table td.num {{ text-align: right; font-family: 'SF Mono', Consolas, monospace; }}
.neg {{ color: #d62728; font-weight: 600; }}
.pos {{ color: #2ca02c; font-weight: 600; }}
</style>
<script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
<script src="https://cdn.datatables.net/1.13.7/js/jquery.dataTables.min.js"></script>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
</head>
<body>

<h1>Парфюмерия Wildberries — стратегический анализ для 1st-original</h1>
<div class="subtitle">Период: 2025-12-31 → 2026-06-29 (180 дней) · Источник: MPStats API · Дата: 2026-07-01 · Цель: решения по ассортименту и закупкам</div>

<section>
<h2>📊 Ключевые метрики (KPI)</h2>
{kpi_html}
<div class="insight">
<strong>Главная находка:</strong> у 1st-original <strong>{declining_in_1st} из {in_portfolio} брендов</strong> ({declining_in_1st/in_portfolio*100:.0f}%) на рынке WB падают.
При status quo потери за 90 дней — <strong>−{scenarios['status_quo_loss_90d_mln']} млн ₽</strong>. Гипотеза блокировок санкционных брендов подтверждена.
</div>
</section>

<section>
<h2>📋 Pivot: топ-200 брендов рынка × действие 1st-original</h2>
<p style="font-size:12px;color:#6e6e73;margin-top:0">Фильтры: по бренду / BCG / действию / наличию в портфеле. Сортировка по любой колонке.</p>
<table id="pivot" class="display" style="width:100%">
<thead>
<tr>
<th>#</th><th>Бренд</th><th>В портфеле</th><th>SKU 1st</th><th>Выручка 180д</th><th>Рост 30д</th><th>SKU рынка</th><th>Ср. цена</th><th>BCG</th><th>Действие</th><th>Приоритет</th>
</tr>
</thead>
</table>
</section>

<section>
<h2>🎯 BCG-матрица: Звёзды / Коровы / Собаки / Вопросы</h2>
{bcg_html}
<div class="insight">
<strong>Как читать:</strong> правый верхний угол — <span class="bcg-STAR">Звёзды</span> (высокая выручка + рост) — расширять.
Правый нижний — <span class="bcg-DOG">Собаки</span> (высокая выручка + падение) — выводить.
Левый верхний — <span class="bcg-QUESTION_MARK">Вопросы</span> (малая выручка + рост) — пилотная закупка.
</div>
</section>

<section>
<h2>💰 Сценарии за 90 дней (млн ₽)</h2>
{scenarios_html}
<table class="scenario-table">
<tr><th>Сценарий</th><th>Описание</th><th class="num">₽ за 90д</th></tr>
<tr><td><strong>Status Quo</strong></td><td>Не реагировать — экстраполяция падения падающих брендов</td><td class="num neg">−{scenarios['status_quo_loss_90d_mln']} млн</td></tr>
<tr><td><strong>Defensive</strong></td><td>Распродать остатки топ-20 падающих брендов со скидкой</td><td class="num pos">+{scenarios['defensive_save_90d_mln']} млн спасено</td></tr>
<tr><td><strong>Offensive</strong></td><td>Вложить 5 млн ₽ в 10 новых растущих брендов (по 500K)</td><td class="num pos">+{scenarios['offensive_profit_90d_mln']} млн прибыли (ROI 45%)</td></tr>
<tr><td><strong>HYBRID (рекоменд.)</strong></td><td>Defensive + Offensive параллельно</td><td class="num neg">{scenarios['hybrid_net_90d_mln']:+.0f} млн чистых</td></tr>
</table>
</section>

<section>
<h2>🔴 Gap-анализ: что УЖЕ падает в портфеле 1st-original</h2>
<p style="font-size:12px;color:#6e6e73;">Топ-20 брендов, которые 1st-original продаёт сейчас, но они резко падают на рынке — кандидаты на вывод.</p>
{gap_html}
</section>

<section>
<h2>🟢 Action List — топ-30 SKU для закупки (HIGH priority)</h2>
<table id="skus" class="display" style="width:100%">
<thead><tr><th>Бренд</th><th>Название</th><th>Цена</th><th>Продажи 180д</th><th>Выручка</th><th>Страна</th><th>Сегмент</th></tr></thead>
</table>
</section>

<section>
<h2>🚀 План действий</h2>
<table class="scenario-table">
<tr><th>Срок</th><th>Действие</th><th>Бренды / SKU</th><th>Эффект</th></tr>
<tr><td><strong>Неделя 1-2</strong></td><td>Запустить распродажу топ-20 падающих</td><td>Dior, Versace, Calvin Klein (155 SKU), Montale (331 SKU), Antonio Banderas, Hugo Boss, Moschino, Kenzo</td><td class="pos">+{scenarios['defensive_save_90d_mln']} млн ₽ спасено</td></tr>
<tr><td><strong>Неделя 2-4</strong></td><td>Расширить звёзды в портфеле</td><td>LALIQUE (+103%), Cartier (+47%), Moresque (+474%), Hermès (+513%), ORMONDE JAYNE, Escada, Cacharel</td><td class="pos">удержание выручки</td></tr>
<tr><td><strong>Месяц 1-2</strong></td><td>Пилотная закупка 10 новых брендов</td><td>Husab parfum, МИЗ, Memo Paris, JUSBOX, GENTY, Al Haramain, VILHELM, MAISON MAISSA, Atelier des Ors, ROJA</td><td class="pos">+{scenarios['offensive_profit_90d_mln']} млн ₽ / 90д</td></tr>
<tr><td><strong>Q3 2026</strong></td><td>Перевести новые закупки на FBS</td><td>Все новые SKU через FBS-схему (доля FBS = {fbs_share:.0f}%)</td><td class="pos">соответствие тренду рынка</td></tr>
<tr><td><strong>Постоянно</strong></td><td>Еженедельный мониторинг новых блокировок</td><td>Скрипт 04_detect_blocks.py + обновление DASHBOARD.html</td><td class="pos">раннее обнаружение</td></tr>
</table>
</section>

<footer style="margin-top:30px;padding-top:20px;border-top:1px solid #d2d2d7;color:#6e6e73;font-size:12px;text-align:center;">
Сгенерировано 2026-07-01 · Источник MPStats API · 130 запросов из 3000/мес · Файлы в <code>client-1st/Docs/mpstats-perfumery-180d/</code>
</footer>

<script>
$(document).ready(function() {{
  var pivotData = {pivot_json};
  $('#pivot').DataTable({{
    data: pivotData,
    columns: [
      {{data: 'rank'}},
      {{data: 'brand'}},
      {{data: 'in_1st'}},
      {{data: 'sku_1st'}},
      {{data: 'rev_180d'}},
      {{data: 'growth'}},
      {{data: 'items'}},
      {{data: 'price'}},
      {{data: 'bcg', render: function(data, type, row) {{
        if (type === 'display') return '<span class="bcg-' + data + '">' + data + '</span>';
        return data;
      }}}},
      {{data: 'action'}},
      {{data: 'priority', render: function(data, type, row) {{
        if (type === 'display') return '<span class="priority-' + data + '">' + data + '</span>';
        return data;
      }}}}
    ],
    order: [[4, 'desc']],
    pageLength: 25,
    lengthMenu: [[10, 25, 50, 100, -1], [10, 25, 50, 100, "Все"]],
    language: {{
      search: "Фильтр:",
      lengthMenu: "Показывать по _MENU_",
      info: "_START_–_END_ из _TOTAL_",
      infoEmpty: "нет данных",
      paginate: {{ first: "⟪", previous: "←", next: "→", last: "⟫" }}
    }}
  }});

  var skuData = {sku_json};
  $('#skus').DataTable({{
    data: skuData,
    columns: [
      {{data: 'brand'}}, {{data: 'name'}}, {{data: 'price'}},
      {{data: 'sales', render: $.fn.dataTable.render.number(' ', ',', 0)}},
      {{data: 'revenue'}}, {{data: 'country'}}, {{data: 'segment'}}
    ],
    order: [[4, 'desc']],
    pageLength: 15,
    language: {{
      search: "Фильтр:", lengthMenu: "По _MENU_",
      info: "_START_–_END_ из _TOTAL_", infoEmpty: "—",
      paginate: {{ first: "⟪", previous: "←", next: "→", last: "⟫" }}
    }}
  }});
}});
</script>
</body>
</html>
"""
    out = config.BASE_DIR / "DASHBOARD.html"
    out.write_text(html, encoding="utf-8")
    print(f"✓ DASHBOARD.html v2 сохранён: {out}")
    print(f"  Размер: {out.stat().st_size:,} байт")


if __name__ == "__main__":
    main()
