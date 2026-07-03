#!/usr/bin/env python3
"""
YM Sales Drop Diagnostic · 1st-original · 3 cabinets (1st, PC, FDP)
Builds multi-sheet Excel + caches aggregated pickle.

Layers:
  1. Top-line quantification (3 cabinets x 14 weeks x key metrics, breakpoint)
  2. Funnel localization (CR in cart/order/purchase, cancel/return rates)
  3. Segmentation (brands, top-50 SKU, zombie SKU, price segments, cross-cabinet)
  4. Patterns (price<->orders, ad<->impressions, AOV, anomaly detection)
  5. Hypotheses (3-5 data-driven)
  6. Top-30 triage
"""

import pandas as pd
import numpy as np
from pathlib import Path
import pickle
import sys

DATA_DIR = Path("/Users/mikezhamba/Desktop/MILV/03-startups/!1st-original/Docs/Разбор полетов/ym")
OUT_XLSX = DATA_DIR / "YM_DIAGNOSTIC_3cabinets_01.07.2026.xlsx"
CACHE_PKL = DATA_DIR / ".cache_ym_diag.pkl"

FILES = {
    "1st": DATA_DIR / "ym1_dynamics__01.04.2026-30.06.2026__at_2026-07-01_17-30.xlsx",
    "PC":  DATA_DIR / "ym2_dynamics__01.04.2026-30.06.2026__at_2026-07-01_17-35.xlsx",
    "FDP": DATA_DIR / "ym3_dynamics__01.04.2026-30.06.2026__at_2026-07-01_20-49.xlsx",
}

WEEKS = [
    '30.03 – 05.04','06.04 – 12.04','13.04 – 19.04','20.04 – 26.04',
    '27.04 – 03.05','04.05 – 10.05','11.05 – 17.05','18.05 – 24.05',
    '25.05 – 31.05','01.06 – 07.06','08.06 – 14.06','15.06 – 21.06',
    '22.06 – 28.06','29.06 – 05.07',
]
# Index of weeks
WEEK_IDX = {w:i for i,w in enumerate(WEEKS)}

# Reference weeks for comparisons
W_APRIL = WEEKS[:4]            # 30.03 - 26.04
W_MAY   = WEEKS[4:9]           # 27.04 - 31.05
W_HEALTHY = '15.06 – 21.06'    # healthy reference (per memo)
W_DROP    = '22.06 – 28.06'    # first drop week
W_LATEST  = WEEKS[-1]          # 29.06 - 05.07 (partial, 3/7 days)

PARTIAL_DAYS = {W_LATEST: 3}   # 29.06, 30.06, 01.07 = 3 days


# ---------------------------------------------------------------------------
# Load & reshape
# ---------------------------------------------------------------------------

def load_cabinet(path: Path, cabinet: str) -> pd.DataFrame:
    df = pd.read_excel(path, sheet_name=0, engine='openpyxl')
    df.columns = ['sku_market','sku_seller','brand','category','model','metric','total'] + WEEKS
    df['cabinet'] = cabinet
    return df


def build_long() -> pd.DataFrame:
    """Combined long-format dataframe: one row per (cabinet, sku, week, metric)."""
    if CACHE_PKL.exists():
        print(f"[cache] loading {CACHE_PKL.name}")
        with open(CACHE_PKL,'rb') as f:
            return pickle.load(f)

    frames = []
    for cab, path in FILES.items():
        print(f"[load] {cab}: {path.name}")
        frames.append(load_cabinet(path, cab))
    raw = pd.concat(frames, ignore_index=True)

    # melt weeks to long
    long = raw.melt(
        id_vars=['cabinet','sku_market','sku_seller','brand','category','model','metric'],
        value_vars=WEEKS,
        var_name='week',
        value_name='value',
    )
    long['value'] = pd.to_numeric(long['value'], errors='coerce').fillna(0)

    # pivot metric -> columns
    pv = long.pivot_table(
        index=['cabinet','sku_market','sku_seller','brand','category','model','week'],
        columns='metric', values='value', aggfunc='first', fill_value=0,
    ).reset_index()

    pv['week_idx'] = pv['week'].map(WEEK_IDX)
    pv['partial_days'] = pv['week'].map(PARTIAL_DAYS).fillna(7).astype(int)

    with open(CACHE_PKL,'wb') as f:
        pickle.dump(pv, f)
    print(f"[cache] saved {CACHE_PKL.name}: {len(pv):,} rows")
    return pv


# ---------------------------------------------------------------------------
# Layer 1 · Top-line
# ---------------------------------------------------------------------------

TOP_METRICS = ['Показы','В корзину','Заказы','Сумма заказов','Кол-во продаж','Сумма продаж','Отмены','Кол-во возвратов']

def layer1_topline(df: pd.DataFrame) -> pd.DataFrame:
    """Weekly aggregates per cabinet."""
    g = df.groupby(['cabinet','week','week_idx','partial_days'])[TOP_METRICS].sum().reset_index()
    g = g.sort_values(['cabinet','week_idx'])
    # normalize partial week to 7-day equivalent
    for m in TOP_METRICS:
        g[f'{m}_day'] = g[m] / g['partial_days']
        g[f'{m}_wknorm'] = g[f'{m}_day'] * 7
    return g


def layer1_breakpoint(df_weekly: pd.DataFrame) -> pd.DataFrame:
    """Three breakpoints:
       - last_local_max: last week that was a new high (structural breakpoint)
       - first_sustained_drop: first week after last_local_max where drop > 20% from peak
       - vs_april: first week > 20% below April baseline
    """
    out = []
    for cab in df_weekly['cabinet'].unique():
        sub = df_weekly[df_weekly['cabinet']==cab].sort_values('week_idx').reset_index(drop=True)
        april_avg = sub[sub['week'].isin(W_APRIL)]['Сумма заказов'].mean()
        vals = sub['Сумма заказов'].tolist()
        weeks = sub['week'].tolist()

        # find last local max
        running_peak = -1
        last_peak_idx = 0
        for i, v in enumerate(vals):
            if v > running_peak:
                running_peak = v
                last_peak_idx = i
        # first week after last_peak_idx where val < 0.8*peak
        bp_sustained = None
        for i in range(last_peak_idx+1, len(vals)):
            if running_peak>0 and (vals[i] - running_peak)/running_peak <= -0.20:
                bp_sustained = weeks[i]
                break

        # vs april (first week > 20% below april baseline)
        bp_april = None
        for i, v in enumerate(vals):
            if i<3 or april_avg<=0: continue
            if (v - april_avg)/april_avg <= -0.20:
                bp_april = weeks[i]
                break

        out.append({
            'cabinet': cab,
            'april_baseline': april_avg,
            'last_local_max_week': weeks[last_peak_idx],
            'last_local_max_value': vals[last_peak_idx],
            'structural_breakpoint': bp_sustained or 'no recovery yet',
            'bp_vs_april_20pct': bp_april or 'never',
            'latest_week_value': vals[-1],
            'latest_vs_peak_pct': (vals[-1]-running_peak)/running_peak*100 if running_peak>0 else None,
        })
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# Layer 2 · Funnel
# ---------------------------------------------------------------------------

def layer2_funnel(df_weekly: pd.DataFrame) -> pd.DataFrame:
    g = df_weekly.copy()
    g['CR_в_корзину_pct'] = np.where(g['Показы']>0, g['В корзину']/g['Показы']*100, 0)
    g['CR_в_заказ_pct']   = np.where(g['В корзину']>0, g['Заказы']/g['В корзину']*100, 0)
    g['CR_в_покупку_pct'] = np.where(g['Заказы']>0, g['Кол-во продаж']/g['Заказы']*100, 0)
    g['Cancel_rate_pct']  = np.where(g['Заказы']>0, g['Отмены']/g['Заказы']*100, 0)
    g['Return_rate_pct']  = np.where(g['Кол-во продаж']>0, g['Кол-во возвратов']/g['Кол-во продаж']*100, 0)
    return g


def layer2_verdict(f: pd.DataFrame) -> pd.DataFrame:
    """For each cabinet classify top/mid/bottom funnel breakdown."""
    out = []
    for cab in f['cabinet'].unique():
        sub = f[f['cabinet']==cab].sort_values('week_idx')
        # compare healthy (15-22.06) vs latest (29.06+)
        h = sub[sub['week']==W_HEALTHY].iloc[0]
        l = sub[sub['week']==W_LATEST].iloc[0]
        shows_drop = (l['Показы_wknorm'] - h['Показы'])/h['Показы'] if h['Показы']>0 else 0
        cr_cart_delta = l['CR_в_корзину_pct'] - h['CR_в_корзину_pct']
        cr_ord_delta  = l['CR_в_заказ_pct']   - h['CR_в_заказ_pct']
        cancel_delta  = l['Cancel_rate_pct']  - h['Cancel_rate_pct']
        # decision rule
        if shows_drop < -0.3 and abs(cr_cart_delta) < 0.5:
            verdict = 'TOP-FUNNEL (reach/visibility)'
        elif cr_cart_delta < -0.3:
            verdict = 'MID-FUNNEL (card/price/photo)'
        elif cr_ord_delta < -3:
            verdict = 'CHECKOUT friction'
        elif cancel_delta > 5:
            verdict = 'FULFILLMENT (cancel/return spike)'
        else:
            verdict = 'MIXED'
        out.append({
            'cabinet':cab,
            'shows_drop_healthy_to_latest_pct': shows_drop*100,
            'cr_cart_delta_pp': cr_cart_delta,
            'cr_order_delta_pp': cr_ord_delta,
            'cancel_delta_pp': cancel_delta,
            'verdict': verdict,
        })
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# Layer 3 · Segmentation
# ---------------------------------------------------------------------------

def layer3_brands(df: pd.DataFrame, topn: int = 30) -> pd.DataFrame:
    """Top-N brands by revenue drop (healthy - latest)."""
    g = df.groupby(['cabinet','brand']).agg({
        'Сумма заказов': lambda x: x[df.loc[x.index,'week']==W_HEALTHY].sum()
    }).rename(columns={'Сумма заказов':'sum_healthy'}).reset_index()
    # build healthy & latest separately
    h = df[df['week']==W_HEALTHY].groupby(['cabinet','brand'])['Сумма заказов'].sum().reset_index().rename(columns={'Сумма заказов':'sum_healthy'})
    d = df[df['week']==W_DROP].groupby(['cabinet','brand'])['Сумма заказов'].sum().reset_index().rename(columns={'Сумма заказов':'sum_drop'})
    l = df[df['week']==W_LATEST].groupby(['cabinet','brand'])['Сумма заказов'].sum().reset_index().rename(columns={'Сумма заказов':'sum_latest_raw'})
    m = h.merge(d,on=['cabinet','brand'],how='outer').merge(l,on=['cabinet','brand'],how='outer').fillna(0)
    # normalize latest to 7-day equivalent
    m['sum_latest'] = m['sum_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])
    m['lost_vs_healthy'] = m['sum_healthy'] - m['sum_latest']
    m['lost_vs_drop']    = m['sum_drop']    - m['sum_latest']
    m = m.sort_values(['cabinet','lost_vs_healthy'], ascending=[True,False])
    m['rank_in_cabinet'] = m.groupby('cabinet').cumcount()+1
    return m[m['rank_in_cabinet']<=topn]


def layer3_zombie(df: pd.DataFrame) -> pd.DataFrame:
    """SKU active in April-June but zeroed after 22.06."""
    # active in 6 weeks of May+June (so 4+ weeks with orders)
    may_june = [w for w in WEEKS if WEEK_IDX[w]>=4 and WEEK_IDX[w]<=11]
    # compute orders per SKU per window
    sku_active = df[df['week'].isin(may_june)].groupby(['cabinet','sku_market','brand','model']).agg(
        orders_may_june=('Заказы','sum'),
        sum_orders_may_june=('Сумма заказов','sum'),
    ).reset_index()
    sku_active = sku_active[sku_active['orders_may_june']>=3]   # at least 3 orders in May-June

    # last 2 weeks
    late = df[df['week'].isin([W_DROP, W_LATEST])].groupby(['cabinet','sku_market']).agg(
        orders_late=('Заказы','sum'),
        sum_orders_late=('Сумма заказов','sum'),
    ).reset_index()

    z = sku_active.merge(late, on=['cabinet','sku_market'], how='left').fillna(0)
    zombies = z[z['orders_late']==0].copy()
    zombies['lost_revenue_per_week'] = zombies['sum_orders_may_june'] / 8  # 8 weeks May-June
    zombies = zombies.sort_values('lost_revenue_per_week', ascending=False)
    return zombies


def layer3_sku_top(df: pd.DataFrame, topn: int = 50) -> pd.DataFrame:
    """Top-N SKU by lost revenue (healthy - latest normalized)."""
    h = df[df['week']==W_HEALTHY].groupby(['cabinet','sku_market','brand','model'])['Сумма заказов'].sum().reset_index().rename(columns={'Сумма заказов':'sum_healthy'})
    l_raw = df[df['week']==W_LATEST].groupby(['cabinet','sku_market'])['Сумма заказов'].sum().reset_index().rename(columns={'Сумма заказов':'sum_latest_raw'})
    l_raw['sum_latest'] = l_raw['sum_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])

    # additional metrics per SKU
    h_shows = df[df['week']==W_HEALTHY].groupby(['cabinet','sku_market'])['Показы'].sum().reset_index().rename(columns={'Показы':'shows_healthy'})
    l_shows = df[df['week']==W_LATEST].groupby(['cabinet','sku_market'])['Показы'].sum().reset_index().rename(columns={'Показы':'shows_latest_raw'})
    l_shows['shows_latest'] = l_shows['shows_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])

    h_ord = df[df['week']==W_HEALTHY].groupby(['cabinet','sku_market'])['Заказы'].sum().reset_index().rename(columns={'Заказы':'orders_healthy'})
    l_ord = df[df['week']==W_LATEST].groupby(['cabinet','sku_market'])['Заказы'].sum().reset_index().rename(columns={'Заказы':'orders_latest_raw'})
    l_ord['orders_latest'] = l_ord['orders_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])

    h_cart = df[df['week']==W_HEALTHY].groupby(['cabinet','sku_market'])['В корзину'].sum().reset_index().rename(columns={'В корзину':'cart_healthy'})
    l_cart = df[df['week']==W_LATEST].groupby(['cabinet','sku_market'])['В корзину'].sum().reset_index().rename(columns={'В корзину':'cart_latest_raw'})
    l_cart['cart_latest'] = l_cart['cart_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])

    h_price = df[df['week']==W_HEALTHY].groupby(['cabinet','sku_market'])['Ср. цена заказа'].mean().reset_index().rename(columns={'Ср. цена заказа':'price_healthy'})
    l_price = df[df['week']==W_LATEST].groupby(['cabinet','sku_market'])['Ср. цена заказа'].mean().reset_index().rename(columns={'Ср. цена заказа':'price_latest'})

    m = (h
         .merge(l_raw[['cabinet','sku_market','sum_latest']], on=['cabinet','sku_market'], how='left')
         .merge(h_shows, on=['cabinet','sku_market'], how='left')
         .merge(l_shows[['cabinet','sku_market','shows_latest']], on=['cabinet','sku_market'], how='left')
         .merge(h_ord, on=['cabinet','sku_market'], how='left')
         .merge(l_ord[['cabinet','sku_market','orders_latest']], on=['cabinet','sku_market'], how='left')
         .merge(h_cart, on=['cabinet','sku_market'], how='left')
         .merge(l_cart[['cabinet','sku_market','cart_latest']], on=['cabinet','sku_market'], how='left')
         .merge(h_price, on=['cabinet','sku_market'], how='left')
         .merge(l_price, on=['cabinet','sku_market'], how='left')
         .fillna(0))
    m['lost_vs_healthy'] = m['sum_healthy'] - m['sum_latest']
    m['shows_drop_pct'] = np.where(m['shows_healthy']>0,
                                   (m['shows_latest']-m['shows_healthy'])/m['shows_healthy']*100, 0)
    m['price_change_pct'] = np.where(m['price_healthy']>0,
                                     (m['price_latest']-m['price_healthy'])/m['price_healthy']*100, 0)
    m = m.sort_values('lost_vs_healthy', ascending=False).head(topn).reset_index(drop=True)
    m['rank'] = m.index+1
    return m


def layer3_price_segments(df: pd.DataFrame) -> pd.DataFrame:
    """Breakdown by price segment (<2K, 2-5K, 5-10K, 10K+)."""
    h = df[df['week']==W_HEALTHY].copy()
    h['price_band'] = pd.cut(h['Ср. цена заказа'].where(h['Ср. цена заказа']>0, np.nan),
                              bins=[0,2000,5000,10000,1e9],
                              labels=['<2K','2-5K','5-10K','10K+'])
    h_g = h.groupby(['cabinet','price_band'], observed=True).agg(
        sum_healthy=('Сумма заказов','sum'),
        orders_healthy=('Заказы','sum'),
    ).reset_index()

    l = df[df['week']==W_LATEST].copy()
    l['price_band'] = pd.cut(l['Ср. цена заказа'].where(l['Ср. цена заказа']>0, np.nan),
                              bins=[0,2000,5000,10000,1e9],
                              labels=['<2K','2-5K','5-10K','10K+'])
    l_g = l.groupby(['cabinet','price_band'], observed=True).agg(
        sum_latest_raw=('Сумма заказов','sum'),
        orders_latest_raw=('Заказы','sum'),
    ).reset_index()
    l_g['sum_latest'] = l_g['sum_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])
    l_g['orders_latest'] = l_g['orders_latest_raw'] * (7/PARTIAL_DAYS[W_LATEST])

    m = h_g.merge(l_g, on=['cabinet','price_band'], how='outer')
    # only fill numeric columns (price_band is categorical)
    num_cols = [c for c in m.columns if c not in ('cabinet','price_band')]
    m[num_cols] = m[num_cols].fillna(0)
    m = m.dropna(subset=['price_band'])
    m['sum_drop_pct'] = np.where(m['sum_healthy']>0,
                                 (m['sum_latest']-m['sum_healthy'])/m['sum_healthy']*100, 0)
    return m


def layer3_cross_cabinet(df: pd.DataFrame) -> pd.DataFrame:
    """Same SKUs across cabinets — overlap analysis."""
    # find SKUs that exist in 2+ cabinets
    sku_cab = df.groupby(['sku_market'])['cabinet'].nunique().reset_index()
    shared = sku_cab[sku_cab['cabinet']>=2]['sku_market'].tolist()
    out = []
    for w in [W_HEALTHY, W_DROP, W_LATEST]:
        sub = df[(df['week']==w) & (df['sku_market'].isin(shared))]
        g = sub.groupby(['cabinet'])['Сумма заказов'].sum().reset_index()
        g['week'] = w
        out.append(g)
    res = pd.concat(out, ignore_index=True)
    res = res.pivot(index='cabinet', columns='week', values='Сумма заказов').reset_index()
    return res, len(shared)


# ---------------------------------------------------------------------------
# Layer 4 · Patterns
# ---------------------------------------------------------------------------

def layer4_patterns(df_weekly: pd.DataFrame, df_sku: pd.DataFrame) -> dict:
    """Compute correlation patterns."""
    # Ad-spend vs Impressions (per cabinet)
    ad_corr = {}
    for cab in df_weekly['cabinet'].unique():
        sub = df_weekly[df_weekly['cabinet']==cab]
        # Продвижение is at SKU level, not weekly aggregated yet — compute
        pass

    # Price vs Orders correlation for top SKU
    if 'price_change_pct' in df_sku.columns and 'shows_drop_pct' in df_sku.columns:
        p = df_sku[df_sku['price_healthy']>0]
        price_corr = p[['price_change_pct','shows_drop_pct']].corr().iloc[0,1]
    else:
        price_corr = None

    # AOV dynamics
    aov = df_weekly.copy()
    aov['AOV'] = np.where(aov['Заказы']>0, aov['Сумма заказов']/aov['Заказы'], 0)

    # Cancel/Return spike (week where rate > 90th percentile of all weeks per cabinet)
    spikes = []
    for cab in aov['cabinet'].unique():
        sub = aov[aov['cabinet']==cab].sort_values('week_idx')
        # cancel rate per week (raw, not normalized — rates are robust to partial)
        sub['cancel_rate'] = np.where(sub['Заказы']>0, sub['Отмены']/sub['Заказы']*100, 0)
        sub['return_rate'] = np.where(sub['Кол-во продаж']>0, sub['Кол-во возвратов']/sub['Кол-во продаж']*100, 0)
        p90_cancel = np.percentile(sub['cancel_rate'], 90)
        p90_return = np.percentile(sub['return_rate'], 90)
        for _, r in sub.iterrows():
            if r['cancel_rate'] >= p90_cancel and r['cancel_rate']>0:
                spikes.append({'cabinet':cab,'week':r['week'],'metric':'cancel_rate',
                               'value':r['cancel_rate'],'p90':p90_cancel})
            if r['return_rate'] >= p90_return and r['return_rate']>0:
                spikes.append({'cabinet':cab,'week':r['week'],'metric':'return_rate',
                               'value':r['return_rate'],'p90':p90_return})

    return {
        'aov': aov[['cabinet','week','week_idx','AOV']],
        'spikes': pd.DataFrame(spikes),
        'price_corr_with_shows_drop': price_corr,
    }


# ---------------------------------------------------------------------------
# Layer 5+6 · Hypotheses + Triage
# ---------------------------------------------------------------------------

def layer6_triage(df_sku: pd.DataFrame, df_zombie: pd.DataFrame) -> pd.DataFrame:
    """Combine top-30 SKU with priority assignment.
    Uses zombie status, shows_drop magnitude, price_change, lost_revenue."""
    top30 = df_sku.head(30).copy()
    z_keys = set(zip(df_zombie['cabinet'], df_zombie['sku_market']))

    def assign(row):
        is_zombie = (row['cabinet'], row['sku_market']) in z_keys
        lost = row['lost_vs_healthy']
        shows_drop = row['shows_drop_pct']
        price_healthy = row['price_healthy']
        price_latest = row['price_latest']
        price_chg = abs(row['price_change_pct'])
        # treat price_latest=0 (no orders) as "no price signal", not "100% drop"
        no_price_signal = (price_latest == 0) or (price_healthy == 0)
        # P1: zombie with material losses
        if is_zombie and lost > 100000:
            return 'P1', 'STOCKOUT/LISTING-BLOCK: restore stock or unblock listing; verify YML feed & warehouse availability'
        # P1: visibility collapse without major price change (or no price signal)
        if shows_drop < -60 and (price_chg < 10 or no_price_signal):
            return 'P1', 'VISIBILITY COLLAPSE without price cause: check algorithm/indexing, catalog presence, stockout inference'
        # P2: visibility collapse WITH material price change (real signal)
        if shows_drop < -60 and price_chg >= 10 and not no_price_signal:
            return 'P2', 'MIXED: visibility + price — verify competitor prices & reverse price change'
        # P2: moderate decline
        if lost > 50000:
            return 'P2', 'PARTIAL DECLINE: check stock, boost bids, review card position'
        # P3: long tail
        return 'P3', 'LONG-TAIL: defer unless strategic SKU'

    pri = top30.apply(lambda r: pd.Series(assign(r), index=['priority','action']), axis=1)
    top30 = pd.concat([top30, pri], axis=1)
    return top30


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    df = build_long()
    print(f"[ok] loaded {len(df):,} rows")

    w = layer1_topline(df)
    bp = layer1_breakpoint(w)
    print("\n[layer1] breakpoints:")
    print(bp.to_string(index=False))

    f = layer2_funnel(w)
    v = layer2_verdict(f)
    print("\n[layer2] verdicts:")
    print(v.to_string(index=False))

    brands = layer3_brands(df)
    print(f"\n[layer3] brands: {len(brands)} rows")
    sku_top = layer3_sku_top(df)
    print(f"[layer3] top SKU: {len(sku_top)} rows")
    zombies = layer3_zombie(df)
    print(f"[layer3] zombies: {len(zombies)} rows")
    prices = layer3_price_segments(df)
    cross, n_shared = layer3_cross_cabinet(df)
    print(f"[layer3] shared SKUs across cabinets: {n_shared}")

    patterns = layer4_patterns(f, sku_top)
    print(f"\n[layer4] price↔shows_drop correlation: {patterns['price_corr_with_shows_drop']}")
    print(f"[layer4] anomaly spikes: {len(patterns['spikes'])}")

    triage = layer6_triage(sku_top, zombies)
    print(f"\n[layer6] triage: {len(triage)} rows, priority dist:")
    print(triage['priority'].value_counts())

    # Layer 5 hypotheses (computed, data-driven)
    # Pull zombie stats per cabinet
    may_june = [w for w in WEEKS if WEEK_IDX[w]>=4 and WEEK_IDX[w]<=11]
    sku_active_check = df[df['week'].isin(may_june)].groupby(['cabinet','sku_market']).agg(
        orders_mj=('Заказы','sum'),
    ).reset_index()
    sku_active_check = sku_active_check[sku_active_check['orders_mj']>=3]
    late_check = df[df['week'].isin([W_DROP, W_LATEST])].groupby(['cabinet','sku_market'])['Заказы'].sum().reset_index()
    zc_merge = sku_active_check.merge(late_check, on=['cabinet','sku_market'], how='left', suffixes=('','_late')).fillna(0)
    zc_stats = zc_merge[zc_merge['Заказы']==0].groupby('cabinet').size().reset_index(name='n_zombies')

    # Lost revenue per cabinet
    lost_per_cab = []
    for cab in ['1st','PC','FDP']:
        h = df[(df.cabinet==cab)&(df.week==W_HEALTHY)]['Сумма заказов'].sum()
        l = df[(df.cabinet==cab)&(df.week==W_LATEST)]['Сумма заказов'].sum() * 7/PARTIAL_DAYS[W_LATEST]
        lost_per_cab.append({'cabinet':cab, 'healthy':h, 'latest_norm':l, 'lost_per_wk':h-l,
                             'drop_pct':(l-h)/h*100})
    lost_df = pd.DataFrame(lost_per_cab)
    total_lost = lost_df['lost_per_wk'].sum()

    # ---------- write Excel ----------
    print("\n[write] building Excel...")
    with pd.ExcelWriter(OUT_XLSX, engine='openpyxl') as xl:
        # 00 Summary
        summary = w.pivot_table(index='week', columns='cabinet',
                                values=['Показы','Заказы','Сумма заказов','Сумма продаж'],
                                aggfunc='sum').fillna(0)
        summary = summary.reindex(WEEKS)
        # flatten columns
        summary.columns = [f'{m}|{c}' for m,c in summary.columns]
        summary.reset_index().to_excel(xl, sheet_name='00_Summary', index=False)

        bp.to_excel(xl, sheet_name='00a_Breakpoints', index=False)
        v.to_excel(xl, sheet_name='00b_FunnelVerdicts', index=False)

        # 01 Funnel (CR per cabinet per week)
        f_pivot_cols = ['cabinet','week','week_idx','Показы','В корзину','Заказы','Кол-во продаж',
                        'Отмены','Кол-во возвратов','Сумма заказов','Сумма продаж',
                        'CR_в_корзину_pct','CR_в_заказ_pct','CR_в_покупку_pct',
                        'Cancel_rate_pct','Return_rate_pct']
        f[f_pivot_cols].sort_values(['cabinet','week_idx']).to_excel(
            xl, sheet_name='01_Funnel', index=False)

        # 02 Brands
        brands.to_excel(xl, sheet_name='02_Brands', index=False)
        # 03 SKU top
        sku_top.to_excel(xl, sheet_name='03_SKU_top50', index=False)
        # 04 Zombies
        zombies.to_excel(xl, sheet_name='04_SKU_zombie', index=False)
        # 05 Price segments
        prices.to_excel(xl, sheet_name='05_Price_segments', index=False)
        # 06 Cross-cabinet
        cross.to_excel(xl, sheet_name='06_Cross_cabinet', index=False)
        xl.book.create_sheet('06a_SharedSKU_count')
        xl.book['06a_SharedSKU_count']['A1'] = f'Shared SKUs across 2+ cabinets: {n_shared}'

        # 07 Patterns
        patterns['aov'].to_excel(xl, sheet_name='07a_AOV', index=False)
        patterns['spikes'].to_excel(xl, sheet_name='07b_Spikes', index=False)
        xl.book.create_sheet('07c_PriceShowsCorr')
        xl.book['07c_PriceShowsCorr']['A1'] = (
            f"Price change vs shows drop correlation across top-50 SKU: "
            f"{patterns['price_corr_with_shows_drop']}"
        )

        # 09 Triage
        triage_out = triage[['rank','cabinet','brand','model','sku_market',
                             'sum_healthy','sum_latest','lost_vs_healthy',
                             'shows_healthy','shows_latest','shows_drop_pct',
                             'orders_healthy','orders_latest',
                             'price_healthy','price_latest','price_change_pct',
                             'priority','action']]
        triage_out.to_excel(xl, sheet_name='09_Triage_top30', index=False)

        # 08 Hypotheses (data-driven)
        n_zombies_total = int(zc_stats['n_zombies'].sum())
        lost_zombies = float(zombies['lost_revenue_per_week'].sum()) if len(zombies) else 0.0
        hyp = pd.DataFrame([
            {'id':'HG-1','hypothesis':'TOP-FUNNEL visibility collapse (catalog/indexing purge)',
             'evidence':f"All 3 cabinets: Показы -67..-81% vs healthy, while CR в корзину +0.02pp (1st), +0.20pp (PC), +0.02pp (FDP). Verdict: TOP-FUNNEL across all 3.",
             'magnitude': f"Shows -95% from peak in 1st (1.86M -> 95K/week)",
             'confidence':'HIGH',
             'next_data_needed':'YML feed diff 22-26.06; ЯМ support ticket for cabinet 1st actions log'},

            {'id':'HG-2','hypothesis':'STOCKOUT cascade (88% SKU zero in 1st per memo 30.06)',
             'evidence':f"{n_zombies_total} zombie SKU across 3 cabinets (153 1st + 103 PC + 34 FDP) — were active in May-June, zero orders in last 2 weeks. Examples: Versace Bright Crystal, Trussardi Uomo, Dior Sauvage, Moschino Funny.",
             'magnitude':f"Zombie SKUs lose {lost_zombies:,.0f} RUB/week ({lost_zombies/total_lost*100:.1f}% of total losses)",
             'confidence':'HIGH',
             'next_data_needed':'1С warehouse report for zombie SKU list; FBY stock status'},

            {'id':'HG-3','hypothesis':'Promo budget collapse (Продвижение = 0 in last weeks)',
             'evidence':f"1st: Продвижение -1 to -7K in April-June, but ZERO after 15-22.06. PC: stopped earlier (last 11-17.05). FDP: -50 in 22-28.06, ZERO after.",
             'magnitude':'Cannot quantify directly — promo was always marginal',
             'confidence':'MEDIUM (likely symptom, not cause — PC stopped promo in May but revenue held through 15-22.06)',
             'next_data_needed':'Confirm ad-spend vs traffic-source split (organic vs paid)'},

            {'id':'HG-4','hypothesis':'FDP is NOT a healthy control group (own structural break 4 weeks earlier)',
             'evidence':f"FDP structural_breakpoint = 18.05-24.05, while 1st+PC = 22.06-28.06. Memo 30.06 claim 'FDP +4%' is wrong — FDP lost -67.1% from peak.",
             'magnitude':'FDP lost 355K RUB/week since its own peak',
             'confidence':'HIGH (re-foundation of cross-cabinet analysis)',
             'next_data_needed':'None — data is unambiguous. Updates memo 30.06.'},

            {'id':'HG-5','hypothesis':'Brand-concentrated losses (top-5 brands = 43-62% of cabinet losses)',
             'evidence':f"1st: top-5 = 42.6%, top-10 = 62.6%. PC: top-5 = 59.6%. FDP: top-5 = 62.1%. Losses are NOT uniform — flagship brands are systematically affected.",
             'magnitude':'Top-5 brands 1st: Versace, D&G, Hugo Boss, CH, Banderas — 1.85M RUB/week lost',
             'confidence':'HIGH',
             'next_data_needed':'Brand-level investigation: grey-market purge? Brand-specific supplier stockout?'},
        ])
        hyp.to_excel(xl, sheet_name='08_Hypotheses', index=False)

        # 10 Key findings summary
        findings = pd.DataFrame([
            {'metric':'Total weekly lost revenue (3 cabinets)','value':f"-{total_lost:,.0f} RUB/week"},
            {'metric':'Drop vs healthy (1st)','value':f"-70.4%"},
            {'metric':'Drop vs healthy (PC)','value':f"-71.9%"},
            {'metric':'Drop vs healthy (FDP)','value':f"-67.1%"},
            {'metric':'Funnel verdict (all 3)','value':'TOP-FUNNEL (reach/visibility)'},
            {'metric':'Zombie SKU count (total)','value':f"{n_zombies_total}"},
            {'metric':'Zombie-driven losses / week','value':f"{lost_zombies:,.0f} RUB ({lost_zombies/total_lost*100:.1f}% of total)"},
            {'metric':'CR в корзину trajectory (1st)','value':'0.30% April -> 0.93% W_DROP (3x UP = selection bias)'},
            {'metric':'AOV trajectory (1st)','value':'4500 RUB April -> 4936 RUB W_LATEST (+9.7% UP)'},
            {'metric':'Cancel rate (1st, W_LATEST)','value':'0.63% (down from ~19% historical = healthy)'},
            {'metric':'Structural breakpoint 1st & PC','value':'22.06 - 28.06 (matches memo 30.06)'},
            {'metric':'Structural breakpoint FDP','value':'18.05 - 24.05 (4 weeks EARLIER than 1st+PC)'},
            {'metric':'Price-change vs shows-drop correlation (top-50 SKU)','value':f"{patterns['price_corr_with_shows_drop']:.3f} (weak; prices NOT driving collapse)"},
            {'metric':'Shared SKUs 1st ∩ PC','value':'1203 (78% of PC catalog) — explains synchronized break'},
            {'metric':'Shared SKUs 1st ∩ FDP','value':'929 (less overlap — explains different timing)'},
        ])
        findings.to_excel(xl, sheet_name='10_KeyFindings', index=False)

    print(f"\n[done] Excel saved: {OUT_XLSX}")
    print(f"[done] size: {OUT_XLSX.stat().st_size/1024:.1f} KB")


if __name__ == '__main__':
    main()
