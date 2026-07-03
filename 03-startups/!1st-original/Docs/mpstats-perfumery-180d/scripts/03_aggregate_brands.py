"""
Шаг 2 — агрегация брендов из предметных данных + расчёт динамики из graph.

Дедупликация по `name` (бренд в нескольких предметах/FBS — суммируем).
Расчёт:
- revenue_180d, sales_180d, items_total, items_with_sells_total, balance
- revenue_30d (сумма последних 30 точек graph) / revenue_150d (прошлые 150)
- growth_pct = (revenue_30d_norm − revenue_150d_norm) / revenue_150d_norm × 100
- items_with_sells_percent (средневзвешенное)
- categories: в каких предметах brand найден
"""
import sys
import json
from pathlib import Path
from collections import defaultdict

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def sum_graph_last_n(graph, n):
    if not graph:
        return 0
    return sum(graph[-n:])


def sum_graph_first_n(graph, n):
    if not graph:
        return 0
    return sum(graph[:n])


def sum_graph_except_last_n(graph, n):
    if not graph:
        return 0
    return sum(graph[:-n]) if len(graph) > n else sum(graph)


def main():
    src = config.RAW_DIR / "01b_brands_subjects_all.json"
    with src.open() as f:
        records = json.load(f)

    print(f"Загружено сырых записей: {len(records)}")

    # Группировка по имени бренда
    grouped = defaultdict(list)
    for r in records:
        name = (r.get("name") or "").strip()
        if not name:
            continue
        grouped[name].append(r)

    print(f"Уникальных имён брендов: {len(grouped)}")

    # Агрегация
    rows = []
    for brand_name, items in grouped.items():
        if brand_name.lower() in ("бренд не указан", "без бренда", "no brand", "не указан"):
            continue

        revenue_180 = sum(i.get("revenue", 0) for i in items)
        sales_180 = sum(i.get("sales", 0) for i in items)
        items_total = sum(i.get("items", 0) for i in items)
        items_with_sells_total = sum(i.get("items_with_sells", 0) for i in items)
        balance = sum(i.get("balance", 0) for i in items)
        comments_avg = sum((i.get("comments") or 0) * i.get("items", 0) for i in items) / max(items_total, 1)
        rating_avg = sum((i.get("rating") or 0) * i.get("items", 0) for i in items) / max(items_total, 1)
        avg_price_w = sum((i.get("avg_price") or 0) * i.get("revenue", 0) for i in items) / max(revenue_180, 1)

        # Из graph: последние 30 дней и предыдущие 150 дней
        revenue_30d = sum(sum_graph_last_n(i.get("graph"), 30) for i in items)
        revenue_150d = sum(sum_graph_except_last_n(i.get("graph"), 30) for i in items)

        # Нормализуем к дневной выручке и сравниваем
        revenue_30d_per_day = revenue_30d / 30.0
        revenue_150d_per_day = revenue_150d / max(len(items[0].get("graph", [])) - 30, 1) if items else 0
        if revenue_150d_per_day > 0:
            growth_pct = (revenue_30d_per_day - revenue_150d_per_day) / revenue_150d_per_day * 100
        else:
            growth_pct = 0.0 if revenue_30d_per_day == 0 else 100.0

        # Хвост графа — есть ли нулевой хвост в конце (блок)
        all_graphs = [i.get("graph", []) for i in items if i.get("graph")]
        zero_tail_days = 0
        if all_graphs:
            # Берём сумму по дням по всем предметам/фбс
            max_len = max(len(g) for g in all_graphs)
            daily_sums = [0] * max_len
            for g in all_graphs:
                for idx, v in enumerate(g):
                    daily_sums[idx] += v
            for v in reversed(daily_sums):
                if v == 0:
                    zero_tail_days += 1
                else:
                    break

        # В каких предметах бренд найден
        subjects = sorted({i.get("_subject_name") for i in items if i.get("_subject_name")})

        rows.append({
            "brand": brand_name,
            "revenue_180d": revenue_180,
            "sales_180d": sales_180,
            "items_total": items_total,
            "items_with_sells": items_with_sells_total,
            "items_with_sells_pct": (items_with_sells_total / items_total * 100) if items_total > 0 else 0,
            "balance_total": balance,
            "avg_price": avg_price_w,
            "rating": rating_avg,
            "comments_avg": comments_avg,
            "revenue_30d": revenue_30d,
            "revenue_150d": revenue_150d,
            "growth_pct": growth_pct,
            "zero_tail_days": zero_tail_days,
            "subjects_present": ", ".join(subjects),
            "subjects_count": len(subjects),
        })

    df = pd.DataFrame(rows)
    print(f"После агрегации (без «Бренд не указан»): {len(df)}")

    # Порог ≥ 100K₽
    df_filtered = df[df["revenue_180d"] >= 100_000].copy()
    print(f"После отсечки < 100K₽: {len(df_filtered)}")

    df_filtered = df_filtered.sort_values("revenue_180d", ascending=False).reset_index(drop=True)
    df_filtered.insert(0, "rank", df_filtered.index + 1)

    # Сохраняем
    out_csv = config.DATA_DIR / "brands_perfumery_180d.csv"
    df_filtered.to_csv(out_csv, index=False, float_format="%.2f")
    print(f"✓ Сохранено CSV: {out_csv}  ({len(df_filtered)} строк)")

    # Excel
    out_xlsx = config.DATA_DIR / "brands_perfumery_180d.xlsx"
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
        df_filtered.to_excel(writer, sheet_name="brands_180d", index=False)
    print(f"✓ Сохранено XLSX: {out_xlsx}")

    # Топ-20 в консоль
    print("\n=== ТОП-20 брендов парфюмерии WB (180 дней) ===")
    top20 = df_filtered.head(20)[["rank", "brand", "revenue_180d", "sales_180d", "items_total", "growth_pct", "avg_price"]]
    print(top20.to_string(index=False))

    # 10 растущих и 10 падающих (с выручкой > 500K для шума)
    print("\n=== ТОП-10 РАСТУЩИХ (выручка > 500K₽, рост > +50%) ===")
    rising = df_filtered[(df_filtered["revenue_180d"] > 500_000) & (df_filtered["growth_pct"] > 50)]
    print(rising.head(10)[["brand", "revenue_180d", "growth_pct", "items_total"]].to_string(index=False))

    print("\n=== ТОП-10 ПАДАЮЩИХ (выручка > 500K₽, падение > -40%) ===")
    falling = df_filtered[(df_filtered["revenue_180d"] > 500_000) & (df_filtered["growth_pct"] < -40)]
    print(falling.head(10)[["brand", "revenue_180d", "growth_pct", "items_total", "zero_tail_days"]].to_string(index=False))


if __name__ == "__main__":
    main()
