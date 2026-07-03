"""
Gap-анализ: ассортимент 1st-original (435 брендов) vs рынок WB парфюмерии (1004 брендов).

Разметка брендов 1st-original:
- IN_MARKET_HEALTHY — есть в топе рынка, растёт/стабильно
- IN_MARKET_DECLINING — есть в топе, падает
- IN_MARKET_HARD_BLOCK — есть в топе, жёстко заблокирован
- IN_MARKET_IP_RISK — санкционный
- NOT_IN_TOP — нет в топ-1004 (нишевый/редкий)
"""
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def normalize_brand(s):
    """Нормализация имени бренда для matching."""
    if pd.isna(s):
        return ""
    s = str(s).strip().lower()
    # Унификация написаний
    replacements = {
        "dolce & gabbana": "dolce gabbana",
        "dolce and gabbana": "dolce gabbana",
        "d&g": "dolce gabbana",
        "dolcegabbana": "dolce gabbana",
        "ysl": "yves saint laurent",
        "yves saint laurent": "yves saint laurent",
        "givenchy parfums": "givenchy",
        "lacoste parfums": "lacoste",
        "calvin klein": "calvin klein",
        "tom ford parfume": "tom ford",
        "tom ford parfumes": "tom ford",
        "gianni versace": "versace",
        "versace parfum": "versace",
        "giorgio armani": "armani",
        "lancôme": "lancome",
        "hermès": "hermes",
        "bvlgari": "bulgari",
    }
    for k, v in replacements.items():
        if s == k or s.startswith(k + " "):
            return v
    return s


def main():
    # Загружаем данные рынка
    market = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")
    market["brand_norm"] = market["brand"].apply(normalize_brand)
    print(f"Рынок WB: {len(market)} брендов")

    # Загружаем бренды 1st-original
    own = pd.read_csv(config.DATA_DIR / "1st_original_brands.csv")
    own["brand_norm"] = own["brand_as_in_1st"].apply(normalize_brand)
    # Агрегируем по нормализованному имени (Calvin Klein + CALVIN KLEIN → один)
    own_agg = own.groupby("brand_norm").agg(
        sku_count_1st=("sku_count", "sum"),
        variants=("brand_as_in_1st", lambda x: " / ".join(sorted(set(x))[:3])),
    ).reset_index()
    print(f"1st-original: {len(own)} строк → {len(own_agg)} уникальных (после нормализации)")

    # Merge: какие бренды 1st-original есть на рынке
    merged = own_agg.merge(market, on="brand_norm", how="left")

    # Разметка
    def classify(row):
        if pd.isna(row.get("revenue_180d")):
            return "NOT_IN_TOP"
        verdict = row.get("verdict", "")
        if verdict == "HARD_BLOCK":
            return "IN_MARKET_HARD_BLOCK"
        if verdict == "IP_RISK_SANCTIONED":
            return "IN_MARKET_IP_RISK"
        if verdict == "GROWING_ALT":
            return "IN_MARKET_GROWING"
        if verdict in ("STABLE", "STABLE_RISING"):
            return "IN_MARKET_HEALTHY"
        if verdict == "DECLINING":
            return "IN_MARKET_DECLINING"
        if verdict == "SOFT_BLOCK":
            return "IN_MARKET_SOFT_BLOCK"
        return "IN_MARKET_OTHER"

    merged["status"] = merged.apply(classify, axis=1)
    merged = merged.sort_values(["status", "sku_count_1st"], ascending=[True, False])

    # Сохранить
    out_csv = config.DATA_DIR / "gap_analysis_1st_original.csv"
    keep_cols = [
        "brand_norm", "variants", "sku_count_1st", "status",
        "rank", "revenue_180d", "sales_180d", "growth_pct", "items_total",
        "avg_price", "verdict", "zero_tail_days", "signals_list"
    ]
    merged_out = merged[keep_cols].copy()
    merged_out.columns = [
        "brand_normalized", "as_in_1st", "sku_count_1st", "status",
        "market_rank", "market_revenue_180d", "market_sales_180d",
        "growth_pct_30d", "market_items", "avg_price", "verdict",
        "zero_tail_days", "signals"
    ]
    merged_out.to_csv(out_csv, index=False, float_format="%.2f")
    print(f"✓ Сохранено: {out_csv}")

    # Сводка
    print("\n=== Распределение брендов 1st-original по статусам ===")
    summary = merged_out.groupby("status").agg(
        brands=("brand_normalized", "count"),
        sku=("sku_count_1st", "sum"),
        revenue=("market_revenue_180d", "sum"),
    ).reset_index().sort_values("revenue", ascending=False)
    summary["revenue"] = summary["revenue"].fillna(0).apply(lambda x: f"{x/1e6:.1f} млн ₽" if x > 0 else "—")
    summary["sku"] = summary["sku"].apply(lambda x: f"{int(x)}")
    print(summary.to_string(index=False))

    # КРИТИЧНО: что у 1st-original падает
    print("\n=== 🔴 ПАДАЮЩИЕ бренды 1st-original (HARD_BLOCK + IP_RISK + DECLINING) ===")
    decl = merged[(merged["status"].isin(["IN_MARKET_HARD_BLOCK", "IN_MARKET_IP_RISK", "IN_MARKET_DECLINING"]))]
    decl_show = decl[["variants", "sku_count_1st", "revenue_180d", "growth_pct", "verdict"]].head(30)
    print(decl_show.to_string(index=False))

    # Растущие на рынке, но ОТСУТСТВУЮЮЩИЕ у 1st-original
    print("\n=== 🟢 Растущие бренды рынка, ОТСУТСТВУЮЩИЕ у 1st-original (кандидаты на закупку) ===")
    own_norms = set(own_agg["brand_norm"])
    market_rising = market[
        (market["verdict"] == "GROWING_ALT") &
        (~market["brand_norm"].isin(own_norms)) &
        (market["revenue_180d"] > 1_000_000)
    ].sort_values("growth_pct", ascending=False)
    print(f"Найдено: {len(market_rising)} брендов")
    print(market_rising[["brand", "revenue_180d", "growth_pct", "items_total", "avg_price"]].head(30).to_string(index=False))

    # Сохранить кандидатов на закупку отдельно
    out = config.DATA_DIR / "rising_candidates_not_in_1st.csv"
    market_rising.to_csv(out, index=False, float_format="%.2f")
    print(f"\n✓ Сохранено: {out}")

    # BCG-матрица
    print("\n=== BCG-матрица для брендов 1st-original (на основе рынка) ===")
    bcg = merged[(merged["revenue_180d"].notna()) & (merged["revenue_180d"] > 0)].copy()
    bcg["rev_tier"] = pd.qcut(bcg["revenue_180d"], q=[0, 0.5, 1.0], labels=["low_rev", "high_rev"])
    bcg["growth_tier"] = pd.cut(bcg["growth_pct"], bins=[-200, -10, 30, 1000], labels=["declining", "stable", "growing"])
    bcg_matrix = bcg.groupby(["rev_tier", "growth_tier"], observed=False).size().unstack(fill_value=0)
    print(bcg_matrix)
    print("\nЗвёзды (high_rev + growing):")
    stars = bcg[(bcg["rev_tier"] == "high_rev") & (bcg["growth_tier"] == "growing")]
    print(stars[["variants", "sku_count_1st", "revenue_180d", "growth_pct"]].head(15).to_string(index=False))


if __name__ == "__main__":
    main()
