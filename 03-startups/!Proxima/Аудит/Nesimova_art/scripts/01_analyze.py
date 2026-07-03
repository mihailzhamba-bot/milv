#!/usr/bin/env python3
"""
Nesimova STRATEGIC Audit — Master Analysis Script
Loads all raw data, computes all metrics, saves consolidated dataset.
"""
import json
from pathlib import Path
from collections import defaultdict
from datetime import datetime

DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!Proxima агентсво по ведению маркеплейсов для селлеров/Аудит/Nesimova_art/raw")
OUT = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!Proxima агентсво по ведению маркеплейсов для селлеров/Аудит/Nesimova_art")
OUT.mkdir(exist_ok=True)

def load(fn):
    p = DIR / fn
    if not p.exists() or p.stat().st_size < 50:
        return None
    raw = p.read_text()
    end = raw.rfind("\nHTTP_CODE=")
    if end != -1:
        raw = raw[:end]
    try:
        return json.loads(raw)
    except Exception as e:
        print(f"  ! Couldn't parse {fn}: {e}")
        return None

# ============================================================
# 1. FUNNEL DATA (30d + 90d)
# ============================================================
print("=" * 60)
print("1. FUNNEL DATA")
print("=" * 60)
f30 = load("funnel-products-30d-2026-07-02.json")
f90 = load("funnel-products-90d-2026-07-02.json")

products_30 = f30["data"]["products"] if f30 else []
products_90 = f90["data"]["products"] if f90 else []

def aggregate_funnel(products):
    t = defaultdict(int)
    for p in products:
        for k in ["openCount","cartCount","orderCount","orderSum","buyoutCount","buyoutSum","cancelCount","addToWishlist"]:
            t[k] += p["statistic"]["selected"].get(k, 0)
    return dict(t)

t30 = aggregate_funnel(products_30)
t90 = aggregate_funnel(products_90)
print(f"  30d: {len(products_30)} SKU, revenue={t30['orderSum']:,}₽, orders={t30['orderCount']}, buyouts={t30['buyoutCount']} ({t30['buyoutCount']/max(t30['orderCount'],1)*100:.1f}%)")
print(f"  90d: {len(products_90)} SKU, revenue={t90['orderSum']:,}₽, orders={t90['orderCount']}, buyouts={t90['buyoutCount']} ({t90['buyoutCount']/max(t90['orderCount'],1)*100:.1f}%)")

# ============================================================
# 2. FINANCIAL V5 — REAL P&L
# ============================================================
print("\n" + "=" * 60)
print("2. FINANCIAL V5 (Q2 actuals)")
print("=" * 60)
fin_ops = []
for fn in ["financial-report-v5-2026-04.json", "financial-report-v5-2026-05.json", "financial-report-v5-30d.json"]:
    d = load(fn)
    if d:
        fin_ops.extend(d)

print(f"  Total Q2 ops: {len(fin_ops):,}")

# Aggregate by operation type
ops_by_type = defaultdict(lambda: {"count":0, "retail_amount":0, "for_pay":0, "delivery_rub":0, "storage_fee":0, "penalty":0})
for op in fin_ops:
    typ = op.get("supplier_oper_name") or "UNKNOWN"
    ops_by_type[typ]["count"] += 1
    ops_by_type[typ]["retail_amount"] += op.get("retail_amount", 0) or 0
    ops_by_type[typ]["for_pay"] += op.get("ppvz_for_pay", 0) or 0
    ops_by_type[typ]["delivery_rub"] += op.get("delivery_rub", 0) or 0
    ops_by_type[typ]["storage_fee"] += op.get("storage_fee", 0) or 0
    ops_by_type[typ]["penalty"] += op.get("penalty", 0) or 0

# Bottom-line financial metrics
sales = ops_by_type.get("Продажа", {"retail_amount":0, "for_pay":0, "count":0})
returns = ops_by_type.get("Возврат", {"retail_amount":0, "for_pay":0, "count":0})
logistics = ops_by_type.get("Логистика", {"delivery_rub":0, "count":0})
storage = ops_by_type.get("Хранение", {"storage_fee":0, "count":0})

print(f"  Продажа: {sales['count']} ops, retail={sales['retail_amount']:,.0f}₽, for_pay={sales['for_pay']:,.0f}₽")
print(f"  Возврат: {returns['count']} ops, retail={returns['retail_amount']:,.0f}₽")
print(f"  Логистика: {logistics['count']} ops, delivery_rub={logistics['delivery_rub']:,.0f}₽")
print(f"  Хранение: {storage['count']} ops, storage_fee={storage['storage_fee']:,.0f}₽")

# P&L per SKU from financial report
pnl_sku = defaultdict(lambda: {"revenue":0, "for_pay":0, "delivery":0, "storage":0, "sales_count":0, "return_count":0, "commission":0, "subject":"", "brand":"", "name":""})
for op in fin_ops:
    nm = op.get("nm_id")
    if not nm: continue
    typ = op.get("supplier_oper_name") or ""
    if typ == "Продажа":
        pnl_sku[nm]["revenue"] += op.get("retail_amount", 0) or 0
        pnl_sku[nm]["for_pay"] += op.get("ppvz_for_pay", 0) or 0
        pnl_sku[nm]["commission"] += abs(op.get("ppvz_sales_commission", 0) or 0)
        pnl_sku[nm]["sales_count"] += op.get("quantity", 0) or 0
    elif typ == "Возврат":
        pnl_sku[nm]["return_count"] += 1
    elif typ == "Логистика":
        pnl_sku[nm]["delivery"] += op.get("delivery_rub", 0) or 0
    elif typ == "Хранение":
        pnl_sku[nm]["storage"] += op.get("storage_fee", 0) or 0
    pnl_sku[nm]["subject"] = op.get("subject_name", "")
    pnl_sku[nm]["brand"] = op.get("brand_name", "")
    pnl_sku[nm]["name"] = op.get("sa_name", "")

# ============================================================
# 3. FEEDBACKS
# ============================================================
print("\n" + "=" * 60)
print("3. FEEDBACKS")
print("=" * 60)
fb_ans = load("feedbacks-all-answered.json")
fb_unans = load("feedbacks-all-unanswered.json")

answered = (fb_ans or {}).get("data", {}) if isinstance(fb_ans, dict) else {}
unanswered = (fb_unans or {}).get("data", {}) if isinstance(fb_unans, dict) else {}

answered_list = answered.get("feedbacks", []) if isinstance(answered, dict) else []
unanswered_list = unanswered.get("feedbacks", []) if isinstance(unanswered, dict) else []

print(f"  Answered: {len(answered_list)} reviews (countArchive={answered.get('countArchive')})")
print(f"  Unanswered: {len(unanswered_list)} reviews (countUnanswered={unanswered.get('countUnanswered')})")

# Rating distribution
ratings = defaultdict(int)
for fb in answered_list + unanswered_list:
    v = fb.get("productValuation")
    if v is not None:
        ratings[v] += 1
total_rated = sum(ratings.values())
avg_rating = sum(k*v for k,v in ratings.items()) / max(total_rated, 1)
print(f"  Average rating: {avg_rating:.2f}★ across {total_rated} rated reviews")
for star in sorted(ratings.keys(), reverse=True):
    pct = ratings[star] / max(total_rated,1) * 100
    print(f"    {star}★: {ratings[star]:>4d} ({pct:>5.1f}%)")

# Feedbacks by SKU
fb_by_sku = defaultdict(lambda: {"count":0, "sum_rating":0, "recent_negative":[]})
for fb in answered_list + unanswered_list:
    nm = fb.get("productDetails", {}).get("nmId")
    if not nm: continue
    r = fb.get("productValuation")
    fb_by_sku[nm]["count"] += 1
    if r: fb_by_sku[nm]["sum_rating"] += r
    if r and r <= 3:
        fb_by_sku[nm]["recent_negative"].append({
            "rating": r,
            "text": (fb.get("text") or fb.get("pros") or fb.get("cons") or "")[:200],
            "date": fb.get("createdDate","")
        })

# ============================================================
# 4. MPStats — Market view
# ============================================================
print("\n" + "=" * 60)
print("4. MPStats")
print("=" * 60)
mp_seller = load("mpstats-seller-stepanyan.json")
mp_cats = load("mpstats-seller-categories.json")

mp_items = mp_seller.get("data", []) if mp_seller else []
print(f"  MPStats SKUs: {len(mp_items)}")
if mp_items:
    total_rev = sum(i.get("revenue", 0) for i in mp_items)
    total_sales = sum(i.get("sales", 0) for i in mp_items)
    print(f"  MPStats 90d: revenue={total_rev:,}₽, sales={total_sales} units")

# ============================================================
# 5. TARIFFS
# ============================================================
print("\n" + "=" * 60)
print("5. TARIFFS")
print("=" * 60)
comm_data = load("tariffs-commission-2026-07-02.json")
box_data = load("tariffs-box-2026-07-02.json")

our_subjects = set()
for p in products_90:
    our_subjects.add(p["product"].get("subjectName"))
print(f"  Our subjects: {our_subjects}")

tariffs_our = {}
if comm_data:
    for item in comm_data.get("report", []):
        if item.get("subjectName") in our_subjects:
            tariffs_our[item["subjectName"]] = {
                "mp": item.get("kgvpMarketplace", 0),
                "fbs": item.get("kgvpSupplier", 0),
                "express": item.get("kgvpSupplierExpress", 0),
            }
    for s, t in tariffs_our.items():
        print(f"    {s:35s}: MP={t['mp']}%, FBS={t['fbs']}%")

# ============================================================
# 6. ADVERTISING
# ============================================================
print("\n" + "=" * 60)
print("6. ADVERTISING")
print("=" * 60)
def extract_upd_sum(data):
    """Extract total ad spend from expenses response (handles list of dicts with updNum arrays)."""
    if not data or not isinstance(data, list):
        return 0
    total = 0
    for item in data:
        if not isinstance(item, dict):
            continue
        for upd in (item.get("updNum") or []):
            total += upd.get("updSum", 0) or 0
    return total

apr = load("promo-expenses-2026-04.json")
may = load("promo-expenses-2026-05.json")
jun = load("promo-expenses-2026-06.json")
apr_rev = extract_upd_sum(apr)
may_rev = extract_upd_sum(may)
jun_rev = extract_upd_sum(jun)
print(f"  Ad spend: Apr={apr_rev}₽, May={may_rev}₽, Jun={jun_rev}₽")
print(f"  TOTAL Q2 ad spend: {apr_rev+may_rev+jun_rev}₽")

# ============================================================
# 7. STOCKS
# ============================================================
print("\n" + "=" * 60)
print("7. STOCKS")
print("=" * 60)
stocks_mp = load("stocks-offices-mp.json")
if stocks_mp and "data" in stocks_mp:
    for region in stocks_mp["data"].get("regions", []):
        m = region.get("metrics", {})
        print(f"  {region.get('regionName')}: stock={m.get('stockCount',0):,} units, value={m.get('stockSum',0):,}₽")

# ============================================================
# SAVE CONSOLIDATED
# ============================================================
print("\n" + "=" * 60)
print("SAVING CONSOLIDATED DATASET")
print("=" * 60)

consolidated = {
    "generated_at": datetime.now().isoformat(),
    "funnel": {
        "30d": t30,
        "90d": t90,
    },
    "products_90d": [
        {
            "nmId": p["product"]["nmId"],
            "title": p["product"]["title"],
            "brand": p["product"].get("brandName"),
            "subject": p["product"].get("subjectName"),
            "stocks_wb": p["product"].get("stocks", {}).get("wb", 0),
            "stocks_mp": p["product"].get("stocks", {}).get("mp", 0),
            "balance_sum": p["product"].get("stocks", {}).get("balanceSum", 0),
            "openCount": p["statistic"]["selected"].get("openCount", 0),
            "cartCount": p["statistic"]["selected"].get("cartCount", 0),
            "orderCount": p["statistic"]["selected"].get("orderCount", 0),
            "orderSum": p["statistic"]["selected"].get("orderSum", 0),
            "buyoutCount": p["statistic"]["selected"].get("buyoutCount", 0),
            "buyoutSum": p["statistic"]["selected"].get("buyoutSum", 0),
            "cancelCount": p["statistic"]["selected"].get("cancelCount", 0),
            "addToWishlist": p["statistic"]["selected"].get("addToWishlist", 0),
            "buyoutPercent": p["statistic"]["selected"].get("conversions", {}).get("buyoutPercent", 0),
            "cartToOrderPercent": p["statistic"]["selected"].get("conversions", {}).get("cartToOrderPercent", 0),
            "addToCartPercent": p["statistic"]["selected"].get("conversions", {}).get("addToCartPercent", 0),
        }
        for p in products_90
    ],
    "financial_q2": {
        "operations_total": len(fin_ops),
        "sales_count": sales["count"],
        "gross_sales": sales["retail_amount"],
        "net_for_pay": sales["for_pay"],
        "returns_count": returns["count"],
        "returns_revenue": returns["retail_amount"],
        "logistics_count": logistics["count"],
        "logistics_cost": logistics["delivery_rub"],
        "storage_count": storage["count"],
        "storage_cost": storage["storage_fee"],
        "all_ops_by_type": {k: v for k, v in ops_by_type.items()},
    },
    "pnl_by_sku": [
        {"nmId": k, **v} for k, v in pnl_sku.items()
    ],
    "feedbacks": {
        "answered_count": len(answered_list),
        "unanswered_count": len(unanswered_list),
        "count_archive": answered.get("countArchive"),
        "count_unanswered": unanswered.get("countUnanswered"),
        "avg_rating": avg_rating,
        "rating_distribution": dict(ratings),
        "by_sku": {str(k): v for k, v in fb_by_sku.items()},
    },
    "mpstats": {
        "sku_count": len(mp_items),
        "total_revenue": total_rev,
        "total_sales": total_sales,
        "items": mp_items[:50],  # top 50 by MPStats default sort
    },
    "tariffs": {
        "our_categories": tariffs_our,
    },
    "ads": {
        "apr": apr_rev, "may": may_rev, "jun": jun_rev,
        "q2_total": apr_rev + may_rev + jun_rev,
    },
    "stocks": {
        "mp_units": stocks_mp["data"]["regions"][0]["metrics"]["stockCount"] if stocks_mp else 0,
        "mp_value_rub": stocks_mp["data"]["regions"][0]["metrics"]["stockSum"] if stocks_mp else 0,
    },
}

# Save consolidated
out_path = OUT / "consolidated.json"
with open(out_path, "w") as f:
    json.dump(consolidated, f, ensure_ascii=False, indent=2, default=str)
print(f"  → {out_path} ({out_path.stat().st_size:,} bytes)")
print(f"\n✓ Analysis complete. {len(pnl_sku)} SKU with P&L data.")
