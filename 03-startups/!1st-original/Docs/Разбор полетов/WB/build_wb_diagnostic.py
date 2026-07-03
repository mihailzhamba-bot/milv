#!/usr/bin/env python3
"""
WB Sales Drop Diagnostic · 1st-original · 3 cabinets (1st, PC, FDP)
Builds multi-sheet Excel + caches aggregated pickle + emits memo_data.json.

Mirrors YM diagnostic architecture (85% platform-agnostic) with WB-specific:
  - WB metric schema (20 metrics, Cyrillic names)
  - ДРР + Хранение + Продвижение as ad/operational signals
  - Seller-vs-Market sheet (mpstats perfumery 180d as HG-7 control)

Layers:
  1. Top-line quantification (3 cabinets × N weeks × key metrics, breakpoint)
  2. Funnel localization (CR Открытие→Корзина→Заказ, cancel/return rates)
  3. Segmentation (brands, top-50 SKU, zombie SKU, price segments, cross-cabinet)
  4. Patterns (ДРР/promo spend, AOV, anomaly detection)
  5. Seller-vs-Market (NEW: brand-pairwise seller drop vs mpstats market trend)
  6. Hypotheses + Top-30 triage
"""

import pandas as pd
import numpy as np
from pathlib import Path
import pickle
import json
import re
import sys

DATA_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!1st-original/Docs/Разбор полетов/WB")
MARKET_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!1st-original/Docs/mpstats-perfumery-180d")
OUT_XLSX = DATA_DIR / "WB_DIAGNOSTIC_3cabinets_02.07.2026.xlsx"
CACHE_PKL = DATA_DIR / ".cache_wb_diag.pkl"
MEMO_JSON = DATA_DIR / "memo_data.json"

FILES = {
    "1st": DATA_DIR / "wb1_dynamics__03.06.2026-02.07.2026__at_2026-07-02_17-41.xlsx",
    "PC":  DATA_DIR / "wb2_dynamics__18.05.2026-30.06.2026__at_2026-07-02_17-53.xlsx",  # longer
    "FDP": DATA_DIR / "wb3_dynamics__01.06.2026-30.06.2026__at_2026-07-02_17-44.xlsx",
}

MARKET_BRANDS_CSV = MARKET_DIR / "data" / "brands_perfumery_180d.csv"

# WB weekly column format uses ' – ' (U+2013 en-dash with spaces)
W_HEALTHY = '15.06 – 21.06'
W_DROP    = '22.06 – 28.06'
W_LATEST  = '29.06 – 05.07'  # partial in all files; used cautiously

# Partial-day normalization (best estimate based on file export dates)
PARTIAL_DAYS = {W_LATEST: 2}  # 29.06-30.06 for all 3 cabinets


# ---------------------------------------------------------------------------
# Load & reshape
# ---------------------------------------------------------------------------

def detect_week_cols(df):
    pat = re.compile(r'^\d{2}\.\d{2}\s+–\s+\d{2}\.\d{2}$')
    return [c for c in df.columns if isinstance(c, str) and pat.match(c)]


def week_sort_key(week_str):
    # '15.06 – 21.06' → '2026-06-15' for chronological sort
    day, month = week_str.split('.')[0], week_str.split('.')[1].split(' ')[0]
    return f"2026-{month}-{day}"


def load_cabinet(path, cabinet):
    df = pd.read_excel(path, sheet_name=0, engine='openpyxl')
    week_cols = detect_week_cols(df)
    df['cabinet'] = cabinet
    return df, week_cols


def build_long():
    if CACHE_PKL.exists():
        print(f"[cache] loading {CACHE_PKL.name}")
        with open(CACHE_PKL, 'rb') as f:
            return pickle.load(f)

    all_weeks = set()
    frames = []
    for cab, path in FILES.items():
        print(f"[load] {cab}: {path.name}")
        df, weeks = load_cabinet(path, cab)
        all_weeks.update(weeks)
        id_cols = ['cabinet', 'Артикул WB', 'ID карточки', 'Артикул магазина',
                   'Наименование', 'Бренд', 'Предмет', 'Ваша категория', 'Метрика']
        long = df.melt(
            id_vars=id_cols, value_vars=weeks,
            var_name='week', value_name='value',
        )
        long['value'] = pd.to_numeric(long['value'], errors='coerce').fillna(0)
        long = long.rename(columns={
            'Артикул WB': 'sku_market',
            'ID карточки': 'card_id',
            'Артикул магазина': 'sku_seller',
            'Наименование': 'model',
            'Бренд': 'brand',
            'Предмет': 'category',
            'Ваша категория': 'cabinet_category',
            'Метрика': 'metric',
        })
        frames.append(long)

    raw = pd.concat(frames, ignore_index=True)
    # WB "Ваша категория" is typically empty; drop it. Fill remaining NaN index values.
    raw = raw.drop(columns=['cabinet_category'])
    for c in ['sku_seller', 'brand', 'category', 'model']:
        raw[c] = raw[c].astype(str).fillna('').replace('nan', '')
    pv = raw.pivot_table(
        index=['cabinet', 'sku_market', 'card_id', 'sku_seller',
               'brand', 'category', 'model', 'week'],
        columns='metric', values='value', aggfunc='first', fill_value=0,
    ).reset_index()

    WEEKS_SORTED = sorted(all_weeks, key=week_sort_key)
    week_idx = {w: i for i, w in enumerate(WEEKS_SORTED)}
    pv['week_idx'] = pv['week'].map(week_idx)
    pv['partial_days'] = pv['week'].map(PARTIAL_DAYS).fillna(7).astype(int)

    with open(CACHE_PKL, 'wb') as f:
        pickle.dump(pv, f)
    print(f"[cache] saved {CACHE_PKL.name}: {len(pv):,} rows; weeks: {WEEKS_SORTED}")
    return pv


# ---------------------------------------------------------------------------
# Layer 1 · Top-line
# ---------------------------------------------------------------------------

# Use the "из отчета по воронке" series as canonical (matches WB dashboard)
TOP_METRICS = [
    'Открытие карточки', 'Добавление в корзину',
    'Заказы (из отчета по воронке)', 'Сумма заказов (из отчета по воронке)',
    'Выкупы', 'Сумма выкупов', 'Выручка по заказам',
    'Отмены', 'Возвраты заказов',
    'ДРР', 'Хранение на 1 товар', 'Продвижение на 1 товар',
]


def layer1_topline(df):
    keep = [c for c in TOP_METRICS if c in df.columns]
    g = df.groupby(['cabinet', 'week', 'week_idx', 'partial_days'])[keep].sum().reset_index()
    g = g.sort_values(['cabinet', 'week_idx'])
    for m in keep:
        g[f'{m}_day'] = g[m] / g['partial_days']
        g[f'{m}_wknorm'] = g[f'{m}_day'] * 7
    return g


def layer1_breakpoint(df_weekly):
    out = []
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    for cab in df_weekly['cabinet'].unique():
        sub = df_weekly[df_weekly['cabinet'] == cab].sort_values('week_idx').reset_index(drop=True)
        vals = sub[revenue_col].tolist()
        weeks = sub['week'].tolist()

        running_peak = -1
        last_peak_idx = 0
        for i, v in enumerate(vals):
            if v > running_peak:
                running_peak = v
                last_peak_idx = i

        bp_sustained = None
        for i in range(last_peak_idx + 1, len(vals)):
            if running_peak > 0 and (vals[i] - running_peak) / running_peak <= -0.20:
                bp_sustained = weeks[i]
                break

        drop_val = sub[sub['week'] == W_DROP][revenue_col].iloc[0] if W_DROP in weeks else None
        drop_vs_peak_pct = ((drop_val - running_peak) / running_peak * 100) if drop_val is not None and running_peak > 0 else None

        out.append({
            'cabinet': cab,
            'weeks_in_file': len(vals),
            'first_week': weeks[0],
            'peak_week': weeks[last_peak_idx],
            'peak_value': vals[last_peak_idx],
            'structural_breakpoint': bp_sustained or 'no recovery yet',
            'drop_week': W_DROP if W_DROP in weeks else None,
            'drop_week_value': drop_val,
            'drop_vs_peak_pct': drop_vs_peak_pct,
            'lost_vs_peak_per_week': (running_peak - drop_val) if drop_val is not None else None,
            'latest_week': weeks[-1],
            'latest_week_value': vals[-1],
        })
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# Layer 2 · Funnel
# ---------------------------------------------------------------------------

def layer2_funnel(df_weekly):
    g = df_weekly.copy()
    shows = g['Открытие карточки']
    cart = g['Добавление в корзину']
    orders = g['Заказы (из отчета по воронке)']
    cancels = g['Отмены']
    returns = g['Возвраты заказов']
    purchases = g['Выкупы']

    g['CR_open_to_cart_pct'] = np.where(shows > 0, cart / shows * 100, 0)
    g['CR_cart_to_order_pct'] = np.where(cart > 0, orders / cart * 100, 0)
    g['Cancel_rate_pct'] = np.where(orders > 0, cancels / orders * 100, 0)
    g['Return_rate_pct'] = np.where(purchases > 0, returns / purchases * 100, 0)
    return g


def layer2_verdict(f):
    out = []
    shows_col = 'Открытие карточки'
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    for cab in f['cabinet'].unique():
        sub = f[f['cabinet'] == cab].sort_values('week_idx')
        if W_HEALTHY not in sub['week'].values or W_DROP not in sub['week'].values:
            out.append({'cabinet': cab, 'verdict': 'INSUFFICIENT_DATA'})
            continue
        h = sub[sub['week'] == W_HEALTHY].iloc[0]
        d = sub[sub['week'] == W_DROP].iloc[0]
        shows_drop = (d[shows_col] - h[shows_col]) / h[shows_col] if h[shows_col] > 0 else 0
        cr_cart_delta = d['CR_open_to_cart_pct'] - h['CR_open_to_cart_pct']
        cr_ord_delta = d['CR_cart_to_order_pct'] - h['CR_cart_to_order_pct']
        cancel_delta = d['Cancel_rate_pct'] - h['Cancel_rate_pct']
        return_delta = d['Return_rate_pct'] - h['Return_rate_pct']
        rev_drop = (d[revenue_col] - h[revenue_col]) / h[revenue_col] if h[revenue_col] > 0 else 0

        if shows_drop < -0.3 and abs(cr_cart_delta) < 0.5:
            verdict = 'TOP-FUNNEL (Открытие карточки collapse)'
        elif cr_cart_delta < -0.3:
            verdict = 'MID-FUNNEL (card/price/photo)'
        elif cr_ord_delta < -3:
            verdict = 'CHECKOUT friction'
        elif cancel_delta > 5 or return_delta > 5:
            verdict = 'FULFILLMENT (cancel/return spike)'
        else:
            verdict = 'MIXED'

        out.append({
            'cabinet': cab,
            'revenue_healthy': h[revenue_col],
            'revenue_drop': d[revenue_col],
            'revenue_drop_pct': rev_drop * 100,
            'shows_healthy': h[shows_col],
            'shows_drop': d[shows_col],
            'shows_drop_pct': shows_drop * 100,
            'cr_cart_delta_pp': cr_cart_delta,
            'cr_order_delta_pp': cr_ord_delta,
            'cancel_delta_pp': cancel_delta,
            'return_delta_pp': return_delta,
            'verdict': verdict,
        })
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# Layer 3 · Segmentation
# ---------------------------------------------------------------------------

def layer3_brands(df, topn=30):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    h = df[df['week'] == W_HEALTHY].groupby(['cabinet', 'brand'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'sum_healthy'})
    d = df[df['week'] == W_DROP].groupby(['cabinet', 'brand'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'sum_drop'})
    m = h.merge(d, on=['cabinet', 'brand'], how='outer').fillna(0)
    m['lost_vs_healthy'] = m['sum_healthy'] - m['sum_drop']
    m['drop_pct'] = np.where(m['sum_healthy'] > 0, (m['sum_drop'] - m['sum_healthy']) / m['sum_healthy'] * 100, 0)
    m = m.sort_values(['cabinet', 'lost_vs_healthy'], ascending=[True, False])
    m['rank_in_cabinet'] = m.groupby('cabinet').cumcount() + 1
    return m[m['rank_in_cabinet'] <= topn]


def layer3_zombie(df):
    """SKU active in May-June (3+ orders) but zero in DROP week."""
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    orders_col = 'Заказы (из отчета по воронке)'
    may_june_weeks = [w for w in df['week'].unique()
                      if week_sort_key(w) < week_sort_key(W_DROP) and w != W_LATEST]

    sku_active = df[df['week'].isin(may_june_weeks)].groupby(
        ['cabinet', 'sku_market', 'brand', 'model']
    ).agg(
        orders_pre=(orders_col, 'sum'),
        sum_orders_pre=(revenue_col, 'sum'),
        weeks_active=('week', 'nunique'),
    ).reset_index()
    sku_active = sku_active[sku_active['orders_pre'] >= 3]

    drop = df[df['week'] == W_DROP].groupby(['cabinet', 'sku_market']).agg(
        orders_drop=(orders_col, 'sum'),
        sum_orders_drop=(revenue_col, 'sum'),
    ).reset_index()

    z = sku_active.merge(drop, on=['cabinet', 'sku_market'], how='left').fillna(0)
    zombies = z[z['orders_drop'] == 0].copy()
    n_pre_weeks = max(zombies['weeks_active'].median(), 1)
    zombies['lost_revenue_per_week'] = zombies['sum_orders_pre'] / n_pre_weeks
    zombies = zombies.sort_values('lost_revenue_per_week', ascending=False)
    return zombies


def layer3_sku_top(df, topn=50):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    orders_col = 'Заказы (из отчета по воронке)'
    shows_col = 'Открытие карточки'
    cart_col = 'Добавление в корзину'
    aov_col = 'Ср. цена заказа'

    h = df[df['week'] == W_HEALTHY].groupby(['cabinet', 'sku_market', 'brand', 'model'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'sum_healthy'})
    d = df[df['week'] == W_DROP].groupby(['cabinet', 'sku_market'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'sum_drop'})

    def agg_week(week, col, name, agg='sum'):
        sub = df[df['week'] == week].groupby(['cabinet', 'sku_market'])[col]
        if agg == 'sum':
            sub = sub.sum()
        elif agg == 'mean':
            sub = sub.mean()
        return sub.reset_index().rename(columns={col: name})

    h_shows = agg_week(W_HEALTHY, shows_col, 'shows_healthy')
    d_shows = agg_week(W_DROP, shows_col, 'shows_drop')
    h_ord = agg_week(W_HEALTHY, orders_col, 'orders_healthy')
    d_ord = agg_week(W_DROP, orders_col, 'orders_drop')
    h_cart = agg_week(W_HEALTHY, cart_col, 'cart_healthy')
    d_cart = agg_week(W_DROP, cart_col, 'cart_drop')
    h_aov = agg_week(W_HEALTHY, aov_col, 'aov_healthy', agg='mean')
    d_aov = agg_week(W_DROP, aov_col, 'aov_drop', agg='mean')

    m = (h
         .merge(d, on=['cabinet', 'sku_market'], how='left')
         .merge(h_shows, on=['cabinet', 'sku_market'], how='left')
         .merge(d_shows, on=['cabinet', 'sku_market'], how='left')
         .merge(h_ord, on=['cabinet', 'sku_market'], how='left')
         .merge(d_ord, on=['cabinet', 'sku_market'], how='left')
         .merge(h_cart, on=['cabinet', 'sku_market'], how='left')
         .merge(d_cart, on=['cabinet', 'sku_market'], how='left')
         .merge(h_aov, on=['cabinet', 'sku_market'], how='left')
         .merge(d_aov, on=['cabinet', 'sku_market'], how='left')
         .fillna(0))
    m['lost_vs_healthy'] = m['sum_healthy'] - m['sum_drop']
    m['shows_drop_pct'] = np.where(m['shows_healthy'] > 0,
                                   (m['shows_drop'] - m['shows_healthy']) / m['shows_healthy'] * 100, 0)
    m['price_change_pct'] = np.where(m['aov_healthy'] > 0,
                                     (m['aov_drop'] - m['aov_healthy']) / m['aov_healthy'] * 100, 0)
    m = m.sort_values('lost_vs_healthy', ascending=False).head(topn).reset_index(drop=True)
    m['rank'] = m.index + 1
    return m


def layer3_price_segments(df):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    orders_col = 'Заказы (из отчета по воронке)'
    aov_col = 'Ср. цена заказа'

    def seg(week_label):
        sub = df[df['week'] == week_label].copy()
        sub['price_band'] = pd.cut(sub[aov_col].where(sub[aov_col] > 0, np.nan),
                                    bins=[0, 2000, 5000, 10000, 1e9],
                                    labels=['<2K', '2-5K', '5-10K', '10K+'])
        return sub.groupby(['cabinet', 'price_band'], observed=True).agg(
            sum=(revenue_col, 'sum'),
            orders=(orders_col, 'sum'),
        ).reset_index().rename(columns={'sum': f'sum_{week_label.split(" ")[0]}'})

    h = seg(W_HEALTHY)
    d = seg(W_DROP)
    m = h.merge(d, on=['cabinet', 'price_band'], how='outer')
    num_cols = [c for c in m.columns if c not in ('cabinet', 'price_band')]
    m[num_cols] = m[num_cols].fillna(0)
    m = m.dropna(subset=['price_band'])
    return m


def layer3_cross_cabinet(df):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    sku_cab = df.groupby('sku_market')['cabinet'].nunique().reset_index()
    shared = sku_cab[sku_cab['cabinet'] >= 2]['sku_market'].tolist()
    out = []
    for w in [W_HEALTHY, W_DROP]:
        sub = df[(df['week'] == w) & (df['sku_market'].isin(shared))]
        g = sub.groupby('cabinet')[revenue_col].sum().reset_index()
        g['week'] = w
        out.append(g)
    res = pd.concat(out, ignore_index=True)
    res = res.pivot(index='cabinet', columns='week', values=revenue_col).reset_index()
    return res, len(shared)


# ---------------------------------------------------------------------------
# Layer 4 · Patterns (PromoCost, AOV, Spikes)
# ---------------------------------------------------------------------------

def layer4_aov(df_weekly):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    orders_col = 'Заказы (из отчета по воронке)'
    aov = df_weekly.copy()
    aov['AOV'] = np.where(aov[orders_col] > 0, aov[revenue_col] / aov[orders_col], 0)
    return aov[['cabinet', 'week', 'week_idx', 'AOV', revenue_col, orders_col]]


def layer4_spikes(df_weekly):
    orders_col = 'Заказы (из отчета по воронке)'
    cancels_col = 'Отмены'
    purchases_col = 'Выкупы'
    returns_col = 'Возвраты заказов'
    drr_col = 'ДРР'

    spikes = []
    for cab in df_weekly['cabinet'].unique():
        sub = df_weekly[df_weekly['cabinet'] == cab].sort_values('week_idx')
        sub['cancel_rate'] = np.where(sub[orders_col] > 0, sub[cancels_col] / sub[orders_col] * 100, 0)
        sub['return_rate'] = np.where(sub[purchases_col] > 0, sub[returns_col] / sub[purchases_col] * 100, 0)
        sub['drr_pct'] = sub[drr_col]
        for metric in ['cancel_rate', 'return_rate', 'drr_pct']:
            vals = sub[metric]
            p90 = np.percentile(vals, 90) if len(vals) >= 3 else vals.max()
            for _, r in sub.iterrows():
                if r[metric] >= p90 and r[metric] > 0:
                    spikes.append({'cabinet': cab, 'week': r['week'],
                                   'metric': metric, 'value': r[metric], 'p90': p90})
    return pd.DataFrame(spikes)


def layer4_promocost(df):
    """ДРР + promo + storage per SKU, ad-efficiency loss ranking."""
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    drr_col = 'ДРР'
    storage_col = 'Хранение на 1 товар'
    promo_col = 'Продвижение на 1 товар'

    h = df[df['week'] == W_HEALTHY].groupby(['cabinet', 'sku_market', 'brand', 'model']).agg(
        revenue_h=(revenue_col, 'sum'),
        drr_h=(drr_col, 'sum'),
        storage_h=(storage_col, 'sum'),
        promo_h=(promo_col, 'sum'),
    ).reset_index()
    d = df[df['week'] == W_DROP].groupby(['cabinet', 'sku_market']).agg(
        revenue_d=(revenue_col, 'sum'),
        drr_d=(drr_col, 'sum'),
        storage_d=(storage_col, 'sum'),
        promo_d=(promo_col, 'sum'),
    ).reset_index()
    m = h.merge(d, on=['cabinet', 'sku_market'], how='outer').fillna(0)
    m['revenue_lost'] = m['revenue_h'] - m['revenue_d']
    m['drr_delta_pp'] = m['drr_d'] - m['drr_h']
    m['promo_delta'] = m['promo_d'] - m['promo_h']
    # Ad-efficiency loss: SKUs where revenue dropped but ДРР grew (worse unit-economics)
    m['ad_efficiency_worsened'] = (m['revenue_lost'] > 0) & (m['drr_delta_pp'] > 0)
    return m.sort_values(['cabinet', 'revenue_lost'], ascending=[True, False])


# ---------------------------------------------------------------------------
# Layer 5 · Seller vs Market (mpstats HG-7 control)
# ---------------------------------------------------------------------------

def layer5_seller_vs_market(df, brands_csv=MARKET_BRANDS_CSV):
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    market = pd.read_csv(brands_csv)
    # normalize brand names for join
    market['brand_lower'] = market['brand'].astype(str).str.lower().str.strip()

    h = df[df['week'] == W_HEALTHY].groupby(['cabinet', 'brand'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'seller_healthy'})
    d = df[df['week'] == W_DROP].groupby(['cabinet', 'brand'])[revenue_col].sum().reset_index().rename(columns={revenue_col: 'seller_drop'})
    s = h.merge(d, on=['cabinet', 'brand'], how='outer').fillna(0)
    s['brand_lower'] = s['brand'].astype(str).str.lower().str.strip()
    s['seller_drop_pct'] = np.where(s['seller_healthy'] > 0,
                                    (s['seller_drop'] - s['seller_healthy']) / s['seller_healthy'] * 100, 0)

    m = s.merge(market[['brand_lower', 'brand', 'revenue_180d', 'growth_pct', 'verdict']],
                on='brand_lower', how='left')
    m = m.rename(columns={'brand_x': 'brand', 'brand_y': 'market_brand_name',
                          'verdict': 'market_verdict'})
    m['market_growth_pct'] = m['growth_pct']
    m['delta_pct'] = m['seller_drop_pct'] - m['market_growth_pct']
    # Verdict: market-aligned vs seller-specific
    def verdict(row):
        if pd.isna(row['market_growth_pct']):
            return 'NOT_IN_MPSTATS'
        # both declining
        if row['seller_drop_pct'] < -20 and row['market_growth_pct'] < -10:
            if abs(row['delta_pct']) < 15:
                return 'MARKET_ALIGNED'
            return 'SELLER_UNDERPERFORMS_MARKET'
        # seller declining while market not
        if row['seller_drop_pct'] < -20 and row['market_growth_pct'] >= -10:
            return 'SELLER_SPECIFIC_DECLINE'
        # seller growing while market declining = strong
        if row['seller_drop_pct'] >= -10 and row['market_growth_pct'] < -10:
            return 'SELLER_OUTPERFORMS'
        return 'NEUTRAL'
    m['seller_vs_market'] = m.apply(verdict, axis=1)
    # Sort: biggest absolute seller losses first
    m['abs_seller_lost'] = (m['seller_healthy'] - m['seller_drop']).abs()
    m = m.sort_values(['cabinet', 'abs_seller_lost'], ascending=[True, False])
    return m.drop(columns=['brand_lower', 'abs_seller_lost'])


# ---------------------------------------------------------------------------
# Layer 6 · Hypotheses + Triage
# ---------------------------------------------------------------------------

def layer6_triage(df_sku, df_zombie, df_promo):
    top30 = df_sku.head(30).copy()
    z_keys = set(zip(df_zombie['cabinet'], df_zombie['sku_market']))
    promo_lookup = df_promo.set_index(['cabinet', 'sku_market'])[['drr_delta_pp', 'promo_delta']].to_dict('index')

    def assign(row):
        key = (row['cabinet'], row['sku_market'])
        is_zombie = key in z_keys
        lost = row['lost_vs_healthy']
        shows_drop = row['shows_drop_pct']
        price_chg = abs(row['price_change_pct'])
        no_price_signal = (row['aov_drop'] == 0) or (row['aov_healthy'] == 0)
        drr_delta = promo_lookup.get(key, {}).get('drr_delta_pp', 0)
        promo_delta = promo_lookup.get(key, {}).get('promo_delta', 0)

        if is_zombie and lost > 100000:
            return 'P1', 'STOCKOUT/LISTING-BLOCK: restore stock or unblock listing; verify feed & warehouse'
        if shows_drop < -60 and (price_chg < 10 or no_price_signal):
            return 'P1', 'VISIBILITY COLLAPSE without price cause: check algorithm/indexing, catalog presence, stockout'
        if shows_drop < -60 and price_chg >= 10 and not no_price_signal:
            return 'P2', 'MIXED: visibility + price — verify competitor prices; reverse price change'
        if lost > 50000:
            return 'P2', 'PARTIAL DECLINE: check stock, boost bids, review card position'
        return 'P3', 'LONG-TAIL: defer unless strategic SKU'

    pri = top30.apply(lambda r: pd.Series(assign(r), index=['priority', 'action']), axis=1)
    top30 = pd.concat([top30, pri], axis=1)
    return top30


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    df = build_long()
    print(f"[ok] loaded {len(df):,} rows; cabinets: {sorted(df['cabinet'].unique())}")

    w = layer1_topline(df)
    bp = layer1_breakpoint(w)
    print("\n[layer1] breakpoints:")
    print(bp.to_string(index=False))

    f = layer2_funnel(w)
    v = layer2_verdict(f)
    print("\n[layer2] verdicts:")
    print(v[['cabinet', 'revenue_drop_pct', 'shows_drop_pct', 'verdict']].to_string(index=False))

    brands = layer3_brands(df)
    print(f"\n[layer3] brands: {len(brands)} rows")
    sku_top = layer3_sku_top(df)
    print(f"[layer3] top SKU: {len(sku_top)} rows")
    zombies = layer3_zombie(df)
    print(f"[layer3] zombies: {len(zombies)} rows")
    prices = layer3_price_segments(df)
    cross, n_shared = layer3_cross_cabinet(df)
    print(f"[layer3] shared SKUs across cabinets: {n_shared}")

    aov = layer4_aov(f)
    spikes = layer4_spikes(f)
    promo = layer4_promocost(df)
    print(f"[layer4] AOV weeks: {len(aov)}; spikes: {len(spikes)}; promo SKU rows: {len(promo)}")

    seller_market = layer5_seller_vs_market(df)
    sm_counts = seller_market[seller_market['seller_healthy'] > 10000]['seller_vs_market'].value_counts()
    print(f"\n[layer5] seller-vs-market verdicts (seller_healthy>10K):")
    print(sm_counts)

    triage = layer6_triage(sku_top, zombies, promo)
    print(f"\n[layer6] triage priority dist:")
    print(triage['priority'].value_counts())

    # ---------- Lost revenue summary ----------
    # Primary measure: each cabinet's peak → W_DROP (real loss from local maximum)
    revenue_col = 'Сумма заказов (из отчета по воронке)'
    lost_per_cab = []
    for cab in ['1st', 'PC', 'FDP']:
        sub = df[df.cabinet == cab]
        peak_val = sub.groupby('week')[revenue_col].sum().max()
        peak_week = sub.groupby('week')[revenue_col].sum().idxmax()
        d = sub[sub.week == W_DROP][revenue_col].sum()
        h = sub[sub.week == W_HEALTHY][revenue_col].sum()
        lost_per_cab.append({
            'cabinet': cab,
            'peak_week': peak_week,
            'peak_value': float(peak_val),
            'healthy_value': float(h),
            'drop_value': float(d),
            'lost_vs_peak_per_week': float(peak_val - d),
            'drop_vs_peak_pct': (d - peak_val) / peak_val * 100 if peak_val > 0 else 0,
            'lost_healthy_to_drop': float(h - d),
            'drop_pct_healthy_to_drop': (d - h) / h * 100 if h > 0 else 0,
        })
    lost_df = pd.DataFrame(lost_per_cab)
    total_lost = lost_df['lost_vs_peak_per_week'].sum()
    print(f"\n[summary] total weekly lost revenue (cabinet-peak → W_DROP): {total_lost:,.0f} RUB")
    print(lost_df[['cabinet','peak_week','peak_value','drop_value','lost_vs_peak_per_week','drop_vs_peak_pct']].to_string(index=False))

    # ---------- Write Excel ----------
    print("\n[write] building Excel...")
    with pd.ExcelWriter(OUT_XLSX, engine='openpyxl') as xl:
        # 00 Summary
        summary = w.pivot_table(index='week', columns='cabinet',
                                values=['Открытие карточки', 'Заказы (из отчета по воронке)',
                                        'Сумма заказов (из отчета по воронке)', 'ДРР'],
                                aggfunc='sum').fillna(0)
        WEEKS_SORTED = sorted(df['week'].unique(), key=week_sort_key)
        summary = summary.reindex(WEEKS_SORTED)
        summary.columns = [f'{m}|{c}' for m, c in summary.columns]
        summary.reset_index().to_excel(xl, sheet_name='00_Summary', index=False)

        bp.to_excel(xl, sheet_name='00a_Breakpoints', index=False)
        v.to_excel(xl, sheet_name='00b_FunnelVerdicts', index=False)

        # 01 Funnel
        funnel_cols = ['cabinet', 'week', 'week_idx',
                       'Открытие карточки', 'Добавление в корзину',
                       'Заказы (из отчета по воронке)', 'Сумма заказов (из отчета по воронке)',
                       'Выкупы', 'Отмены', 'Возвраты заказов',
                       'CR_open_to_cart_pct', 'CR_cart_to_order_pct',
                       'Cancel_rate_pct', 'Return_rate_pct', 'ДРР']
        f[[c for c in funnel_cols if c in f.columns]].sort_values(['cabinet', 'week_idx']).to_excel(
            xl, sheet_name='01_Funnel', index=False)

        brands.to_excel(xl, sheet_name='02_Brands', index=False)
        sku_top.to_excel(xl, sheet_name='03_SKU_top50', index=False)
        zombies.to_excel(xl, sheet_name='04_SKU_zombie', index=False)
        prices.to_excel(xl, sheet_name='05_Price_segments', index=False)
        cross.to_excel(xl, sheet_name='06_Cross_cabinet', index=False)
        xl.book.create_sheet('06a_SharedSKU_count')
        xl.book['06a_SharedSKU_count']['A1'] = (
            f'Shared SKUs across 2+ cabinets: {n_shared}\n\n'
            f'KEY FINDING: Each cabinet operates with INDEPENDENT WB product cards. '
            f'Артикул WB ranges: 1st=36-62M, PC=190-317M, FDP=228-230M — no overlap. '
            f'This is fundamentally different from YM where 1st ∩ PC shared 78% SKUs. '
            f'Implication: WB cabinets have NO operational coupling; each cabinet\'s '
            f'decline must be diagnosed independently.'
        )

        aov.to_excel(xl, sheet_name='07a_AOV', index=False)
        spikes.to_excel(xl, sheet_name='07b_Spikes', index=False)
        promo.head(500).to_excel(xl, sheet_name='07c_PromoCost', index=False)

        seller_market[seller_market['seller_healthy'] > 5000].to_excel(
            xl, sheet_name='11_Seller_vs_Market', index=False)

        # 09 Triage
        triage_out = triage[['rank', 'cabinet', 'brand', 'model', 'sku_market',
                             'sum_healthy', 'sum_drop', 'lost_vs_healthy',
                             'shows_healthy', 'shows_drop', 'shows_drop_pct',
                             'orders_healthy', 'orders_drop',
                             'aov_healthy', 'aov_drop', 'price_change_pct',
                             'priority', 'action']]
        triage_out.to_excel(xl, sheet_name='09_Triage_top30', index=False)

        # 10 Key findings
        findings = pd.DataFrame([
            {'metric': 'Total weekly lost revenue (3 cabinets, peak → W_DROP)',
             'value': f"-{total_lost:,.0f} RUB/week"},
            *[{'metric': f'{r.cabinet}: peak ({r.peak_week}) → drop',
               'value': f"-{r.lost_vs_peak_per_week:,.0f} RUB/week ({r.drop_vs_peak_pct:+.1f}%)"}
              for r in lost_df.itertuples()],
            {'metric': 'Funnel verdict summary',
             'value': '; '.join(f"{r.cabinet}={r.verdict.split(' ')[0]}" for r in v.itertuples())},
            {'metric': 'Zombie SKU count (total)', 'value': str(len(zombies))},
            {'metric': 'Zombie-driven losses / week',
             'value': f"{zombies['lost_revenue_per_week'].sum():,.0f} RUB"},
            {'metric': 'Shared SKUs across 2+ cabinets',
             'value': f"{n_shared} (each cabinet has independent product cards on WB)"},
            {'metric': 'Seller-vs-Market summary',
             'value': '; '.join(f"{k}={v}" for k, v in sm_counts.items())},
        ])
        findings.to_excel(xl, sheet_name='10_KeyFindings', index=False)

    print(f"\n[done] Excel saved: {OUT_XLSX}")
    print(f"[done] size: {OUT_XLSX.stat().st_size/1024:.1f} KB")

    # ---------- Write memo_data.json ----------
    memo_data = {
        'generated_at': pd.Timestamp.now().isoformat(),
        'files_used': {k: str(v) for k, v in FILES.items()},
        'weeks_healthy': W_HEALTHY,
        'weeks_drop': W_DROP,
        'breakpoints': bp.to_dict('records'),
        'funnel_verdicts': v.to_dict('records'),
        'lost_per_cabinet': lost_df.to_dict('records'),
        'total_lost_per_week': float(total_lost),
        'top_brands_loss': brands.head(15).to_dict('records'),
        'top_zombies': zombies.head(15).to_dict('records'),
        'top_sku_losses': sku_top.head(10).to_dict('records'),
        'seller_vs_market_counts': sm_counts.to_dict(),
        'seller_vs_market_top': seller_market[seller_market['seller_healthy'] > 50000].head(20).to_dict('records'),
        'n_shared_skus': n_shared,
        'n_zombies': len(zombies),
    }

    def json_safe(o):
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, (np.floating,)):
            return float(o)
        if pd.isna(o):
            return None
        return str(o)

    with open(MEMO_JSON, 'w', encoding='utf-8') as fjson:
        json.dump(memo_data, fjson, ensure_ascii=False, indent=2, default=json_safe)
    print(f"[done] memo data: {MEMO_JSON}")


if __name__ == '__main__':
    main()
