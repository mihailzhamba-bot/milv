"""
Шаг 5 — собрать SKU-кандидаты для закупки.

Берём топ-30 растущих брендов (growth > +30%, revenue > 500K₽) + топ-30 sanctioned-falling
(чтобы знать, какие SKU уходят). Для каждого — топ-10 SKU через POST wb/get/brand.
"""
import sys
import json
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


def fetch_top_skus(brand_name, fbs=0, limit=10):
    endpoint = "wb/get/brand"
    params = {
        "d1": config.D1,
        "d2": config.D2,
        "fbs": fbs,
    }
    body = {
        "startRow": 0,
        "endRow": limit,
        "filterModel": {},
        "sortModel": [{"colId": "revenue", "sort": "desc"}],
    }
    # path is brand name as query param
    full_endpoint = f"{endpoint}?path={brand_name}"
    return utils.request(full_endpoint, method="POST", params=None, body=body)


def main():
    df = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")

    # 30 растущих (приоритет для закупки)
    rising = df[(df["growth_pct"] > 30) & (df["revenue_180d"] > 500_000)].sort_values("growth_pct", ascending=False).head(30)
    # 20 стабильных лидеров (для контекста)
    stable_top = df[df["verdict"].isin(["STABLE_RISING", "STABLE"])].sort_values("revenue_180d", ascending=False).head(20)

    brands_to_query = list(set(rising["brand"].tolist() + stable_top["brand"].tolist()))
    print(f"=== Шаг 5: SKU-кандидаты для {len(brands_to_query)} брендов ===")
    print(f"Квота на старте: {utils.quota_used()}")

    all_skus = []
    for i, brand in enumerate(brands_to_query, 1):
        safe = brand.replace("/", "_").replace(" ", "_").replace(":", "")[:60]
        raw_file = config.RAW_DIR / f"05_skus_{safe}.json"
        if raw_file.exists():
            data = json.loads(raw_file.read_text())
        else:
            try:
                print(f"  [{i}/{len(brands_to_query)}] brand={brand!r}", flush=True)
                data = fetch_top_skus(brand, fbs=0, limit=10)
                utils.save_raw(data, raw_file.name)
            except Exception as e:
                print(f"  ❌ {e}")
                continue

        items = data.get("data", data) if isinstance(data, dict) else data
        if not isinstance(items, list):
            continue
        for sku in items[:10]:
            all_skus.append({
                "brand": brand,
                "sku_id": sku.get("id"),
                "name": sku.get("name"),
                "final_price": sku.get("final_price"),
                "sales": sku.get("sales"),
                "revenue": sku.get("revenue"),
                "rating": sku.get("rating"),
                "comments": sku.get("comments"),
                "balance": sku.get("balance"),
                "country": sku.get("country"),
                "turnover_days": sku.get("turnover_days"),
                "subject": sku.get("subject"),
                "url": sku.get("url"),
            })

    print()
    skus_df = pd.DataFrame(all_skus)
    print(f"Всего SKU собрано: {len(skus_df)}")

    # Добавим категорию цены
    def price_seg(p):
        if not p or pd.isna(p):
            return "unknown"
        if p < 2000:
            return "mass"
        if p < 5000:
            return "mid"
        if p < 15000:
            return "premium"
        return "selective"

    skus_df["price_segment"] = skus_df["final_price"].apply(price_seg)
    skus_df["is_russian"] = skus_df["country"].fillna("").apply(lambda c: "RU" in str(c).upper() or "Росс" in str(c))
    skus_df["ip_risk_country"] = skus_df["country"].fillna("").apply(
        lambda c: any(x in str(c).upper() for x in ["FR", "ITALY", "ИТАЛ", "ФРАНЦ", "US", "USA", "США", "UK", "ВЕЛИКОБ", "ГЕРМАН", "DE"])
    )

    out_csv = config.DATA_DIR / "sku_candidates.csv"
    skus_df.to_csv(out_csv, index=False, float_format="%.2f")
    print(f"✓ Сохранено: {out_csv}")

    # Сохранить Excel с разными листами
    out_xlsx = config.DATA_DIR / "sku_candidates.xlsx"
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
        skus_df.to_excel(writer, sheet_name="all_skus", index=False)
        rising_skus = skus_df[skus_df["brand"].isin(rising["brand"].tolist())]
        rising_skus.to_excel(writer, sheet_name="rising_brands", index=False)
        for seg in ["mass", "mid", "premium", "selective"]:
            seg_skus = skus_df[skus_df["price_segment"] == seg].sort_values("revenue", ascending=False).head(30)
            seg_skus.to_excel(writer, sheet_name=f"top_{seg}", index=False)

    print(f"✓ Сохранено: {out_xlsx}")
    print(f"✓ Квота использована: {utils.quota_used()}")

    # Топ-15 растущих SKU в консоль
    print("\n=== ТОП-15 SKU растущих брендов по revenue ===")
    rising_top = skus_df[skus_df["brand"].isin(rising["brand"].tolist())].sort_values("revenue", ascending=False).head(15)
    print(rising_top[["brand", "name", "final_price", "sales", "revenue", "country", "price_segment"]].to_string(index=False, max_colwidth=40))


if __name__ == "__main__":
    main()
