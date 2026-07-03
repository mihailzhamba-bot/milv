"""
Сценарии потерь/выигрыша в ₽ для 1st-original.

3 сценария:
- STATUS_QUO: не реагировать — экстраполяция падения на 30/60/90 дней
- DEFENSIVE: вывести топ-20 самых падающих брендов (сокращение потерь)
- OFFENSIVE: вложиться в топ-10 растущих рынка (дополнительная выручка)
- HYBRID: DEFENSIVE + OFFENSIVE

Выражаем в ₽ — конкретные потери или выигрыш.
"""
import sys
import json
from pathlib import Path
import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def project_loss(row, days):
    """
    Экстраполируем потери бренда на `days` дней вперёд.
    Используем ежемесячный revenue (revenue_30d) и темп падения (growth_pct — за 30 дней).

    Линейная модель: revenue_day_N = revenue_30d_per_day × (1 + growth_pct/100)^N
   累积но за days дней.
    """
    if pd.isna(row.get("revenue_30d")) or pd.isna(row.get("growth_pct")):
        return 0
    daily_rate = row["revenue_30d"] / 30.0
    g = 1 + row["growth_pct"] / 100.0
    if g <= 0:
        g = 0.01
    # Цикл по days,累积
    total = 0
    for n in range(days):
        total += daily_rate * (g ** n)
    return total


def main():
    df = pd.read_csv(config.DATA_DIR / "gap_analysis_1st_original.csv")
    df = df[df["market_revenue_180d"].notna()].copy()
    print(f"Брендов 1st-original в топе рынка: {len(df)}")

    # ========== СЦЕНАРИЙ 1: STATUS QUO ==========
    # Что если не реагировать — экстраполируем потери до 90 дней
    # Baseline: если бы продажи были стабильны, за 90 дней получили бы revenue_30d × 3
    df["expected_90d_if_stable"] = df["market_revenue_180d"] / 180 * 90
    df["projected_90d_actual"] = df.apply(lambda r: project_loss(r, 90), axis=1)
    df["projected_30d_actual"] = df.apply(lambda r: project_loss(r, 30), axis=1)
    df["projected_60d_actual"] = df.apply(lambda r: project_loss(r, 60), axis=1)
    df["loss_30d"] = df["expected_90d_if_stable"] / 3 - df["projected_30d_actual"]
    df["loss_60d"] = df["expected_90d_if_stable"] / 3 * 2 - df["projected_60d_actual"]
    df["loss_90d"] = df["expected_90d_if_stable"] - df["projected_90d_actual"]

    # Только падающие
    decl = df[df["growth_pct_30d"] < -20].copy()
    decl_total_30 = decl["loss_30d"].sum()
    decl_total_60 = decl["loss_60d"].sum()
    decl_total_90 = decl["loss_90d"].sum()
    decl_rev_180 = decl["market_revenue_180d"].sum()

    print(f"\n=== Сценарий 1: STATUS QUO (не реагировать) ===")
    print(f"Падающих брендов (рост < -20%): {len(decl)}")
    print(f"Их суммарная выручка за 180д: {decl_rev_180/1e6:.1f} млн ₽")
    print(f"Экстраполированные потери:")
    print(f"  за 30 дней: −{decl_total_30/1e6:.1f} млн ₽")
    print(f"  за 60 дней: −{decl_total_60/1e6:.1f} млн ₽")
    print(f"  за 90 дней: −{decl_total_90/1e6:.1f} млн ₽")

    # ========== СЦЕНАРИЙ 2: DEFENSIVE ==========
    # Выводим топ-20 самых падающих брендов (по абсолютной потере)
    top_decliners = decl.sort_values("loss_90d", ascending=False).head(20)
    save_90 = top_decliners["loss_90d"].sum() * 0.5  # частичное спасение — распродать остатки
    print(f"\n=== Сценарий 2: DEFENSIVE (распродать топ-20 падающих) ===")
    print(f"Топ-20 падающих брендов:")
    for _, r in top_decliners.head(10).iterrows():
        print(f"  {str(r['as_in_1st'])[:35]:35}  SKU={int(r['sku_count_1st']):>3}  потеря 90д={r['loss_90d']/1e6:>5.1f} млн ₽")
    print(f"...")
    print(f"Суммарные потери топ-20 за 90д (если не выводить): −{top_decliners['loss_90d'].sum()/1e6:.1f} млн ₽")
    print(f"Спасено через распродажу (оценка 50%): +{save_90/1e6:.1f} млн ₽")

    # ========== СЦЕНАРИЙ 3: OFFENSIVE ==========
    # Вложиться в топ-10 растущих рынка, отсутствующих у 1st-original
    rising = pd.read_csv(config.DATA_DIR / "rising_candidates_not_in_1st.csv")
    # Берём те, у которых разумная выручка (>= 5M₽) и рост > +50%
    rising_focus = rising[(rising["revenue_180d"] >= 5_000_000) & (rising["growth_pct"] > 50)].sort_values("growth_pct", ascending=False).head(10)
    print(f"\n=== Сценарий 3: OFFENSIVE (вложить в топ-10 растущих рынка) ===")
    print(f"Топ-10 кандидатов на закупку:")
    for _, r in rising_focus.iterrows():
        print(f"  {r['brand'][:35]:35}  рост={r['growth_pct']:>7.1f}%  выручка 180д={r['revenue_180d']/1e6:>5.1f} млн ₽  ср.цена={r['avg_price']:>7.0f} ₽")

    # Реалистичная оценка: если 1st-original вложит 5M₽ в закупку этих 10 брендов
    # Conservative model: turnover = 1.5x за 90д (средне по парфюмерии WB), маржа 30% после комиссий WB
    # Это значит: invested ₽ × 1.5 = выручка, × 30% = прибыль
    investment = 5_000_000
    turnover_ratio_90d = 1.5  # консервативно: 1.5 оборота за 90 дней
    profit_margin = 0.30  # 30% средняя маржа после комиссий WB, логистики, рекламы
    potential_revenue = investment * turnover_ratio_90d
    potential_profit = potential_revenue * profit_margin

    print(f"\n  Инвестиция: {investment/1e6:.1f} млн ₽ (по 500K на бренд)")
    print(f"  Оборачиваемость за 90д: {turnover_ratio_90d}x")
    print(f"  Маржа после комиссий WB: {profit_margin*100:.0f}%")
    print(f"  Потенциальная выручка за 90д: +{potential_revenue/1e6:.1f} млн ₽")
    print(f"  Потенциальная прибыль: +{potential_profit/1e6:.1f} млн ₽")
    print(f"  ROI: +{potential_profit/investment*100:.0f}% за 90д")

    # ========== СЦЕНАРИЙ 4: HYBRID ==========
    print(f"\n=== Сценарий 4: HYBRID (DEFENSIVE + OFFENSIVE) ===")
    hybrid_save = save_90
    hybrid_gain = potential_profit
    net_90 = hybrid_save + hybrid_gain - decl_total_90 * 0.5  # частично спасаемся
    print(f"  Спасено через распродажу падающих: +{hybrid_save/1e6:.1f} млн ₽")
    print(f"  Заработано на растущих: +{hybrid_gain/1e6:.1f} млн ₽")
    print(f"  Потери от бездействия (оставшиеся): −{decl_total_90 * 0.5 / 1e6:.1f} млн ₽")
    print(f"  ЧИСТЫЙ ИТОГ за 90д: {(hybrid_save + hybrid_gain - decl_total_90 * 0.5)/1e6:+.1f} млн ₽")

    # Сводка
    summary = {
        "status_quo_loss_30d_mln": round(decl_total_30 / 1e6, 1),
        "status_quo_loss_60d_mln": round(decl_total_60 / 1e6, 1),
        "status_quo_loss_90d_mln": round(decl_total_90 / 1e6, 1),
        "defensive_save_90d_mln": round(save_90 / 1e6, 1),
        "offensive_revenue_90d_mln": round(potential_revenue / 1e6, 1),
        "offensive_profit_90d_mln": round(potential_profit / 1e6, 1),
        "hybrid_net_90d_mln": round((hybrid_save + hybrid_gain - decl_total_90 * 0.5) / 1e6, 1),
        "declining_brands_count": int(len(decl)),
        "rising_candidates_count": int(len(rising_focus)),
    }
    out_json = config.DATA_DIR / "scenarios_summary.json"
    out_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(f"\n✓ Сохранено: {out_json}")

    # Сохранить топ-20 падающих для DEFENSIVE
    top_decliners_out = top_decliners[["as_in_1st", "sku_count_1st", "market_revenue_180d", "growth_pct_30d", "loss_90d", "verdict"]].copy()
    top_decliners_out["action"] = "DIVERT"
    top_decliners_out.to_csv(config.DATA_DIR / "scenario_defensive_divert.csv", index=False, float_format="%.2f")

    # Сохранить топ-10 для OFFENSIVE
    rising_focus_out = rising_focus[["brand", "revenue_180d", "growth_pct", "items_total", "avg_price"]].copy()
    rising_focus_out["action"] = "INVEST"
    rising_focus_out["investment_per_brand"] = 500_000
    rising_focus_out.to_csv(config.DATA_DIR / "scenario_offensive_invest.csv", index=False, float_format="%.2f")

    print(f"✓ Сохранено: scenario_defensive_divert.csv, scenario_offensive_invest.csv")


if __name__ == "__main__":
    main()
