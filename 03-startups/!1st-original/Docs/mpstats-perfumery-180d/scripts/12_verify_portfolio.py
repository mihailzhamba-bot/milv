"""
Верификация портфеля 1st-original через прямой запрос к MPStats API.

Когда у нас есть:
- Имя продавца на WB (например, 'ООО Первая Оригинальная Компания')
- ИЛИ ссылка на магазин WB (можно извлечь supplier_id из URL)
- ИЛИ свежий экспорт брендов из кабинета/X10/Торгстат

Скрипт:
1. Запрашивает wb/get/seller/brands → реальные текущие бренды
2. Сравнивает со старым кэшем 1st_original_brands.csv
3. Выводит: что новое / что пропало / что переименовано
4. Сохраняет верифицированный список в data/1st_original_brands_verified.csv
5. Перезапускает gap_analysis → bcg → scenarios → dashboard

Запуск:
  python3 scripts/12_verify_portfolio.py --seller "ООО Имя Продавца"
  python3 scripts/12_verify_portfolio.py --supplier-id 12345
  python3 scripts/12_verify_portfolio.py --from-csv путь/к/новому/экспорту.csv
"""
import sys
import argparse
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


def fetch_seller_brands(seller_name: str) -> list:
    """Получить бренды продавца через wb/get/seller/brands."""
    endpoint = "wb/get/seller/brands"
    params = {
        "path": seller_name,
        "d1": config.D1,
        "d2": config.D2,
        "fbs": 0,
    }
    print(f"  → seller={seller_name!r}")
    return utils.request(endpoint, method="GET", params=params)


def fetch_brands_by_supplier_id(supplier_id: int) -> list:
    """Альтернатива — через supplier_id (числовой ID на WB)."""
    # Этот путь может потребовать фильтра в wb/get/seller с filterModel
    # Зависит от формата, который поддерживает MPStats
    raise NotImplementedError("TODO: implement when we know exact MPStats behavior")


def compare_with_cache(new_brands: set, cache_path: Path) -> dict:
    """Сравнить новый список со старым кэшем."""
    if not cache_path.exists():
        return {"new_count": len(new_brands), "removed": [], "added": [], "renamed": []}

    old = pd.read_csv(cache_path)
    old_set = set(old["brand_as_in_1st"].str.strip().str.lower())
    new_set = {b.lower() for b in new_brands}

    added = new_set - old_set
    removed = old_set - new_set

    return {
        "old_count": len(old_set),
        "new_count": len(new_set),
        "added": sorted(added),
        "removed": sorted(removed),
        "intersection": old_set & new_set,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seller", help="Имя продавца на WB (например, 'ООО ...')")
    parser.add_argument("--supplier-id", type=int, help="Числовой supplier_id WB")
    parser.add_argument("--from-csv", help="Путь к свежему CSV/Excel с брендами")
    args = parser.parse_args()

    cache = config.DATA_DIR / "1st_original_brands.csv"

    if args.seller:
        print(f"=== Верификация через MPStats: продавец '{args.seller}' ===")
        brands_data = fetch_seller_brands(args.seller)
        if isinstance(brands_data, list) and brands_data:
            new_brands = {b.get("name") for b in brands_data if b.get("name")}
            print(f"Получено брендов: {len(new_brands)}")
            # Сохранить
            df = pd.DataFrame([
                {"brand_as_in_1st": b.get("name"), "sku_count": b.get("items", 0),
                 "revenue_180d": b.get("revenue", 0)}
                for b in brands_data
            ])
            out = config.DATA_DIR / "1st_original_brands_verified.csv"
            df.to_csv(out, index=False)
            print(f"✓ Сохранено: {out}")
            cmp = compare_with_cache(new_brands, cache)
            print(f"Было: {cmp.get('old_count', '—')}  →  Стало: {cmp['new_count']}")
            print(f"Добавилось: {len(cmp['added'])}  Удалено: {len(cmp['removed'])}")
        else:
            print(f"❌ Бренды не найдены. Проверь имя продавца.")

    elif args.from_csv:
        print(f"=== Загрузка из CSV/Excel: {args.from_csv} ===")
        fp = Path(args.from_csv)
        if fp.suffix.lower() == ".csv":
            df = pd.read_csv(fp)
        else:
            df = pd.read_excel(fp)
        # Найти колонку с брендом
        brand_col = None
        for col in df.columns:
            if "бренд" in str(col).lower() or "brand" in str(col).lower():
                brand_col = col
                break
        if not brand_col:
            print(f"❌ Не найдена колонка с брендом. Колонки: {list(df.columns)}")
            return
        print(f"Использую колонку: {brand_col}")
        # Группировка
        counts = df[brand_col].value_counts()
        out_df = pd.DataFrame({"brand_as_in_1st": counts.index, "sku_count": counts.values})
        out = config.DATA_DIR / "1st_original_brands_verified.csv"
        out_df.to_csv(out, index=False)
        print(f"✓ Сохранено: {out}  ({len(out_df)} брендов)")
        cmp = compare_with_cache(set(counts.index), cache)
        print(f"Было: {cmp.get('old_count', '—')}  →  Стало: {cmp['new_count']}")
        if cmp['added']:
            print(f"+ Новые ({len(cmp['added'])}): {list(cmp['added'])[:15]}")
        if cmp['removed']:
            print(f"- Пропали ({len(cmp['removed'])}): {list(cmp['removed'])[:15]}")

    else:
        parser.print_help()
        print("\n⚠ Без аргументов не запускается. Нужны данные от пользователя.")
        print("\nКогда получишь данные, запусти:")
        print("  python3 scripts/12_verify_portfolio.py --seller 'ООО Имя продавца'")
        print("  python3 scripts/12_verify_portfolio.py --from-csv путь/к/экспорту.csv")
        print("\nПосле этого:")
        print("  1. Замени data/1st_original_brands.csv на verified версию")
        print("  2. Перезапусти: 08_gap_analysis.py → 09_scenarios.py → 10_bcg_action_list.py → 11_dashboard_v2.py")


if __name__ == "__main__":
    main()
