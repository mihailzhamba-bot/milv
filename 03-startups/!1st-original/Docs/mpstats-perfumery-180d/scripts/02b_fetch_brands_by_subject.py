"""
Шаг 1b — собрать бренды по 7 ПРЕДМЕТАМ парфюмерии × FBS on/off.

В отличие от категорий, предметы дают чистую парфюмерию (без дезодорантов/бытовой химии).
Используем wb/get/subject/brands?path={subject_id}.
"""
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")
utils = import_module("utils")


def fetch_brands_for_subject(subject_id: int, subject_name: str, fbs: int) -> list:
    endpoint = "wb/get/subject/brands"
    params = {
        "path": subject_id,
        "d1": config.D1,
        "d2": config.D2,
        "fbs": fbs,
    }
    print(f"  → subject_id={subject_id} ({subject_name})  fbs={fbs}", flush=True)
    data = utils.request(endpoint, method="GET", params=params)
    return data if isinstance(data, list) else []


def main():
    print(f"=== Шаг 1b: сбор брендов по {len(config.PERFUMERY_SUBJECTS)} предметам × 2 (fbs) ===")
    print(f"Период: {config.D1} → {config.D2}")
    print(f"Квота на старте: {utils.quota_used()}")
    print()

    all_results = []
    for subj in config.PERFUMERY_SUBJECTS:
        sid = subj["id"]
        sname = subj["name"]
        for fbs in [0, 1]:
            raw_file = config.RAW_DIR / f"01b_brands_subject_{sid}_{sname.replace(' ', '_')}_fbs{fbs}.json"

            if raw_file.exists():
                print(f"  ✓ уже скачано: {raw_file.name}")
                brands = json.loads(raw_file.read_text())
            else:
                try:
                    brands = fetch_brands_for_subject(sid, sname, fbs)
                    utils.save_raw(brands, raw_file.name)
                except Exception as e:
                    print(f"  ❌ ошибка: {e}")
                    continue

            print(f"     получено брендов: {len(brands)}")
            for b in brands:
                b["_subject_id"] = sid
                b["_subject_name"] = sname
                b["_fbs"] = fbs
            all_results.extend(brands)
        print()

    utils.save_raw(all_results, "01b_brands_subjects_all.json")
    print(f"✓ Всего записей по предметам: {len(all_results)}")
    print(f"✓ Квота использована: {utils.quota_used()}")
    print(f"✓ Сохранено в data/raw/01b_brands_subjects_all.json")


if __name__ == "__main__":
    main()
