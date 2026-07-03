"""
Верификация портфеля 1st-original через прямой запрос к MPStats API
по supplier_id (3 кабинета: 181013, 830931, 4053471).

Собираем товары через POST /wb/get/subject?path={subject_id} с filterModel
по supplier_id для всех 7 предметов парфюмерии × 3 кабинетов.
"""
import sys
import json
from pathlib import Path
from collections import Counter, defaultdict
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


SUPPLIERS = [
    {"supplier_id": 181013, "name": "ИП Тимошенко А.М."},
    {"supplier_id": 830931, "name": "ИП Тимошенко Е.С."},
    {"supplier_id": 4053471, "name": "ИП Зеленская О.П."},
]


def fetch_seller_subject_items(supplier_id: int, subject_id: int, fbs: int = 0) -> list:
    """Получить ВСЕ товары продавца в предмете."""
    endpoint = "wb/get/subject"
    body = {
        "startRow": 0,
        "endRow": 5000,  # максимум
        "filterModel": {
            "supplier_id": {
                "filterType": "number",
                "type": "equals",
                "filter": supplier_id,
            }
        },
        "sortModel": [{"colId": "revenue", "sort": "desc"}],
    }
    params = {
        "path": subject_id,
        "d1": config.D1,
        "d2": config.D2,
        "fbs": fbs,
    }
    data = utils.request(endpoint, method="POST", params=params, body=body)
    if isinstance(data, dict):
        return data.get("data", [])
    return data if isinstance(data, list) else []


def main():
    print(f"=== Сбор верифицированного портфеля 1st-original ===")
    print(f"3 кабинета × 7 предметов × 2 FBS = 42 запроса (если все уникальны)")
    print(f"Квота на старте: {utils.quota_used()}")
    print()

    all_records = []
    by_seller_brands = defaultdict(lambda: defaultdict(int))  # seller -> brand -> sku_count

    for supplier in SUPPLIERS:
        sid = supplier["supplier_id"]
        sname = supplier["name"]
        print(f"\n--- {sname} (supplier_id={sid}) ---")

        for subj in config.PERFUMERY_SUBJECTS:
            subj_id = subj["id"]
            subj_name = subj["name"]
            for fbs in [0, 1]:
                # Дедупликация: пропускаем если уже есть
                cache_key = f"13_items_seller_{sid}_subj_{subj_id}_fbs{fbs}.json"
                cache_path = config.RAW_DIR / cache_key
                if cache_path.exists():
                    items = json.loads(cache_path.read_text())
                else:
                    try:
                        items = fetch_seller_subject_items(sid, subj_id, fbs)
                        utils.save_raw(items, cache_key)
                    except Exception as e:
                        print(f"  ❌ subj={subj_id} fbs={fbs}: {e}")
                        continue

                if items:
                    print(f"  subj={subj_id} ({subj_name})  fbs={fbs}  → {len(items)} товаров")

                for item in items:
                    brand = (item.get("brand") or "").strip()
                    if not brand:
                        continue
                    all_records.append({
                        "supplier_id": sid,
                        "seller_name": sname,
                        "subject_id": subj_id,
                        "subject_name": subj_name,
                        "fbs": fbs,
                        "sku_id": item.get("id"),
                        "brand": brand,
                        "name": item.get("name"),
                        "final_price": item.get("final_price"),
                        "sales": item.get("sales"),
                        "revenue": item.get("revenue"),
                        "rating": item.get("rating"),
                        "country": item.get("country"),
                    })
                    by_seller_brands[(sid, sname)][brand] += 1

    print(f"\n=== Сводка ===")
    print(f"Всего записей о товарах: {len(all_records)}")
    print(f"Квота: {utils.quota_used()}")

    # Уникальные SKU по sku_id + fbs
    unique_skus = set()
    for r in all_records:
        unique_skus.add((r["sku_id"], r["fbs"]))
    print(f"Уникальных SKU (id × fbs): {len(unique_skus)}")

    # Уникальные SKU по только id (без дубликатов FBO/FBS)
    unique_sku_ids = set(r["sku_id"] for r in all_records if r["sku_id"])
    print(f"Уникальных SKU по id: {len(unique_sku_ids)}")

    # Уникальные бренды — считаем по УНИКАЛЬНЫМ sku_id (не по общему числу записей)
    brand_unique_skus = defaultdict(set)
    brand_seller_map = defaultdict(set)
    brand_subjects = defaultdict(set)
    brand_revenue = defaultdict(float)
    for r in all_records:
        brand_unique_skus[r["brand"]].add(r["sku_id"])
        brand_seller_map[r["brand"]].add(r["seller_name"])
        brand_subjects[r["brand"]].add(r["subject_name"])
        if r.get("revenue"):
            brand_revenue[r["brand"]] += r["revenue"]

    # Дедуплицируем revenue (он удваивается FBO/FBS — берём max, не sum)
    # На самом деле revenue у нас и так за период 180д, и для одной SKU в FBO и FBS он скорее всего тот же
    # поэтому берём max по SKU

    # Посчитаем корректно: revenue per brand = sum (max revenue per sku_id)
    sku_revenue = {}
    for r in all_records:
        sid = r["sku_id"]
        rev = r.get("revenue") or 0
        if sid not in sku_revenue or rev > sku_revenue[sid]:
            sku_revenue[sid] = rev
    sku_to_brand = {r["sku_id"]: r["brand"] for r in all_records}
    brand_revenue_clean = defaultdict(float)
    for sid, rev in sku_revenue.items():
        b = sku_to_brand.get(sid)
        if b:
            brand_revenue_clean[b] += rev

    # Отсортировать по числу уникальных SKU
    all_brands_sorted = sorted(brand_unique_skus.keys(),
                                key=lambda b: -len(brand_unique_skus[b]))

    print(f"Уникальных брендов: {len(all_brands_sorted)}")
    print(f"Сумма уникальных SKU (проверка): {sum(len(s) for s in brand_unique_skus.values())}")

    # Сохранить бренды в формате как старый кэш — с правильным sku_count
    rows = []
    for brand in all_brands_sorted:
        sellers = ", ".join(sorted(brand_seller_map[brand]))
        rows.append({
            "brand_as_in_1st": brand,
            "sku_count": len(brand_unique_skus[brand]),
            "sellers": sellers,
            "subjects": ", ".join(sorted(brand_subjects[brand])[:5]),
            "sku_total_records": sum(1 for r in all_records if r["brand"] == brand),
            "revenue_180d": brand_revenue_clean[brand],
        })
    df_brands = pd.DataFrame(rows)
    out_verified = config.DATA_DIR / "1st_original_brands_verified.csv"
    df_brands.to_csv(out_verified, index=False)
    print(f"\n✓ Сохранено: {out_verified}  ({len(df_brands)} брендов)")

    # Сохранить полный список товаров
    df_items = pd.DataFrame(all_records)
    df_items.to_csv(config.DATA_DIR / "1st_original_items_verified.csv", index=False, float_format="%.2f")
    print(f"✓ Сохранено: 1st_original_items_verified.csv  ({len(df_items)} строк товаров)")

    # Сравнить со старым кэшем
    old_cache = config.DATA_DIR / "1st_original_brands_OLD_CACHE_23.06.csv"
    if old_cache.exists():
        old = pd.read_csv(old_cache)
        old_set = set(old["brand_as_in_1st"].str.strip().str.lower())
        new_set = set(b.lower() for b in brand_unique_skus.keys())
        added = new_set - old_set
        removed = old_set - new_set
        common = old_set & new_set

        print(f"\n=== Сравнение со старым кэшем (23.06.2026) ===")
        print(f"Старый кэш: {len(old_set)} брендов")
        print(f"Верифицировано: {len(new_set)} брендов")
        print(f"Пересечение: {len(common)}")
        print(f"Новых (не было в кэше): {len(added)}")
        print(f"Пропало (нет в реальности): {len(removed)}")

        if added:
            print(f"\n🆕 ТОП-20 НОВЫХ брендов (есть сейчас, не было в кэше):")
            new_brands_with_count = [(b, len(brand_unique_skus[next(k for k in brand_unique_skus if k.lower() == b)])) for b in added]
            new_brands_with_count.sort(key=lambda x: -x[1])
            for b, c in new_brands_with_count[:20]:
                orig = next(k for k in brand_unique_skus if k.lower() == b)
                print(f"  {c:>4} SKU  {orig}")

        if removed:
            print(f"\n🗑 ТОП-20 ПРОПАВШИХ брендов (были в кэше, нет сейчас):")
            for b in sorted(removed)[:20]:
                print(f"  {b}")


if __name__ == "__main__":
    main()
