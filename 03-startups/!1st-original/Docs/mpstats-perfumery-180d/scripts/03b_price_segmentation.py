"""
Шаг 3 — ценовая сегментация 4 диапазонов × 7 предметов × 2 FBS.

Используем wb/get/subject/price_segmentation с явными minPrice/maxPrice.
"""
import sys
import json
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


def fetch_price_segment(subject_id, fbs, min_p, max_p):
    endpoint = "wb/get/subject/price_segmentation"
    params = {
        "path": subject_id,
        "d1": config.D1,
        "d2": config.D2,
        "fbs": fbs,
        "minPrice": min_p,
        "maxPrice": max_p,
        "segmentsCnt": 5,
    }
    return utils.request(endpoint, method="GET", params=params)


def main():
    print(f"=== Шаг 3: ценовая сегментация ===")
    print(f"Квота на старте: {utils.quota_used()}")

    rows = []
    for subj in config.PERFUMERY_SUBJECTS:
        sid = subj["id"]
        sname = subj["name"]
        for fbs in [0, 1]:
            for seg_name, min_p, max_p in config.PRICE_SEGMENTS:
                safe_sname = sname.replace(" ", "_")
                raw_file = config.RAW_DIR / f"03_prices_{sid}_{safe_sname}_{seg_name}_fbs{fbs}.json"
                if raw_file.exists():
                    data = json.loads(raw_file.read_text())
                else:
                    try:
                        print(f"  → subj={sid} ({sname}) seg={seg_name} fbs={fbs}", flush=True)
                        data = fetch_price_segment(sid, fbs, min_p, max_p)
                        utils.save_raw(data, raw_file.name)
                    except Exception as e:
                        print(f"  ❌ {e}")
                        continue

                # В data — массив диапазонов
                if isinstance(data, list):
                    for row in data:
                        row["_subject_id"] = sid
                        row["_subject_name"] = sname
                        row["_segment_target"] = seg_name
                        row["_fbs"] = fbs
                        rows.append(row)
    print()
    utils.save_raw(rows, "03_prices_all.json")

    # Агрегация в 4 целевых сегмента
    df = pd.DataFrame(rows)
    if df.empty:
        print("⚠️ Нет данных по ценовой сегментации")
        return

    # Группируем по целевому сегменту + предмету + fbs
    agg = df.groupby(["_segment_target", "_subject_name", "_fbs"]).agg(
        revenue=("revenue", "sum"),
        sales=("sales", "sum"),
        items=("items", "sum"),
        items_with_sells=("items_with_sells", "sum"),
        brands=("brands", "sum"),
    ).reset_index()

    # Сводная по сегментам (без предмета)
    seg_summary = df.groupby(["_segment_target", "_fbs"]).agg(
        revenue=("revenue", "sum"),
        sales=("sales", "sum"),
        items=("items", "sum"),
        items_with_sells=("items_with_sells", "sum"),
        brands=("brands", "sum"),
    ).reset_index()

    out_csv = config.DATA_DIR / "price_segments_by_subject.csv"
    agg.to_csv(out_csv, index=False)
    seg_csv = config.DATA_DIR / "price_segments_summary.csv"
    seg_summary.to_csv(seg_csv, index=False)
    print(f"✓ Сохранено: {out_csv}")
    print(f"✓ Сохранено: {seg_csv}")
    print(f"✓ Квота использована: {utils.quota_used()}")

    print("\n=== Сводная по сегментам ===")
    print(seg_summary.to_string(index=False))


if __name__ == "__main__":
    main()
