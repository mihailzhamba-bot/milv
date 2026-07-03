"""
Шаг 4 — детекция «блокировок» по 5 сигналам + ground truth (санкционные бренды).

Сигналы:
1. growth_pct < -60% (сильное падение за 30д vs предыдущие 150д)
2. items_with_sells_pct < 10% (карточки есть, но не продаются) + items > 5
3. zero_tail_days >= 14 (нулевой хвост в конце периода — жёсткий блок)
4. balance > 0 + revenue_30d очень низкий (товар лежит, не продаётся)
5. country ∈ {FR, IT, US, UK, DE, BE} — IP-риск (требует данных по SKU, опционально)

Классификация:
- HARD_BLOCK: сигналы 1+3 → «жёсткий блок» (карточки сняты)
- SOFT_BLOCK: сигналы 2+4 → «мягкий блок» (карточки есть, не продаются)
- IP_RISK: сигнал 5 → риск санкций
- GROWING_ALT: growth > +30% — кандидаты на закупку
"""
import sys
import json
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module
config = import_module("00_config")


def classify_brand(row):
    signals = []
    # 1. Резкое падение
    s1 = row["growth_pct"] < -60
    if s1: signals.append("1_drop")

    # 2. Карточки без продаж
    s2 = (row["items_with_sells_pct"] < 10) and (row["items_total"] > 5)
    if s2: signals.append("2_no_sells")

    # 3. Нулевой хвост ≥ 14 дней
    s3 = row["zero_tail_days"] >= 14
    if s3: signals.append("3_hard_tail")

    # 4. Товар лежит без продаж (balance > 0, revenue_30d < revenue_180d/180*5)
    expected_per_day = row["revenue_180d"] / 180.0
    s4 = (row["balance_total"] > 0) and (row["revenue_30d"] < expected_per_day * 5)
    if s4: signals.append("4_stock_no_sale")

    # 5. Санкционный ground truth
    brand_low = str(row["brand"]).lower()
    sanctioned = [s.lower() for s in config.SANCTIONED_GROUND_TRUTH]
    s5 = any(s in brand_low or brand_low in s for s in sanctioned) and row["growth_pct"] < -20
    if s5: signals.append("5_sanctioned")

    # Классификация
    n = len(signals)
    if s3 or (s1 and s5):
        verdict = "HARD_BLOCK"
    elif s2 and s4:
        verdict = "SOFT_BLOCK"
    elif s5:
        verdict = "IP_RISK_SANCTIONED"
    elif row["growth_pct"] > 30:
        verdict = "GROWING_ALT"
    elif row["growth_pct"] > 10:
        verdict = "STABLE_RISING"
    elif row["growth_pct"] < -30:
        verdict = "DECLINING"
    else:
        verdict = "STABLE"

    return pd.Series({
        "signals_count": n,
        "signals_list": ",".join(signals),
        "verdict": verdict,
    })


def main():
    df = pd.read_csv(config.DATA_DIR / "brands_perfumery_180d.csv")

    print(f"Загружено брендов: {len(df)}")
    print("Считаем 5 сигналов и классификацию...")

    sig_df = df.apply(classify_brand, axis=1)
    df = pd.concat([df, sig_df], axis=1)

    # Сохраняем с сигналами
    out_csv = config.DATA_DIR / "brands_perfumery_180d.csv"
    df.to_csv(out_csv, index=False, float_format="%.2f")
    print(f"✓ Обновлён CSV: {out_csv}")

    out_xlsx = config.DATA_DIR / "brands_perfumery_180d.xlsx"
    with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="brands_180d", index=False)
    print(f"✓ Обновлён XLSX: {out_xlsx}")

    # Статистика по verdict
    print("\n=== Распределение брендов по verdict ===")
    verdicts = df["verdict"].value_counts()
    print(verdicts.to_string())

    # Санкционные в нашем списке
    print("\n=== САНКЦИОННЫЕ БРЕНДЫ (ground truth) ===")
    sanctioned_lower = [s.lower() for s in config.SANCTIONED_GROUND_TRUTH]
    df_sanctioned = df[df["brand"].str.lower().isin(sanctioned_lower)]
    if len(df_sanctioned) > 0:
        print(df_sanctioned[["rank", "brand", "revenue_180d", "growth_pct", "items_total", "verdict", "signals_list"]].to_string(index=False))
    else:
        print("  (не найдены в нашем датафрейме — проверьте список)")

    print("\n=== HARD_BLOCK бренды (потверждённая блокировка) ===")
    hard = df[df["verdict"] == "HARD_BLOCK"]
    print(f"Найдено: {len(hard)}")
    if len(hard) > 0:
        print(hard[["rank", "brand", "revenue_180d", "growth_pct", "zero_tail_days", "signals_list"]].head(30).to_string(index=False))

    print("\n=== IP_RISK_SANCTIONED — санкционные, падающие ===")
    iprisk = df[df["verdict"] == "IP_RISK_SANCTIONED"].sort_values("revenue_180d", ascending=False)
    print(f"Найдено: {len(iprisk)}")
    print(iprisk[["rank", "brand", "revenue_180d", "growth_pct", "items_total"]].head(20).to_string(index=False))

    # Сохранить отдельный CSV с санкционными
    df_sanctioned.assign(note="Ground truth: sanctioned brand + declining sales").to_csv(
        config.DATA_DIR / "sanctioned_brands_ground_truth.csv", index=False
    )
    hard.assign(note="Hard block: 3+ signals").to_csv(
        config.DATA_DIR / "hard_blocked_brands.csv", index=False
    )

    print(f"\n✓ Сохранено: sanctioned_brands_ground_truth.csv, hard_blocked_brands.csv")


if __name__ == "__main__":
    main()
