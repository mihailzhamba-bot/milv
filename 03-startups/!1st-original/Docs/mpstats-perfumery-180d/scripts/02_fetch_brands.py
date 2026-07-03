"""
Шаг 1 — собрать бренды по 5 категориям парфюмерии × FBS on/off.

Для каждой категории используем wb/get/category/brands — даёт name, revenue, sales,
items, items_with_sells, balance, position, avg_price, graph (массив продаж по дням).
"""
import sys
from pathlib import Path
import urllib.parse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


def fetch_brands_for_category(category_path: str, fbs: int) -> list:
    """GET wb/get/category/brands?path=...&d1=...&d2=...&fbs=..."""
    endpoint = "wb/get/category/brands"
    params = {
        "path": category_path,
        "d1": config.D1,
        "d2": config.D2,
        "fbs": fbs,
    }
    print(f"  → category={category_path!r}  fbs={fbs}", flush=True)
    data = utils.request(endpoint, method="GET", params=params)
    return data if isinstance(data, list) else []


def main():
    print(f"=== Шаг 1: сбор брендов по {len(config.PERFUMERY_CATEGORIES)} категориям × 2 (fbs) ===")
    print(f"Период: {config.D1} → {config.D2}")
    print(f"Квота на старте: {utils.quota_used()}")
    print()

    all_results = []
    for cat in config.PERFUMERY_CATEGORIES:
        for fbs in [0, 1]:
            safe_name = cat.replace("/", "__").replace(" ", "_")
            raw_file = config.RAW_DIR / f"01_brands_{safe_name}_fbs{fbs}.json"

            if raw_file.exists():
                print(f"  ✓ уже скачано: {raw_file.name}")
                import json
                brands = json.loads(raw_file.read_text())
            else:
                try:
                    brands = fetch_brands_for_category(cat, fbs)
                    utils.save_raw(brands, raw_file.name)
                except Exception as e:
                    print(f"  ❌ ошибка: {e}")
                    continue

            print(f"     получено брендов: {len(brands)}")
            for b in brands:
                b["_category"] = cat
                b["_fbs"] = fbs
            all_results.extend(brands)
        print()

    utils.save_raw(all_results, "01_brands_all.json")
    print(f"✓ Всего записей (до дедупликации): {len(all_results)}")
    print(f"✓ Квота использована: {utils.quota_used()}")
    print(f"✓ Сохранено в data/raw/01_brands_all.json")


if __name__ == "__main__":
    main()
