"""
Шаг 6 — HTML-дашборд через plotly: матрица брендов (revenue × growth),
treemap ценовых сегментов, таблица SKU-кандидатов.
"""
import sys
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def main():
    df = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")
    skus = pd.read_csv(config.DATA_DIR / "sku_candidates.csv")
    prices = pd.read_csv(config.DATA_DIR / "price_segments_summary.csv")

    df = df[df["revenue_180d"] >= 100_000].copy()

    # Цвета для verdict
    verdict_colors = {
        "HARD_BLOCK": "#d62728",
        "SOFT_BLOCK": "#ff7f0e",
        "IP_RISK_SANCTIONED": "#9467bd",
        "DECLINING": "#e377c2",
        "STABLE": "#7f7f7f",
        "STABLE_RISING": "#2ca02c",
        "GROWING_ALT": "#1f77b4",
    }
    df["color"] = df["verdict"].map(verdict_colors).fillna("#bbbbbb")

    fig_html_parts = []

    # 1. Scatter: revenue vs growth (топ-200 по выручке, размер = items)
    top200 = df.head(200).copy()
    fig1 = px.scatter(
        top200,
        x="growth_pct",
        y="revenue_180d",
        size="items_total",
        color="verdict",
        hover_name="brand",
        hover_data={"revenue_180d": ":,", "sales_180d": ":,", "items_total": True, "growth_pct": ":.1f"},
        title="Матрица брендов: выручка (180д) × Рост (30д vs 150д, %). Топ-200 по выручке",
        labels={"growth_pct": "Рост за 30д, %", "revenue_180d": "Выручка 180д, ₽", "verdict": "Класс"},
        color_discrete_map=verdict_colors,
        height=650,
    )
    fig1.add_vline(x=0, line_dash="dash", line_color="gray")
    fig1.add_hline(y=df["revenue_180d"].median(), line_dash="dot", line_color="lightgray")
    fig1.update_yaxes(type="log")
    fig_html_parts.append(fig1.to_html(full_html=False, include_plotlyjs="cdn", div_id="scatter"))

    # 2. Treemap ценовых сегментов
    prices_total = prices.groupby("_segment_target").agg(
        revenue_fbo=("revenue", lambda x: x[prices["_fbs"] == 0].sum()),
        revenue_fbs=("revenue", lambda x: x[prices["_fbs"] == 1].sum()),
    ).reset_index()
    prices_total["revenue_total"] = prices_total["revenue_fbo"] + prices_total["revenue_fbs"]
    prices_total["text"] = prices_total["_segment_target"] + "<br>Выручка: " + (prices_total["revenue_total"] / 1e9).round(2).astype(str) + " млрд ₽"

    fig2 = px.bar(
        prices_total,
        x="_segment_target",
        y=[prices_total["revenue_fbo"] / 1e9, prices_total["revenue_fbs"] / 1e9],
        title="Выручка по ценовым сегментам (FBO vs FBS), млрд ₽",
        labels={"_segment_target": "Ценовой сегмент", "value": "Выручка, млрд ₽"},
        color_discrete_sequence=["#1f77b4", "#ff7f0e"],
    )
    fig2.data[0].name = "FBO"
    fig2.data[1].name = "FBS"
    fig2.update_layout(height=400, barmode="stack")
    fig_html_parts.append(fig2.to_html(full_html=False, include_plotlyjs=False, div_id="bars"))

    # 3. Bar: топ-20 санкционных/падающих + топ-20 растущих
    hard = df[df["verdict"].isin(["HARD_BLOCK", "IP_RISK_SANCTIONED"])].sort_values("revenue_180d", ascending=False).head(20)
    rising = df[df["verdict"] == "GROWING_ALT"].sort_values("growth_pct", ascending=False).head(20)
    compare = pd.concat([hard, rising])
    fig3 = px.bar(
        compare,
        x="growth_pct",
        y="brand",
        color="verdict",
        orientation="h",
        title="Топ-20 падающих (санкционные/блок) vs Топ-20 растущих альтернатив",
        labels={"growth_pct": "Рост 30д, %", "brand": "Бренд", "verdict": "Класс"},
        color_discrete_map=verdict_colors,
        height=700,
    )
    fig3.update_yaxes(autorange="reversed")
    fig3.add_vline(x=0, line_dash="dash", line_color="gray")
    fig_html_parts.append(fig3.to_html(full_html=False, include_plotlyjs=False, div_id="bars2"))

    # 4. Таблица топ-30 SKU кандидатов
    skus_top = skus.sort_values("revenue", ascending=False).head(30)
    skus_table = skus_top[["brand", "name", "final_price", "sales", "revenue", "rating", "country", "price_segment"]].copy()
    skus_table.columns = ["Бренд", "Название", "Цена ₽", "Продажи", "Выручка ₽", "Рейтинг", "Страна", "Сегмент"]
    skus_table["Выручка ₽"] = skus_table["Выручка ₽"].apply(lambda x: f"{x:,.0f}")
    skus_table["Цена ₽"] = skus_table["Цена ₽"].apply(lambda x: f"{x:,.0f}" if pd.notna(x) else "—")

    fig4 = go.Figure(data=[go.Table(
        header=dict(values=list(skus_table.columns),
                    fill_color="#1f77b4",
                    font=dict(color="white", size=12),
                    align="left"),
        cells=dict(values=[skus_table[c] for c in skus_table.columns],
                   fill_color=[["white", "#f5f5f5"] * 15],
                   align="left",
                   font=dict(size=11)),
    )])
    fig4.update_layout(title="Топ-30 SKU-кандидатов для закупки", height=800)
    fig_html_parts.append(fig4.to_html(full_html=False, include_plotlyjs=False, div_id="table"))

    # Сборка HTML
    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>Парфюмерия WB — анализ 180 дней (2025-12-31 — 2026-06-29)</title>
<style>
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; margin: 20px; background: #fafafa; color: #222; }}
h1 {{ color: #1f77b4; border-bottom: 2px solid #1f77b4; padding-bottom: 10px; }}
.summary {{ background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
.summary-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-top: 15px; }}
.metric {{ text-align: center; padding: 10px; background: #f8f9fa; border-radius: 6px; }}
.metric-value {{ font-size: 24px; font-weight: bold; color: #1f77b4; }}
.metric-label {{ font-size: 12px; color: #666; text-transform: uppercase; }}
.section {{ background: white; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
.legend {{ margin-top: 10px; font-size: 13px; }}
.legend-item {{ display: inline-block; margin-right: 15px; }}
.legend-dot {{ display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 4px; }}
footer {{ margin-top: 30px; color: #666; font-size: 12px; text-align: center; }}
</style>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
</head>
<body>
<h1>Парфюмерия Wildberries — анализ 180 дней</h1>
<p style="color:#666">Период: 2025-12-31 → 2026-06-29 · Источник: MPStats API · Клиент: 1st-original</p>

<div class="summary">
<h2>Сводка рынка</h2>
<div class="summary-grid">
<div class="metric"><div class="metric-value">{len(df):,}</div><div class="metric-label">Брендов в анализе</div></div>
<div class="metric"><div class="metric-value">{df['revenue_180d'].sum() / 1e9:.1f} млрд</div><div class="metric-label">Выручка 180д, ₽</div></div>
<div class="metric"><div class="metric-value">{df['sales_180d'].sum() / 1e6:.1f} млн</div><div class="metric-label">Продаж 180д</div></div>
<div class="metric"><div class="metric-value">{len(df[df['verdict'] == 'HARD_BLOCK'])}</div><div class="metric-label">Жёстко заблокировано</div></div>
</div>
<div class="legend">
<strong>Классы:</strong>
<span class="legend-item"><span class="legend-dot" style="background:#d62728"></span>HARD_BLOCK</span>
<span class="legend-item"><span class="legend-dot" style="background:#ff7f0e"></span>SOFT_BLOCK</span>
<span class="legend-item"><span class="legend-dot" style="background:#9467bd"></span>IP_RISK_SANCTIONED</span>
<span class="legend-item"><span class="legend-dot" style="background:#e377c2"></span>DECLINING</span>
<span class="legend-item"><span class="legend-dot" style="background:#7f7f7f"></span>STABLE</span>
<span class="legend-item"><span class="legend-dot" style="background:#2ca02c"></span>STABLE_RISING</span>
<span class="legend-item"><span class="legend-dot" style="background:#1f77b4"></span>GROWING_ALT</span>
</div>
</div>

<div class="section">
{''.join(fig_html_parts)}
</div>

<footer>
Сгенерировано: 2026-06-30 · Клиент: 1st-original · Цель: стратегия закупок парфюмерии WB
</footer>
</body>
</html>
"""
    out = config.BASE_DIR / "DASHBOARD.html"
    out.write_text(html, encoding="utf-8")
    print(f"✓ Дашборд сохранён: {out}")
    print(f"  Размер: {out.stat().st_size:,} байт")


if __name__ == "__main__":
    main()
