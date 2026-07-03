"""
BCG-матрица + Action List для 1st-original.

BCG квадранты:
- STAR: высокая выручка + рост > +20%
- CASH_COW: высокая выручка + -10% < рост ≤ +20%
- DOG: высокая выручка + рост ≤ -30% (нужно выводить)
- QUESTION_MARK: низкая выручка + рост > +20%
- DECLINING: падающие (рост < -30%) — не классическая BCG, но критично

Action List SKU:
- EXPAND (расширить) — для брендов 1st-original, которые растут на рынке
- DIVERT (вывести остатки) — для падающих
- ADD (закупить новые) — растущие рынка, отсутствующие у 1st-original
- WATCH (наблюдать) — стабильные
"""
import sys
import json
from pathlib import Path
import pandas as pd
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def bcg_quadrant(row):
    """Квадрант BCG по росту и выручке."""
    growth = row.get("growth_pct", 0) or 0
    rev = row.get("revenue_180d", 0) or 0
    median_rev = 5_000_000  # 5 млн ₽ как порог "крупный/мелкий"

    if rev >= median_rev:
        if growth > 20:
            return "STAR"
        if growth >= -20:
            return "CASH_COW"
        return "DOG"
    else:
        if growth > 20:
            return "QUESTION_MARK"
        if growth >= -20:
            return "STABLE_SMALL"
        return "DECLINING_SMALL"


def action_priority(row):
    """Действие и приоритет для SKU/бренда."""
    q = row.get("bcg", "")
    has_in_1st = row.get("in_1st_portfolio", False)
    sku_count_1st = row.get("sku_count_1st", 0) or 0

    if q == "STAR":
        if has_in_1st:
            return ("EXPAND", "HIGH", f"Расширить ассортимент — бренд растёт, у 1st-original {sku_count_1st} SKU")
        return ("ADD", "HIGH", "Закупить — растущий бренд, отсутствует в ассортименте")
    if q == "QUESTION_MARK":
        if not has_in_1st:
            return ("ADD", "MEDIUM", "Закупить пилотно — ранний растущий бренд")
        return ("WATCH", "MEDIUM", "Наблюдать — расширять после подтверждения тренда")
    if q == "CASH_COW":
        if has_in_1st:
            return ("MAINTAIN", "MEDIUM", "Поддерживать — стабильная выручка")
        return ("SKIP", "LOW", "Пропустить — стабильный, но насыщенный сегмент")
    if q == "DOG":
        if has_in_1st:
            return ("DIVERT", "HIGH", f"Вывести остатки ({sku_count_1st} SKU) — необратимое падение")
        return ("AVOID", "LOW", "Не закупать — падающий бренд")
    if q in ("DECLINING_SMALL", "STABLE_SMALL"):
        if has_in_1st:
            return ("REVIEW", "LOW", "Пересмотреть — малый объём")
        return ("SKIP", "LOW", "Пропустить — малый объём")
    return ("WATCH", "LOW", "Наблюдать")


def main():
    # Рынок
    market = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")

    # 1st-original brands (для разметки in_portfolio)
    own = pd.read_csv(config.DATA_DIR / "1st_original_brands.csv")
    own_brands_norm = set(own["brand_as_in_1st"].str.lower().str.strip())

    def norm(s):
        if pd.isna(s): return ""
        s = str(s).strip().lower()
        for k, v in [("d&g","dolce gabbana"),("dolce & gabbana","dolce gabbana"),
                     ("dolce and gabbana","dolce gabbana"),
                     ("tom ford parfume","tom ford"),("tom ford parfumes","tom ford"),
                     ("givenchy parfums","givenchy"),("lacoste parfums","lacoste"),
                     ("lancôme","lancome"),("hermès","hermes"),
                     ("ysl","yves saint laurent"),("bvlgari","bulgari"),
                     ("gianni versace","versace"),("versace parfum","versace"),
                     ("giorgio armani","armani")]:
            if s == k:
                return v
        return s

    market["brand_norm"] = market["brand"].apply(norm)
    own_brands_norm = {norm(b) for b in own_brands_normalized} if (own_brands_normalized := own_brands_norm) else set()

    market["in_1st_portfolio"] = market["brand_norm"].isin(own_brands_norm)
    # SKU count для тех, что в портфеле
    own_sku_count = {}
    for _, r in own.iterrows():
        n = norm(r["brand_as_in_1st"])
        own_sku_count[n] = own_sku_count.get(n, 0) + r["sku_count"]
    market["sku_count_1st"] = market["brand_norm"].map(own_sku_count).fillna(0).astype(int)

    # BCG квадрант
    market["bcg"] = market.apply(bcg_quadrant, axis=1)
    # Action
    actions = market.apply(action_priority, axis=1, result_type="expand")
    actions.columns = ["action", "priority", "rationale"]
    market = pd.concat([market, actions], axis=1)

    # Сохранить полный BCG + Action
    out = config.DATA_DIR / "bcg_action_matrix.csv"
    cols = ["rank", "brand", "in_1st_portfolio", "sku_count_1st", "bcg", "action", "priority",
            "revenue_180d", "growth_pct", "items_total", "avg_price", "verdict", "rationale"]
    market_out = market[cols].sort_values(["priority", "revenue_180d"], ascending=[True, False])
    market_out.to_csv(out, index=False, float_format="%.2f")
    print(f"✓ Сохранено: {out}")

    # Сводка
    print("\n=== BCG квадранты ===")
    bcg_summary = market.groupby("bcg").agg(
        brands=("brand", "count"),
        in_1st=("in_1st_portfolio", "sum"),
        revenue=("revenue_180d", "sum"),
    ).reset_index()
    bcg_summary["rev_share"] = bcg_summary["revenue"] / bcg_summary["revenue"].sum() * 100
    print(bcg_summary.to_string(index=False))

    # Сводка по action
    print("\n=== Распределение по действиям ===")
    act_summary = market.groupby(["action", "priority"]).agg(
        brands=("brand", "count"),
        revenue=("revenue_180d", "sum"),
    ).reset_index().sort_values("revenue", ascending=False)
    print(act_summary.to_string(index=False))

    # TOP-30 HIGH priority EXPAND (звёзды в портфеле)
    print("\n=== 🔥 EXPAND HIGH — расширить у 1st-original (звёзды уже в портфеле) ===")
    expand = market[(market["action"] == "EXPAND") & (market["priority"] == "HIGH")].sort_values("revenue_180d", ascending=False).head(15)
    print(expand[["brand", "sku_count_1st", "revenue_180d", "growth_pct", "bcg"]].to_string(index=False))

    # TOP-30 HIGH priority ADD (закупить новые звёзды)
    print("\n=== 🟢 ADD HIGH — закупить новые звёззы/вопросы ===")
    add_high = market[(market["action"] == "ADD") & (market["priority"] == "HIGH")].sort_values("revenue_180d", ascending=False).head(15)
    print(add_high[["brand", "revenue_180d", "growth_pct", "avg_price", "items_total", "bcg"]].to_string(index=False))

    # TOP-30 DIVERT (вывести)
    print("\n=== 🔴 DIVERT HIGH — срочно вывести из портфеля 1st-original ===")
    divert = market[(market["action"] == "DIVERT") & (market["priority"] == "HIGH")].sort_values("revenue_180d", ascending=False).head(20)
    print(divert[["brand", "sku_count_1st", "revenue_180d", "growth_pct", "zero_tail_days", "verdict"]].to_string(index=False))

    # ===== Action List SKU (для топ-растущих брендов, не в портфеле) =====
    skus = pd.read_csv(config.DATA_DIR / "sku_candidates.csv")

    # Добавим приоритизацию: score = revenue × (1 + growth/100)
    skus_brand_growth = market.set_index("brand")["growth_pct"].to_dict()
    skus["brand_growth"] = skus["brand"].map(skus_brand_growth).fillna(0)
    skus["priority_score"] = skus["revenue"] * (1 + skus["brand_growth"] / 100).clip(lower=0)

    skus_sorted = skus.sort_values("priority_score", ascending=False)
    skus_sorted["action_priority"] = np.where(skus_sorted["priority_score"] > skus_sorted["priority_score"].quantile(0.75), "HIGH",
                                       np.where(skus_sorted["priority_score"] > skus_sorted["priority_score"].quantile(0.5), "MEDIUM", "LOW"))

    out_skus = config.DATA_DIR / "action_list_sku.csv"
    skus_sorted[
        ["brand", "name", "final_price", "sales", "revenue", "rating", "country", "price_segment",
         "brand_growth", "priority_score", "action_priority"]
    ].to_csv(out_skus, index=False, float_format="%.2f")
    print(f"\n✓ Action List SKU: {out_skus}")
    print(f"  HIGH: {(skus_sorted['action_priority']=='HIGH').sum()}  MEDIUM: {(skus_sorted['action_priority']=='MEDIUM').sum()}  LOW: {(skus_sorted['action_priority']=='LOW').sum()}")

    # Топ-20 HIGH SKU
    print("\n=== Топ-20 HIGH-priority SKU для закупки ===")
    print(skus_sorted[skus_sorted["action_priority"] == "HIGH"].head(20)[["brand", "name", "final_price", "sales", "revenue", "country", "price_segment"]].to_string(index=False, max_colwidth=40))


if __name__ == "__main__":
    main()
