"""
Iran Conflict Intelligence Dashboard
Industrial-grade geopolitical analytics terminal
"""

import streamlit as st
import pandas as pd
import numpy as np
from html import escape
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="IRAN CONFLICT INTELLIGENCE TERMINAL",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── GLOBAL THEME ───────────────────────────────────────────────────────────────
THEME = dict(
    bg="#0a0c0f",
    surface="#111418",
    surface2="#181c22",
    border="#1e2530",
    accent="#e85d26",
    accent2="#f59e0b",
    accent3="#3b82f6",
    accent4="#10b981",
    text="#f5f8fc",
    muted="#c3cfdf",
    danger="#ef4444",
    gold="#fbbf24",
    plot_bg="#0d1117",
    grid="#1a2030",
)

PLOTLY_LAYOUT = dict(
    paper_bgcolor=THEME["plot_bg"],
    plot_bgcolor=THEME["plot_bg"],
    font=dict(family="'Courier New', monospace", color=THEME["text"], size=11),
    margin=dict(l=48, r=20, t=48, b=36),
    xaxis=dict(gridcolor=THEME["grid"], zeroline=False, linecolor=THEME["border"]),
    yaxis=dict(gridcolor=THEME["grid"], zeroline=False, linecolor=THEME["border"]),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        bordercolor=THEME["border"],
        borderwidth=1,
        font=dict(color="#ffffff"),
    ),
    hovermode="x unified",
    hoverlabel=dict(bgcolor="#1e2530", bordercolor=THEME["border"], font_color=THEME["text"]),
)

EVENTS = [
    {"date": "2026-03-06", "label": "AIRSTRIKES", "color": THEME["danger"]},
    {"date": "2026-03-18", "label": "OIL FACILITY ATTACKS", "color": THEME["accent2"]},
    {"date": "2026-03-30", "label": "STRAIT CLOSURE", "color": THEME["accent3"]},
]

REQUIRED_COLUMNS = [
    "Date", "Daily_Attacks", "Fatalities",
    "Inflation_Pressure_Idx", "Estimated_CO2_Tonnes",
    "Conflict_Intensity_Index", "Oil_Price", "Gold", "Stock_Index",
]

# ─── CSS ────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Barlow+Condensed:wght@300;400;600;700;900&display=swap');

html, body, [class*="css"] {{
    background-color: {THEME['bg']} !important;
    color: {THEME['text']} !important;
    font-family: 'Barlow Condensed', sans-serif;
}}

.stApp {{
    background-color: {THEME['bg']};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background-color: {THEME['surface']} !important;
    border-right: 1px solid {THEME['border']};
}}
section[data-testid="stSidebar"] * {{
    color: {THEME['text']} !important;
}}

/* Main header */
.dashboard-header {{
    background: linear-gradient(135deg, {THEME['surface']} 0%, #0e1520 100%);
    border: 1px solid {THEME['border']};
    border-left: 3px solid {THEME['accent']};
    padding: 16px 24px;
    margin-bottom: 20px;
}}
.dashboard-title {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.6rem;
    color: {THEME['accent']};
    letter-spacing: 0.15em;
    margin: 0;
    text-transform: uppercase;
}}
.dashboard-sub {{
    font-size: 0.75rem;
    color: {THEME['muted']};
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin: 4px 0 0 0;
}}

/* Status bar */
.status-bar {{
    display: flex;
    align-items: center;
    gap: 16px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: {THEME['muted']};
    letter-spacing: 0.1em;
    border-top: 1px solid {THEME['border']};
    margin-top: 8px;
    padding-top: 8px;
}}
.status-dot {{
    width: 6px; height: 6px; border-radius: 50%;
    background: {THEME['accent4']};
    animation: pulse 2s infinite;
    display: inline-block; margin-right: 4px;
}}
@keyframes pulse {{
    0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }}
}}

/* KPI cards */
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 1px;
    background: {THEME['border']};
    border: 1px solid {THEME['border']};
    margin-bottom: 20px;
}}
.kpi-card {{
    background: {THEME['surface']};
    padding: 16px 18px;
    position: relative;
}}
.kpi-card::before {{
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, {THEME['accent']}, transparent);
}}
.kpi-label {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.62rem;
    color: {THEME['muted']};
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 6px;
}}
.kpi-value {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 1.5rem;
    font-weight: 700;
    color: {THEME['text']};
    line-height: 1;
}}
.kpi-value.danger {{ color: {THEME['danger']}; }}
.kpi-value.warning {{ color: {THEME['accent2']}; }}
.kpi-value.success {{ color: {THEME['accent4']}; }}
.kpi-value.info {{ color: {THEME['accent3']}; }}
.kpi-value.gold {{ color: {THEME['gold']}; }}
.kpi-delta {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.68rem;
    margin-top: 4px;
}}

/* Section headers */
.section-header {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: {THEME['accent']};
    border-bottom: 1px solid {THEME['border']};
    padding-bottom: 8px;
    margin: 28px 0 16px 0;
    display: flex;
    align-items: center;
    gap: 12px;
}}
.section-header::before {{
    content: '▸';
    color: {THEME['accent']};
}}

/* Chart containers */
.chart-container {{
    background: {THEME['surface']};
    border: 1px solid {THEME['border']};
    padding: 4px;
    margin-bottom: 16px;
}}
.chart-label {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 0.2em;
    color: {THEME['muted']};
    padding: 6px 10px 2px 10px;
    text-transform: uppercase;
}}

/* Insight cards */
.insight-panel {{
    background: {THEME['surface2']};
    border: 1px solid {THEME['border']};
    border-left: 2px solid {THEME['accent3']};
    padding: 14px 18px;
    margin: 6px 0;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 0.9rem;
    line-height: 1.5;
    color: {THEME['text']};
}}
.insight-panel.warning {{ border-left-color: {THEME['accent2']}; }}
.insight-panel.danger {{ border-left-color: {THEME['danger']}; }}
.insight-panel.success {{ border-left-color: {THEME['accent4']}; }}
.insight-label {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.6rem;
    color: {THEME['text']};
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin-bottom: 4px;
}}
.insight-panel strong {{
    color: #ffffff;
}}

/* Table */
.stDataFrame {{ border: 1px solid {THEME['border']}; }}
.stDataFrame td, .stDataFrame th {{
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.78rem !important;
    background-color: {THEME['surface']} !important;
    color: {THEME['text']} !important;
    border-color: {THEME['border']} !important;
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
    background: {THEME['surface']} !important;
    border-bottom: 1px solid {THEME['border']};
    gap: 0;
}}
.stTabs [data-baseweb="tab"] {{
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.12em;
    color: {THEME['muted']} !important;
    border-radius: 0 !important;
    padding: 10px 20px !important;
    border-bottom: 2px solid transparent;
    background: transparent !important;
}}
.stTabs [aria-selected="true"] {{
    color: {THEME['accent']} !important;
    border-bottom: 2px solid {THEME['accent']} !important;
    background: transparent !important;
}}

/* Slider, selectbox, checkbox */
.stSlider [data-testid="stSliderThumb"] {{ background: {THEME['accent']} !important; }}
.stSlider [data-testid="stSliderTrackFill"] {{ background: {THEME['accent']} !important; }}

/* Sidebar date/select controls */
section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] > div {{
    background-color: {THEME['surface2']} !important;
    border-color: {THEME['border']} !important;
}}
section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] * {{
    color: {THEME['text']} !important;
}}
section[data-testid="stSidebar"] .stDateInput [data-baseweb="input"] > div {{
    background-color: {THEME['surface2']} !important;
    border-color: {THEME['border']} !important;
}}
section[data-testid="stSidebar"] .stDateInput input {{
    color: {THEME['text']} !important;
}}
section[data-testid="stSidebar"] .stDateInput button {{
    background-color: {THEME['surface2']} !important;
    color: {THEME['text']} !important;
    border-color: {THEME['border']} !important;
}}
section[data-testid="stSidebar"] .stDateInput svg {{
    fill: {THEME['text']} !important;
}}

/* Dropdown and datepicker popovers */
div[role="listbox"] {{
    background-color: {THEME['surface']} !important;
    border: 1px solid {THEME['border']} !important;
}}
div[role="option"] {{
    background-color: {THEME['surface']} !important;
    color: {THEME['text']} !important;
}}
div[role="option"]:hover {{
    background-color: {THEME['surface2']} !important;
}}
div[role="option"][aria-selected="true"] {{
    background-color: {THEME['surface2']} !important;
    color: {THEME['text']} !important;
}}
[data-baseweb="calendar"] {{
    background-color: {THEME['surface']} !important;
    border: 1px solid {THEME['border']} !important;
}}
[data-baseweb="calendar"] * {{
    color: {THEME['text']} !important;
}}
div[data-baseweb="popover"] {{
    background-color: {THEME['surface']} !important;
    border: 1px solid {THEME['border']} !important;
}}
[data-baseweb="calendar"] [role="gridcell"] {{
    background-color: {THEME['surface']} !important;
}}
[data-baseweb="calendar"] [role="gridcell"]:hover {{
    background-color: {THEME['surface2']} !important;
}}
[data-baseweb="calendar"] button {{
    color: {THEME['text']} !important;
    background-color: transparent !important;
}}
[data-baseweb="calendar"] [aria-selected="true"],
[data-baseweb="calendar"] [aria-selected="true"] * {{
    background-color: {THEME['accent']} !important;
    color: #ffffff !important;
}}
[data-baseweb="calendar"] [aria-disabled="true"] {{
    color: {THEME['muted']} !important;
    opacity: 0.65 !important;
}}

/* Sidebar labels */
.stSidebar .stMarkdown p {{
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    color: {THEME['muted']};
    letter-spacing: 0.1em;
    text-transform: uppercase;
}}

/* Scrollbar */
::-webkit-scrollbar {{ width: 4px; }}
::-webkit-scrollbar-track {{ background: {THEME['bg']}; }}
::-webkit-scrollbar-thumb {{ background: {THEME['border']}; }}
::-webkit-scrollbar-thumb:hover {{ background: {THEME['accent']}; }}

/* Corr badge */
.corr-badge {{
    display: inline-block;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    padding: 2px 10px;
    border-radius: 2px;
    margin-left: 8px;
}}
.corr-pos {{ background: rgba(16,185,129,0.15); color: {THEME['accent4']}; border: 1px solid {THEME['accent4']}; }}
.corr-neg {{ background: rgba(239,68,68,0.15); color: {THEME['danger']}; border: 1px solid {THEME['danger']}; }}
.corr-neu {{ background: rgba(100,116,139,0.15); color: {THEME['muted']}; border: 1px solid {THEME['muted']}; }}

/* Download button */
.stDownloadButton button {{
    background: transparent !important;
    border: 1px solid {THEME['accent']} !important;
    color: {THEME['accent']} !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border-radius: 0 !important;
}}
.stDownloadButton button:hover {{
    background: rgba(232,93,38,0.12) !important;
}}

/* Hide Streamlit defaults */
#MainMenu {{ visibility: hidden; }}
footer {{ visibility: hidden; }}
header {{
    visibility: visible;
    background: transparent !important;
}}
/* Keep toolbar visible so the sidebar collapsed toggle remains accessible. */
header [data-testid="stToolbar"] {{ display: flex !important; }}
header [data-testid="stDecoration"] {{ display: none !important; }}
header [data-testid="stStatusWidget"] {{ display: none !important; }}
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"] {{
    background-color: {THEME['surface']} !important;
    border: 1px solid {THEME['border']} !important;
    border-radius: 8px !important;
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    z-index: 1000 !important;
}}
[data-testid="collapsedControl"] svg,
[data-testid="stSidebarCollapsedControl"] svg {{
    fill: {THEME['text']} !important;
}}
.block-container {{ padding: 16px 28px !important; max-width: 100% !important; }}
</style>
""", unsafe_allow_html=True)


# ─── HELPERS ────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv("final_master_dataset.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df.sort_values("Date").reset_index(drop=True)


def prep_series(series: pd.Series, window: int, normalize: bool) -> pd.Series:
    result = series.astype(float)
    if window > 1:
        result = result.rolling(window, min_periods=1).mean()
    if normalize:
        std = result.std(ddof=0)
        if std and std > 0:
            result = (result - result.mean()) / std
    return result


def safe_corr(a: pd.Series, b: pd.Series) -> float:
    v = a.corr(b)
    return 0.0 if pd.isna(v) else float(v)


def pct_chg(first: float, last: float) -> float:
    if pd.isna(first) or pd.isna(last) or first == 0:
        return 0.0
    return ((last - first) / first) * 100


def corr_badge(r: float) -> str:
    if r > 0.2:
        return f'<span class="corr-badge corr-pos">r = {r:+.3f}</span>'
    elif r < -0.2:
        return f'<span class="corr-badge corr-neg">r = {r:+.3f}</span>'
    else:
        return f'<span class="corr-badge corr-neu">r = {r:+.3f}</span>'


def apply_plotly_theme(fig, title=""):
    updates = dict(PLOTLY_LAYOUT)
    updates["title"] = dict(text=title, font=dict(family="'Share Tech Mono', monospace", size=12, color=THEME["muted"]), x=0.01)
    fig.update_layout(**updates)
    return fig


def lag_corr_frame(df, source, target, max_lag):
    rows = []
    for lag in range(1, max_lag + 1):
        rows.append({"Lag_Days": lag, "Correlation": df[source].shift(lag).corr(df[target])})
    return pd.DataFrame(rows)


def event_impact_table(df, events, window):
    rows = []
    for ev in events:
        ed = pd.Timestamp(ev["date"])
        pre = df[(df["Date"] < ed) & (df["Date"] >= ed - pd.Timedelta(days=window))]
        post = df[(df["Date"] > ed) & (df["Date"] <= ed + pd.Timedelta(days=window))]
        if pre.empty or post.empty:
            continue
        def pct(col):
            pre_mean = pre[col].mean()
            post_mean = post[col].mean()
            if pd.isna(pre_mean) or pd.isna(post_mean) or pre_mean == 0:
                return 0.0
            return ((post_mean - pre_mean) / pre_mean) * 100
        rows.append({
            "Event": ev["label"],
            "Date": ed.date().isoformat(),
            "Oil Δ (%)": round(pct("Oil_Price"), 2),
            "Stock Δ (%)": round(pct("Stock_Index"), 2),
            "Gold Δ (%)": round(pct("Gold"), 2),
            "Inflation Δ (%)": round(pct("Inflation_Pressure_Idx"), 2),
            "CO2 Δ (%)": round(pct("Estimated_CO2_Tonnes"), 2),
        })
    return pd.DataFrame(rows)


def add_events(fig, df):
    for ev in EVENTS:
        ed = pd.Timestamp(ev["date"])
        if df["Date"].min() <= ed <= df["Date"].max():
            fig.add_vline(x=ed, line_dash="dot", line_width=1.5, line_color=ev["color"])
            fig.add_annotation(
                x=ed, y=1.04, yref="paper",
                text=f"◆ {ev['label']}", showarrow=False,
                font=dict(family="'Share Tech Mono', monospace", size=8, color=ev["color"]),
                bgcolor=THEME["surface"], bordercolor=ev["color"], borderwidth=1,
            )
    return fig


def lag_scatter_with_trend(data: pd.DataFrame, x_col: str, y_col: str, marker_color: str, trend_color: str, series_name: str):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=data[x_col],
        y=data[y_col],
        mode="markers",
        name=series_name,
        marker=dict(color=marker_color, size=6, opacity=0.7, line=dict(color=THEME["surface"], width=0.5)),
    ))

    valid = data[[x_col, y_col]].dropna()
    if len(valid) >= 2 and valid[x_col].nunique() > 1:
        slope, intercept = np.polyfit(valid[x_col], valid[y_col], 1)
        x_line = np.linspace(valid[x_col].min(), valid[x_col].max(), 100)
        y_line = (slope * x_line) + intercept
        fig.add_trace(go.Scatter(
            x=x_line,
            y=y_line,
            mode="lines",
            name="TREND",
            line=dict(color=trend_color, width=2),
        ))
    return fig


# ─── LOAD DATA ──────────────────────────────────────────────────────────────────
try:
    df = load_data()
except FileNotFoundError:
    st.error("⚠  `final_master_dataset.csv` not found. Place it in the same directory as `app.py`.")
    st.stop()

missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
if missing:
    st.error(f"Missing columns: {', '.join(missing)}")
    st.stop()

# ─── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace;font-size:0.65rem;
                letter-spacing:0.2em;color:#e85d26;text-transform:uppercase;
                border-bottom:1px solid #1e2530;padding-bottom:12px;margin-bottom:16px;">
        ⬡ CONTROL PANEL
    </div>
    """, unsafe_allow_html=True)

    raw_range = st.date_input(
        "TIMELINE WINDOW",
        value=(df["Date"].min().date(), df["Date"].max().date()),
        min_value=df["Date"].min().date(),
        max_value=df["Date"].max().date(),
    )
    if isinstance(raw_range, (tuple, list)) and len(raw_range) == 2:
        start_date, end_date = raw_range
    else:
        start_date = end_date = raw_range

    rolling_window = st.slider("SMOOTHING WINDOW (DAYS)", 1, 14, 1)
    normalize_series = st.checkbox("NORMALIZE SERIES (Z-SCORE)", value=False)
    event_window = st.slider("EVENT IMPACT WINDOW (±DAYS)", 2, 14, 5)

    st.markdown("---")
    snapshot_options = df["Date"].dt.strftime("%Y-%m-%d").tolist()
    snapshot_label = st.selectbox("GEO SNAPSHOT DATE", options=snapshot_options, index=len(snapshot_options) - 1)

    st.markdown("---")
    show_events = st.checkbox("SHOW EVENT MARKERS", value=True)

mask = (df["Date"] >= pd.Timestamp(start_date)) & (df["Date"] <= pd.Timestamp(end_date))
fdf = df.loc[mask].copy()

if fdf.empty:
    st.warning("No records in selected range.")
    st.stop()

snapshot_row = fdf.loc[fdf["Date"] == pd.Timestamp(snapshot_label)].iloc[0] if snapshot_label in fdf["Date"].dt.strftime("%Y-%m-%d").values else fdf.iloc[-1]

# ─── PRE-COMPUTE ────────────────────────────────────────────────────────────────
oil_stock_corr   = safe_corr(fdf["Oil_Price"], fdf["Stock_Index"])
conf_oil_corr    = safe_corr(fdf["Conflict_Intensity_Index"], fdf["Oil_Price"])
atk_co2_corr     = safe_corr(fdf["Daily_Attacks"], fdf["Estimated_CO2_Tonnes"])
conf_infl_corr   = safe_corr(fdf["Conflict_Intensity_Index"], fdf["Inflation_Pressure_Idx"])
oil_infl_corr    = safe_corr(fdf["Oil_Price"], fdf["Inflation_Pressure_Idx"])
gold_oil_corr    = safe_corr(fdf["Gold"], fdf["Oil_Price"])

first, last = fdf.iloc[0], fdf.iloc[-1]
oil_chg   = pct_chg(first["Oil_Price"], last["Oil_Price"])
stk_chg   = pct_chg(first["Stock_Index"], last["Stock_Index"])
infl_chg  = pct_chg(first["Inflation_Pressure_Idx"], last["Inflation_Pressure_Idx"])
co2_chg   = pct_chg(first["Estimated_CO2_Tonnes"], last["Estimated_CO2_Tonnes"])
gold_chg  = pct_chg(first["Gold"], last["Gold"])

impact_df = event_impact_table(fdf, EVENTS, event_window)
total_co2 = int(fdf["Estimated_CO2_Tonnes"].sum())
peak_co2_idx   = fdf["Estimated_CO2_Tonnes"].idxmax()
peak_co2_date  = fdf.loc[peak_co2_idx, "Date"].date().isoformat()
peak_co2_val   = int(fdf.loc[peak_co2_idx, "Estimated_CO2_Tonnes"])

# ─── HEADER ─────────────────────────────────────────────────────────────────────
n_days = (pd.Timestamp(end_date) - pd.Timestamp(start_date)).days
st.markdown(f"""
<div class="dashboard-header">
  <p class="dashboard-title">⬡ IRAN CONFLICT INTELLIGENCE TERMINAL</p>
  <p class="dashboard-sub">Geopolitical Analytics · Financial Markets · Environmental Impact · Causal Inference</p>
  <div class="status-bar">
    <span><span class="status-dot"></span>LIVE DATA FEED</span>
    <span>WINDOW: {start_date} → {end_date} ({n_days}D)</span>
    <span>RECORDS: {len(fdf):,}</span>
    <span>SMOOTHING: {rolling_window}D</span>
    <span>{'NORMALIZED' if normalize_series else 'RAW UNITS'}</span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── KPI ROW ────────────────────────────────────────────────────────────────────
def kpi_html(label, value, delta=None, cls=""):
    safe_label = escape(str(label))
    safe_value = escape(str(value))
    delta_html = ""
    if delta is not None:
        arrow = "▲" if delta >= 0 else "▼"
        col = THEME["danger"] if delta >= 0 else THEME["accent4"]
        delta_html = f'<div class="kpi-delta" style="color:{col}">{arrow} {abs(delta):.2f}%</div>'
    return (
        '<div class="kpi-card">'
        f'<div class="kpi-label">{safe_label}</div>'
        f'<div class="kpi-value {cls}">{safe_value}</div>'
        f'{delta_html}'
        '</div>'
    )

kpi_block = '<div class="kpi-grid">'
kpi_block += kpi_html("PEAK OIL PRICE", f"${fdf['Oil_Price'].max():.2f}", oil_chg, "danger")
kpi_block += kpi_html("STOCK DRAWDOWN", f"{fdf['Stock_Index'].min() - fdf['Stock_Index'].max():.0f}pt", stk_chg, "warning")
kpi_block += kpi_html("PEAK CONFLICT IDX", f"{fdf['Conflict_Intensity_Index'].max():.1f}", None, "danger")
kpi_block += kpi_html("TOTAL CO₂", f"{total_co2/1000:.1f}Kt", co2_chg, "success")
kpi_block += kpi_html("GOLD PRICE", f"${fdf['Gold'].max():.0f}", gold_chg, "gold")
kpi_block += '</div>'
st.markdown(kpi_block, unsafe_allow_html=True)

# ─── MAIN TABS ──────────────────────────────────────────────────────────────────
tab_ts, tab_multi, tab_geo, tab_heat, tab_events, tab_lag, tab_report = st.tabs([
    "A · TIME-SERIES",
    "B · MULTI-AXIS",
    "C · GEOSPATIAL",
    "D · CORRELATION",
    "E · EVENT IMPACT",
    "F · CAUSAL LAG",
    "G · INTEL REPORT",
])

# ── A: TIME-SERIES ──────────────────────────────────────────────────────────────
with tab_ts:
    st.markdown('<div class="section-header">TIME-SERIES CORRELATION ANALYSIS</div>', unsafe_allow_html=True)
    sub1, sub2, sub3 = st.tabs(["OIL vs STOCK", "CONFLICT vs OIL", "CO₂ vs WAR TIMELINE"])

    with sub1:
        oil_s = prep_series(fdf["Oil_Price"], rolling_window, normalize_series)
        stk_s = prep_series(fdf["Stock_Index"], rolling_window, normalize_series)
        r_os = oil_s.corr(stk_s)
        st.markdown(f'<div class="chart-label">OIL PRICES vs STOCK MARKET INDEX &nbsp;&nbsp; {corr_badge(r_os)}</div>', unsafe_allow_html=True)

        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Scatter(
            x=fdf["Date"], y=oil_s, name="OIL PRICE",
            line=dict(color=THEME["accent"], width=2), fill="tozeroy",
            fillcolor="rgba(232,93,38,0.06)"), secondary_y=False)
        fig.add_trace(go.Scatter(
            x=fdf["Date"], y=stk_s, name="STOCK INDEX",
            line=dict(color=THEME["accent3"], width=2)), secondary_y=True)
        if show_events:
            fig = add_events(fig, fdf)
        apply_plotly_theme(fig, "OIL PRICE vs STOCK INDEX")
        fig.update_yaxes(title_text="OIL" + (" (z)" if normalize_series else " ($)"), secondary_y=False,
                         gridcolor=THEME["grid"], color=THEME["accent"])
        fig.update_yaxes(title_text="STOCK" + (" (z)" if normalize_series else ""), secondary_y=True,
                         gridcolor=THEME["grid"], color=THEME["accent3"])
        st.plotly_chart(fig, width="stretch")

    with sub2:
        conf_s = prep_series(fdf["Conflict_Intensity_Index"], rolling_window, normalize_series)
        oil_s2 = prep_series(fdf["Oil_Price"], rolling_window, normalize_series)
        r_co = conf_s.corr(oil_s2)
        st.markdown(f'<div class="chart-label">CONFLICT INTENSITY vs OIL PRICE &nbsp;&nbsp; {corr_badge(r_co)}</div>', unsafe_allow_html=True)

        fig2 = make_subplots(specs=[[{"secondary_y": True}]])
        fig2.add_trace(go.Scatter(
            x=fdf["Date"], y=conf_s, name="CONFLICT INTENSITY",
            line=dict(color=THEME["danger"], width=2), fill="tozeroy",
            fillcolor="rgba(239,68,68,0.07)"), secondary_y=False)
        fig2.add_trace(go.Scatter(
            x=fdf["Date"], y=oil_s2, name="OIL PRICE",
            line=dict(color=THEME["accent2"], width=2)), secondary_y=True)
        if show_events:
            fig2 = add_events(fig2, fdf)
        apply_plotly_theme(fig2, "CONFLICT INTENSITY vs OIL PRICE")
        fig2.update_yaxes(title_text="CONFLICT IDX", secondary_y=False, gridcolor=THEME["grid"], color=THEME["danger"])
        fig2.update_yaxes(title_text="OIL" + (" (z)" if normalize_series else " ($)"), secondary_y=True,
                          gridcolor=THEME["grid"], color=THEME["accent2"])
        st.plotly_chart(fig2, width="stretch")

    with sub3:
        atk_s = prep_series(fdf["Daily_Attacks"], rolling_window, normalize_series)
        co2_s = prep_series(fdf["Estimated_CO2_Tonnes"], rolling_window, normalize_series)
        r_ac = atk_s.corr(co2_s)
        st.markdown(f'<div class="chart-label">CO₂ EMISSIONS vs WAR TIMELINE &nbsp;&nbsp; {corr_badge(r_ac)}</div>', unsafe_allow_html=True)

        fig3 = make_subplots(specs=[[{"secondary_y": True}]])
        fig3.add_trace(go.Bar(
            x=fdf["Date"], y=atk_s, name="DAILY ATTACKS",
            marker_color=THEME["danger"], opacity=0.55), secondary_y=False)
        fig3.add_trace(go.Scatter(
            x=fdf["Date"], y=co2_s, name="CO₂ EMISSIONS",
            line=dict(color=THEME["accent4"], width=2.5)), secondary_y=True)
        if show_events:
            fig3 = add_events(fig3, fdf)
        apply_plotly_theme(fig3, "CO₂ EMISSIONS vs WAR TIMELINE")
        fig3.update_yaxes(title_text="DAILY ATTACKS", secondary_y=False, gridcolor=THEME["grid"], color=THEME["danger"])
        fig3.update_yaxes(title_text="CO₂ (TONNES)", secondary_y=True, gridcolor=THEME["grid"], color=THEME["accent4"])
        st.plotly_chart(fig3, width="stretch")


# ── B: MULTI-AXIS ───────────────────────────────────────────────────────────────
with tab_multi:
    st.markdown('<div class="section-header">MULTI-AXIS COMPOSITE VIEW · OIL / STOCK / CO₂ / GOLD / INFLATION</div>', unsafe_allow_html=True)

    oil_m   = prep_series(fdf["Oil_Price"], rolling_window, normalize_series)
    stk_m   = prep_series(fdf["Stock_Index"], rolling_window, normalize_series)
    co2_m   = prep_series(fdf["Estimated_CO2_Tonnes"], rolling_window, normalize_series)
    gold_m  = prep_series(fdf["Gold"], rolling_window, normalize_series)
    infl_m  = prep_series(fdf["Inflation_Pressure_Idx"], rolling_window, normalize_series)

    fig_b = go.Figure()
    fig_b.add_trace(go.Scatter(x=fdf["Date"], y=oil_m,  name="OIL PRICE",  line=dict(color=THEME["accent"],  width=2.5), yaxis="y"))
    fig_b.add_trace(go.Scatter(x=fdf["Date"], y=stk_m,  name="STOCK IDX",  line=dict(color=THEME["accent3"], width=2.5), yaxis="y2"))
    fig_b.add_trace(go.Scatter(x=fdf["Date"], y=co2_m,  name="CO₂ (T)",    line=dict(color=THEME["accent4"], width=2, dash="dot"), yaxis="y3"))
    fig_b.add_trace(go.Scatter(x=fdf["Date"], y=gold_m, name="GOLD",        line=dict(color=THEME["gold"],   width=2), yaxis="y4"))
    fig_b.add_trace(go.Scatter(x=fdf["Date"], y=infl_m, name="INFLATION IDX", line=dict(color=THEME["accent2"], width=2, dash="dash"), yaxis="y5"))

    if show_events:
        for ev in EVENTS:
            ed = pd.Timestamp(ev["date"])
            if fdf["Date"].min() <= ed <= fdf["Date"].max():
                fig_b.add_vline(x=ed, line_dash="dot", line_width=1.2, line_color=ev["color"])

    fig_b.update_layout(
        **{k: v for k, v in PLOTLY_LAYOUT.items() if k not in ("xaxis", "yaxis")},
        title=dict(text="COMPOSITE MACRO DASHBOARD", font=dict(family="'Share Tech Mono', monospace", size=12, color=THEME["muted"]), x=0.01),
        xaxis=dict(gridcolor=THEME["grid"], zeroline=False),
        yaxis=dict(title=dict(text="OIL ($)", font=dict(color=THEME["accent"])), tickfont=dict(color=THEME["accent"]), gridcolor=THEME["grid"], zeroline=False),
        yaxis2=dict(title=dict(text="STOCK", font=dict(color=THEME["accent3"])), tickfont=dict(color=THEME["accent3"]), overlaying="y", side="right", gridcolor="rgba(0,0,0,0)", zeroline=False),
        yaxis3=dict(title=dict(text="CO₂ (T)", font=dict(color=THEME["accent4"])), tickfont=dict(color=THEME["accent4"]), overlaying="y", side="left", anchor="free", position=0.06, gridcolor="rgba(0,0,0,0)", zeroline=False),
        yaxis4=dict(title=dict(text="GOLD ($)", font=dict(color=THEME["gold"])), tickfont=dict(color=THEME["gold"]), overlaying="y", side="right", anchor="free", position=0.93, gridcolor="rgba(0,0,0,0)", zeroline=False),
        yaxis5=dict(title=dict(text="INFLATION", font=dict(color=THEME["accent2"])), tickfont=dict(color=THEME["accent2"]), overlaying="y", side="right", anchor="free", position=0.85, gridcolor="rgba(0,0,0,0)", zeroline=False),
        height=520,
    )
    st.plotly_chart(fig_b, width="stretch")

    # Sparkline summary row
    c1, c2, c3, c4, c5 = st.columns(5)
    for col, series, label, color in [
        (c1, fdf["Oil_Price"],             "OIL PRICE",     THEME["accent"]),
        (c2, fdf["Stock_Index"],           "STOCK INDEX",   THEME["accent3"]),
        (c3, fdf["Estimated_CO2_Tonnes"],  "CO₂ TONNES",    THEME["accent4"]),
        (c4, fdf["Gold"],                  "GOLD",          THEME["gold"]),
        (c5, fdf["Inflation_Pressure_Idx"],"INFLATION IDX", THEME["accent2"]),
    ]:
        fig_spark = go.Figure(go.Scatter(
            x=fdf["Date"], y=series,
            line=dict(color=color, width=1.5), fill="tozeroy",
            fillcolor=f"rgba({int(color[1:3],16)},{int(color[3:5],16)},{int(color[5:7],16)},0.08)",
        ))
        fig_spark.update_layout(
            paper_bgcolor=THEME["surface"], plot_bgcolor=THEME["surface"],
            margin=dict(l=4, r=4, t=4, b=4), height=80,
            xaxis=dict(visible=False), yaxis=dict(visible=False),
            showlegend=False,
        )
        col.markdown(f'<div style="font-family:\'Share Tech Mono\',monospace;font-size:0.6rem;color:{THEME["muted"]};letter-spacing:0.12em;text-align:center;margin-bottom:2px">{label}</div>', unsafe_allow_html=True)
        col.plotly_chart(fig_spark, width="stretch")


# ── C: GEOSPATIAL ───────────────────────────────────────────────────────────────
with tab_geo:
    st.markdown('<div class="section-header">GEOSPATIAL RISK MAP · IRAN REGION</div>', unsafe_allow_html=True)

    conflict_pts = pd.DataFrame({
        "Location": ["Tehran", "Isfahan", "Khuzestan", "Bushehr", "Bandar Abbas", "Tabriz", "Ahvaz"],
        "Lat": [35.6892, 32.6546, 31.3183, 28.9234, 27.1832, 38.0800, 31.3203],
        "Lon": [51.3890, 51.6680, 48.6706, 50.8203, 56.2666, 46.2919, 48.6692],
        "Weight": [1.0, 0.75, 1.1, 0.85, 1.2, 0.65, 1.05],
    })
    conflict_pts["Intensity"] = snapshot_row["Conflict_Intensity_Index"] * conflict_pts["Weight"]

    pollution_pts = pd.DataFrame({
        "Location": ["Asaluyeh", "Abadan", "Bandar Abbas", "Kharg Island", "Mahshahr"],
        "Lat": [27.4762, 30.3473, 27.1832, 29.2614, 30.5593],
        "Lon": [52.6096, 48.2934, 56.2666, 50.3300, 49.1980],
        "Weight": [1.2, 1.0, 1.1, 1.25, 0.95],
    })
    pollution_pts["CO2_Proxy"] = snapshot_row["Estimated_CO2_Tonnes"] * pollution_pts["Weight"]

    route_lons = [50.33, 52.61, 56.27, 56.45, 58.30, 60.10]
    route_lats = [29.26, 27.48, 27.18, 26.40, 25.60, 24.80]

    fig_c = go.Figure()
    # Oil route
    fig_c.add_trace(go.Scattergeo(
        lon=route_lons, lat=route_lats,
        mode="lines+markers",
        line=dict(width=3, color=THEME["accent2"]),
        marker=dict(size=6, color=THEME["accent2"], symbol="diamond"),
        name="HORMUZ OIL ROUTE",
        hovertemplate="<b>OIL ROUTE NODE</b><extra></extra>",
    ))
    # Pollution heatmap proxy
    fig_c.add_trace(go.Scattergeo(
        lon=pollution_pts["Lon"], lat=pollution_pts["Lat"],
        text=pollution_pts["Location"],
        mode="markers",
        marker=dict(
            size=12 + (pollution_pts["CO2_Proxy"] / max(pollution_pts["CO2_Proxy"].max(), 1)) * 22,
            color=THEME["accent4"], opacity=0.35,
            line=dict(color=THEME["accent4"], width=0),
        ),
        name="CO₂ HOTSPOT RADIUS",
        hovertemplate="<b>%{text}</b><extra>POLLUTION ZONE</extra>",
    ))
    # Pollution centers
    fig_c.add_trace(go.Scattergeo(
        lon=pollution_pts["Lon"], lat=pollution_pts["Lat"],
        text=pollution_pts["Location"],
        mode="markers+text",
        textfont=dict(family="'Share Tech Mono', monospace", size=8, color=THEME["accent4"]),
        textposition="top center",
        marker=dict(size=7, color=THEME["accent4"], symbol="cross",
                    line=dict(color=THEME["accent4"], width=1.5)),
        name="POLLUTION EPICENTER",
        hovertemplate="<b>%{text}</b><br>CO₂ PROXY: %{marker.size:.0f}t<extra></extra>",
    ))
    # Conflict zones
    fig_c.add_trace(go.Scattergeo(
        lon=conflict_pts["Lon"], lat=conflict_pts["Lat"],
        text=conflict_pts["Location"],
        mode="markers+text",
        textfont=dict(family="'Share Tech Mono', monospace", size=8, color=THEME["danger"]),
        textposition="bottom center",
        marker=dict(
            size=10 + (conflict_pts["Intensity"] / max(conflict_pts["Intensity"].max(), 1)) * 20,
            color=THEME["danger"], opacity=0.82,
            line=dict(color="#7f1d1d", width=1.5),
            symbol="circle",
        ),
        name="CONFLICT ZONE",
        hovertemplate="<b>%{text}</b><br>INTENSITY: %{marker.size:.1f}<extra></extra>",
    ))

    fig_c.update_layout(
        paper_bgcolor=THEME["plot_bg"],
        plot_bgcolor=THEME["plot_bg"],
        font=dict(family="'Share Tech Mono', monospace", color=THEME["text"], size=10),
        title=dict(text=f"IRAN REGION THREAT MAP — SNAPSHOT: {snapshot_label}",
                   font=dict(family="'Share Tech Mono', monospace", size=12, color=THEME["muted"]), x=0.01),
        geo=dict(
            scope="asia",
            projection_type="natural earth",
            showland=True, landcolor="#141a24",
            showocean=True, oceancolor="#0a0f1a",
            showcountries=True, countrycolor="#2a3545",
            showrivers=True, rivercolor="#0a1520",
            lataxis=dict(range=[22, 40]),
            lonaxis=dict(range=[43, 64]),
            bgcolor=THEME["plot_bg"],
        ),
        legend=dict(
            bgcolor=THEME["surface"], bordercolor=THEME["border"], borderwidth=1,
            font=dict(family="'Share Tech Mono', monospace", size=9, color="#ffffff"),
        ),
        margin=dict(l=10, r=10, t=50, b=10),
        height=540,
    )
    st.plotly_chart(fig_c, width="stretch")

    # Legend annotations
    lc1, lc2, lc3 = st.columns(3)
    lc1.markdown(f'<div class="insight-panel danger"><div class="insight-label">⬤ CONFLICT ZONES</div>Tehran, Isfahan, Khuzestan, Bushehr, Bandar Abbas, Tabriz, Ahvaz — sized by conflict intensity index on selected date.</div>', unsafe_allow_html=True)
    lc2.markdown(f'<div class="insight-panel warning"><div class="insight-label">◆ HORMUZ OIL ROUTE</div>Strategic chokepoint: ~20% of global oil transits the Strait of Hormuz. Route marked west→east.</div>', unsafe_allow_html=True)
    lc3.markdown(f'<div class="insight-panel success"><div class="insight-label">✛ CO₂ HOTSPOTS</div>Asaluyeh, Abadan, Bandar Abbas, Kharg Island, Mahshahr — sized by estimated CO₂ proxy on selected date.</div>', unsafe_allow_html=True)


# ── D: CORRELATION HEATMAP ──────────────────────────────────────────────────────
with tab_heat:
    st.markdown('<div class="section-header">CORRELATION MATRIX · MACRO-FINANCIAL & ENVIRONMENTAL VARIABLES</div>', unsafe_allow_html=True)

    hmap_vars = ["Oil_Price", "Stock_Index", "Gold", "Inflation_Pressure_Idx",
                 "Estimated_CO2_Tonnes", "Conflict_Intensity_Index", "Daily_Attacks", "Fatalities"]
    labels = ["OIL PRICE", "STOCK IDX", "GOLD", "INFLATION", "CO₂", "CONFLICT IDX", "DAILY ATTACKS", "FATALITIES"]
    corr_m = fdf[hmap_vars].corr().round(3)
    corr_m.index = labels
    corr_m.columns = labels

    fig_d = px.imshow(
        corr_m, text_auto=".2f",
        color_continuous_scale=[[0, "#1e3a5f"], [0.5, "#111418"], [1, "#7f1d1d"]],
        zmin=-1, zmax=1, aspect="auto",
    )
    fig_d.update_traces(textfont=dict(family="'Share Tech Mono', monospace", size=10))
    apply_plotly_theme(fig_d, "PEARSON CORRELATION MATRIX — ALL VARIABLES")
    fig_d.update_layout(height=500, coloraxis_colorbar=dict(
        title=dict(text="r", font=dict(family="'Share Tech Mono', monospace", size=10)),
        tickfont=dict(family="'Share Tech Mono', monospace", size=9),
    ))
    st.plotly_chart(fig_d, width="stretch")

    # Correlation summary
    st.markdown('<div class="section-header">PAIRWISE CORRELATION SUMMARY</div>', unsafe_allow_html=True)
    pairs = [
        ("OIL ↔ STOCK", oil_stock_corr, "danger"),
        ("CONFLICT ↔ OIL", conf_oil_corr, "warning"),
        ("ATTACKS ↔ CO₂", atk_co2_corr, "success"),
        ("CONFLICT ↔ INFLATION", conf_infl_corr, "warning"),
        ("OIL ↔ INFLATION", oil_infl_corr, "danger"),
        ("GOLD ↔ OIL", gold_oil_corr, "gold"),
    ]
    cols = st.columns(3)
    for i, (label, r, cls) in enumerate(pairs):
        direction = "POSITIVE" if r > 0 else "NEGATIVE"
        strength = "STRONG" if abs(r) > 0.6 else "MODERATE" if abs(r) > 0.3 else "WEAK"
        bar_w = int(abs(r) * 100)
        bar_col = THEME["accent4"] if r > 0 else THEME["danger"]
        cols[i % 3].markdown(f"""
        <div class="insight-panel {cls}">
          <div class="insight-label">{label}</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.1rem;color:{THEME['text']}">{r:+.3f}</div>
          <div style="font-size:0.72rem;color:{THEME['muted']};margin:4px 0">{strength} {direction}</div>
          <div style="background:{THEME['border']};height:3px;border-radius:1px;margin-top:6px">
            <div style="width:{bar_w}%;background:{bar_col};height:3px;border-radius:1px"></div>
          </div>
        </div>""", unsafe_allow_html=True)


# ── E: EVENT IMPACT ─────────────────────────────────────────────────────────────
with tab_events:
    st.markdown('<div class="section-header">EVENT IMPACT ANALYSIS · AIRSTRIKES · OIL FACILITY ATTACKS · STRAIT CLOSURE</div>', unsafe_allow_html=True)

    fig_e = make_subplots(specs=[[{"secondary_y": True}]])
    fig_e.add_trace(go.Scatter(
        x=fdf["Date"], y=fdf["Oil_Price"], name="OIL PRICE",
        line=dict(color=THEME["accent"], width=2.5), fill="tozeroy",
        fillcolor="rgba(232,93,38,0.07)"), secondary_y=False)
    fig_e.add_trace(go.Scatter(
        x=fdf["Date"], y=fdf["Stock_Index"], name="STOCK INDEX",
        line=dict(color=THEME["accent3"], width=2.5)), secondary_y=True)
    fig_e.add_trace(go.Scatter(
        x=fdf["Date"], y=fdf["Gold"], name="GOLD",
        line=dict(color=THEME["gold"], width=1.5, dash="dot")), secondary_y=True)

    for ev in EVENTS:
        ed = pd.Timestamp(ev["date"])
        if fdf["Date"].min() <= ed <= fdf["Date"].max():
            fig_e.add_vrect(
                x0=ed - pd.Timedelta(days=event_window),
                x1=ed + pd.Timedelta(days=event_window),
                fillcolor=ev["color"], opacity=0.05, layer="below", line_width=0,
            )
            fig_e.add_vline(x=ed, line_dash="dot", line_width=2, line_color=ev["color"])
            fig_e.add_annotation(
                x=ed, y=1.06, yref="paper",
                text=f"◆ {ev['label']}", showarrow=False,
                font=dict(family="'Share Tech Mono', monospace", size=8, color=ev["color"]),
                bgcolor=THEME["surface"], bordercolor=ev["color"], borderwidth=1, borderpad=4,
            )

    apply_plotly_theme(fig_e, "EVENT ANNOTATION — OIL / STOCK / GOLD WITH IMPACT WINDOWS")
    fig_e.update_yaxes(title_text="OIL ($)", secondary_y=False, gridcolor=THEME["grid"], color=THEME["accent"])
    fig_e.update_yaxes(title_text="STOCK / GOLD", secondary_y=True, gridcolor=THEME["grid"], color=THEME["accent3"])
    fig_e.update_layout(height=420)
    st.plotly_chart(fig_e, width="stretch")

    if not impact_df.empty:
        st.markdown('<div class="section-header">QUANTIFIED EVENT IMPACT TABLE</div>', unsafe_allow_html=True)

        def color_cell(val):
            if isinstance(val, float):
                if val > 0: return f"color: {THEME['danger']}; font-family: 'Share Tech Mono', monospace"
                elif val < 0: return f"color: {THEME['accent4']}; font-family: 'Share Tech Mono', monospace"
            return f"font-family: 'Share Tech Mono', monospace"

        style_cols = ["Oil Δ (%)", "Stock Δ (%)", "Gold Δ (%)", "Inflation Δ (%)", "CO2 Δ (%)"]
        styler = impact_df.style
        if hasattr(styler, "map"):
            styled = styler.map(color_cell, subset=style_cols)
        else:
            styled = styler.applymap(color_cell, subset=style_cols)
        st.dataframe(styled, width="stretch", hide_index=True)

        # Bar chart comparison
        if len(impact_df) > 0:
            fig_bar = go.Figure()
            metrics = ["Oil Δ (%)", "Stock Δ (%)", "Gold Δ (%)", "Inflation Δ (%)"]
            colors  = [THEME["accent"], THEME["accent3"], THEME["gold"], THEME["accent2"]]
            for metric, color in zip(metrics, colors):
                fig_bar.add_trace(go.Bar(
                    name=metric, x=impact_df["Event"], y=impact_df[metric],
                    marker_color=color, opacity=0.85,
                ))
            apply_plotly_theme(fig_bar, "PRE/POST EVENT MARKET IMPACT COMPARISON")
            fig_bar.update_layout(barmode="group", height=360,
                                  xaxis=dict(tickfont=dict(family="'Share Tech Mono', monospace", size=9)))
            st.plotly_chart(fig_bar, width="stretch")
    else:
        st.markdown('<div class="insight-panel warning"><div class="insight-label">INSUFFICIENT DATA</div>Extend date range or adjust event window to capture pre/post event data.</div>', unsafe_allow_html=True)


# ── F: CAUSAL LAG ───────────────────────────────────────────────────────────────
with tab_lag:
    st.markdown('<div class="section-header">CAUSAL / LAG ANALYSIS · TRANSMISSION MECHANISMS</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    oil_lag = c1.slider("OIL → STOCK LAG (DAYS)", 1, 10, 4)
    conf_lag = c2.slider("CONFLICT → INFLATION LAG (DAYS)", 3, 45, 14)

    # Lag correlation curves
    corr_os = lag_corr_frame(fdf, "Oil_Price", "Stock_Index", 14)
    corr_ci = lag_corr_frame(fdf, "Conflict_Intensity_Index", "Inflation_Pressure_Idx", 45)

    fig_lc = make_subplots(rows=1, cols=2,
                           subplot_titles=["OIL → STOCK  (lag correlation)", "CONFLICT → INFLATION  (lag correlation)"])

    fig_lc.add_trace(go.Scatter(
        x=corr_os["Lag_Days"], y=corr_os["Correlation"], mode="lines+markers",
        line=dict(color=THEME["accent"], width=2), marker=dict(size=5), name="OIL→STOCK"), row=1, col=1)
    fig_lc.add_trace(go.Bar(
        x=[oil_lag], y=[corr_os.loc[corr_os["Lag_Days"] == oil_lag, "Correlation"].values[0]
                         if oil_lag <= 14 else 0],
        marker_color=THEME["accent"], opacity=0.4, showlegend=False), row=1, col=1)
    fig_lc.add_vline(x=oil_lag, line_dash="dot", line_width=2, line_color=THEME["accent"], row=1, col=1)

    fig_lc.add_trace(go.Scatter(
        x=corr_ci["Lag_Days"], y=corr_ci["Correlation"], mode="lines+markers",
        line=dict(color=THEME["accent3"], width=2), marker=dict(size=5), name="CONFLICT→INFLATION"), row=1, col=2)
    fig_lc.add_vline(x=conf_lag, line_dash="dot", line_width=2, line_color=THEME["accent3"], row=1, col=2)

    fig_lc.update_layout(
        **{k: v for k, v in PLOTLY_LAYOUT.items() if k not in ("xaxis", "yaxis")},
        title=dict(text="LAG CORRELATION CURVES — SELECTED LAG MARKED", font=dict(family="'Share Tech Mono', monospace", size=11, color=THEME["muted"]), x=0.01),
        height=380, showlegend=False,
        xaxis=dict(gridcolor=THEME["grid"], zeroline=False, title="LAG (DAYS)"),
        xaxis2=dict(gridcolor=THEME["grid"], zeroline=False, title="LAG (DAYS)"),
        yaxis=dict(gridcolor=THEME["grid"], zeroline=False, title="PEARSON r"),
        yaxis2=dict(gridcolor=THEME["grid"], zeroline=False, title="PEARSON r"),
    )
    fig_lc.update_annotations(font=dict(family="'Share Tech Mono', monospace", size=9, color=THEME["muted"]))
    st.plotly_chart(fig_lc, width="stretch")

    # Scatter plots
    sc1, sc2 = st.columns(2)

    lag_os = fdf[["Date", "Oil_Price", "Stock_Index"]].copy()
    lag_os[f"Oil_Lag_{oil_lag}"] = lag_os["Oil_Price"].shift(oil_lag)
    lag_os_plot = lag_os.dropna()
    r_os_sel = safe_corr(lag_os_plot[f"Oil_Lag_{oil_lag}"], lag_os_plot["Stock_Index"])

    fig_s1 = lag_scatter_with_trend(
        data=lag_os_plot,
        x_col=f"Oil_Lag_{oil_lag}",
        y_col="Stock_Index",
        marker_color=THEME["accent"],
        trend_color=THEME["accent2"],
        series_name="OIL→STOCK",
    )
    apply_plotly_theme(fig_s1, f"OIL (t−{oil_lag}) → STOCK (t)  |  r = {r_os_sel:.3f}")
    fig_s1.update_layout(height=360)
    sc1.plotly_chart(fig_s1, width="stretch")

    lag_ci = fdf[["Date", "Conflict_Intensity_Index", "Inflation_Pressure_Idx"]].copy()
    lag_ci[f"Conf_Lag_{conf_lag}"] = lag_ci["Conflict_Intensity_Index"].shift(conf_lag)
    lag_ci_plot = lag_ci.dropna()
    r_ci_sel = safe_corr(lag_ci_plot[f"Conf_Lag_{conf_lag}"], lag_ci_plot["Inflation_Pressure_Idx"])

    fig_s2 = lag_scatter_with_trend(
        data=lag_ci_plot,
        x_col=f"Conf_Lag_{conf_lag}",
        y_col="Inflation_Pressure_Idx",
        marker_color=THEME["accent3"],
        trend_color=THEME["accent2"],
        series_name="CONFLICT→INFLATION",
    )
    apply_plotly_theme(fig_s2, f"CONFLICT (t−{conf_lag}) → INFLATION (t)  |  r = {r_ci_sel:.3f}")
    fig_s2.update_layout(height=360)
    sc2.plotly_chart(fig_s2, width="stretch")

    # Causal chain visual
    st.markdown('<div class="section-header">CAUSAL TRANSMISSION CHAIN</div>', unsafe_allow_html=True)
    chain_r = [conf_oil_corr, oil_stock_corr, oil_infl_corr, atk_co2_corr]
    chain_labels = ["CONFLICT→OIL", "OIL→STOCK", "OIL→INFLATION", "ATTACKS→CO₂"]
    chain_cols = [THEME["danger"], THEME["accent"], THEME["accent2"], THEME["accent4"]]

    fig_chain = go.Figure(go.Bar(
        x=chain_labels, y=[abs(r) for r in chain_r],
        marker_color=chain_cols, opacity=0.85,
        text=[f"r={r:+.3f}" for r in chain_r],
        textposition="outside",
        textfont=dict(family="'Share Tech Mono', monospace", size=10, color=THEME["text"]),
    ))
    apply_plotly_theme(fig_chain, "CAUSAL CHAIN — ABSOLUTE CORRELATION STRENGTH")
    fig_chain.update_layout(height=320, yaxis=dict(title="|r|", range=[0, 1.1], gridcolor=THEME["grid"], zeroline=False))
    fig_chain.update_xaxes(tickfont=dict(family="'Share Tech Mono', monospace", size=9))
    st.plotly_chart(fig_chain, width="stretch")


# ── G: REPORT ───────────────────────────────────────────────────────────────────
with tab_report:
    st.markdown('<div class="section-header">INTELLIGENCE REPORT · AUTO-GENERATED FROM SELECTED WINDOW</div>', unsafe_allow_html=True)

    rc1, rc2 = st.columns([3, 2])

    with rc1:
        st.markdown(f"""
        <div class="insight-panel danger">
          <div class="insight-label">■ CONFLICT-ENERGY NEXUS</div>
          Conflict intensity vs oil price correlation: <strong>{conf_oil_corr:+.3f}</strong>.
          Oil price {'surged' if oil_chg > 0 else 'fell'} <strong>{oil_chg:+.2f}%</strong> across the analysis window.
          {'Strong positive coupling confirms war → supply disruption → price shock transmission.' if conf_oil_corr > 0.4 else 'Moderate coupling — other supply factors may be absorbing shock.'}
        </div>

        <div class="insight-panel warning">
          <div class="insight-label">■ FINANCIAL MARKET RESPONSE</div>
          Oil–stock correlation: <strong>{oil_stock_corr:+.3f}</strong> ({'inverse' if oil_stock_corr < 0 else 'positive'} linkage).
          Stock index moved <strong>{stk_chg:+.2f}%</strong> while oil moved <strong>{oil_chg:+.2f}%</strong>.
          Gold–oil correlation: <strong>{gold_oil_corr:+.3f}</strong> — {'gold acting as war hedge' if gold_oil_corr > 0.3 else 'gold diverging from oil, possible flight-to-safety'}.
        </div>

        <div class="insight-panel warning">
          <div class="insight-label">■ INFLATIONARY PASS-THROUGH</div>
          Conflict–inflation correlation: <strong>{conf_infl_corr:+.3f}</strong>.
          Oil–inflation correlation: <strong>{oil_infl_corr:+.3f}</strong>.
          Inflation index shifted <strong>{infl_chg:+.2f}%</strong>. 
          {'Dual-channel inflationary pressure: direct conflict disruption + oil price pass-through.' if conf_infl_corr > 0.3 and oil_infl_corr > 0.3 else 'Single or weak channel — inflation response lagged or absorbed by monetary policy.'}
        </div>

        <div class="insight-panel success">
          <div class="insight-label">■ ENVIRONMENTAL DAMAGE</div>
          Total estimated CO₂ in window: <strong>{total_co2:,} tonnes</strong>.
          Attacks–CO₂ correlation: <strong>{atk_co2_corr:+.3f}</strong>.
          Peak emissions: <strong>{peak_co2_date}</strong> at <strong>{peak_co2_val:,}t</strong>.
          CO₂ changed <strong>{co2_chg:+.2f}%</strong> from period start to end.
          {'War operations directly driving emissions spike.' if atk_co2_corr > 0.4 else 'Emissions and attacks partially decoupled — infrastructure destruction may dominate.'}
        </div>
        """, unsafe_allow_html=True)

    with rc2:
        st.markdown(f"""
        <div style="background:{THEME['surface']};border:1px solid {THEME['border']};padding:20px;font-family:'Share Tech Mono',monospace;">
          <div style="font-size:0.62rem;color:{THEME['muted']};letter-spacing:0.2em;margin-bottom:16px">QUANTITATIVE SUMMARY</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">WINDOW</div>
          <div style="color:{THEME['accent']};margin-bottom:12px">{start_date} → {end_date} ({n_days}D)</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">OIL CHANGE</div>
          <div style="color:{'#ef4444' if oil_chg>0 else '#10b981'};margin-bottom:12px">{oil_chg:+.2f}%</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">STOCK CHANGE</div>
          <div style="color:{'#ef4444' if stk_chg<0 else '#10b981'};margin-bottom:12px">{stk_chg:+.2f}%</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">GOLD CHANGE</div>
          <div style="color:{THEME['gold']};margin-bottom:12px">{gold_chg:+.2f}%</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">INFLATION CHANGE</div>
          <div style="color:{THEME['accent2']};margin-bottom:12px">{infl_chg:+.2f}%</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">CO₂ CHANGE</div>
          <div style="color:{THEME['accent4']};margin-bottom:12px">{co2_chg:+.2f}%</div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">TOTAL CO₂</div>
          <div style="color:{THEME['accent4']};margin-bottom:12px">{total_co2:,}t</div>

          <div style="border-top:1px solid {THEME['border']};margin:12px 0"></div>

          <div style="font-size:0.7rem;color:{THEME['muted']};margin-bottom:2px">KEY CORRELATIONS</div>
          <div style="font-size:0.75rem;color:{THEME['text']};line-height:1.8">
            OIL↔STOCK: {oil_stock_corr:+.3f}<br>
            CONF↔OIL:  {conf_oil_corr:+.3f}<br>
            ATK↔CO₂:   {atk_co2_corr:+.3f}<br>
            CONF↔INFL: {conf_infl_corr:+.3f}<br>
            OIL↔INFL:  {oil_infl_corr:+.3f}<br>
            GOLD↔OIL:  {gold_oil_corr:+.3f}
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">POLICY IMPLICATIONS</div>', unsafe_allow_html=True)
    pi1, pi2, pi3 = st.columns(3)
    pi1.markdown(f"""
    <div class="insight-panel danger">
      <div class="insight-label">ENERGY SECURITY</div>
      Hormuz dependency remains critical. {'Significant oil price transmission detected.' if abs(conf_oil_corr) > 0.3 else 'Weak oil transmission — reserve buffers or demand suppression active.'}
      Strategic reserves and alternative routing (pipelines bypassing Hormuz) should be prioritized.
    </div>""", unsafe_allow_html=True)
    pi2.markdown(f"""
    <div class="insight-panel warning">
      <div class="insight-label">MONETARY POLICY</div>
      Oil-inflation linkage of {oil_infl_corr:+.3f} {'warrants preemptive rate adjustment.' if abs(oil_infl_corr) > 0.4 else 'is modest — monitor for delayed pass-through.'}
      Gold hedge behavior {'confirmed' if gold_oil_corr > 0.3 else 'not clearly confirmed'} (r={gold_oil_corr:.3f}).
    </div>""", unsafe_allow_html=True)
    pi3.markdown(f"""
    <div class="insight-panel success">
      <div class="insight-label">ENVIRONMENTAL ACCOUNTABILITY</div>
      {total_co2:,} tonnes CO₂ estimated. Attacks–emissions coupling of {atk_co2_corr:+.3f}.
      International environmental monitoring and post-conflict remediation planning required for Khuzestan, Abadan, Asaluyeh.
    </div>""", unsafe_allow_html=True)

    # Download
    st.markdown("---")
    report_text = "\n".join([
        "=" * 60,
        "IRAN CONFLICT INTELLIGENCE REPORT",
        f"GENERATED: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}",
        f"WINDOW: {start_date} → {end_date}  ({n_days} DAYS)",
        "=" * 60,
        "",
        "QUANTITATIVE METRICS",
        f"  Oil Δ:        {oil_chg:+.2f}%",
        f"  Stock Δ:      {stk_chg:+.2f}%",
        f"  Gold Δ:       {gold_chg:+.2f}%",
        f"  Inflation Δ:  {infl_chg:+.2f}%",
        f"  CO₂ Δ:        {co2_chg:+.2f}%",
        f"  Total CO₂:    {total_co2:,} tonnes",
        f"  Peak CO₂:     {peak_co2_date}  ({peak_co2_val:,}t)",
        "",
        "CORRELATIONS",
        f"  Oil  ↔ Stock:     {oil_stock_corr:+.3f}",
        f"  Conf ↔ Oil:       {conf_oil_corr:+.3f}",
        f"  Atk  ↔ CO₂:       {atk_co2_corr:+.3f}",
        f"  Conf ↔ Inflation:  {conf_infl_corr:+.3f}",
        f"  Oil  ↔ Inflation:  {oil_infl_corr:+.3f}",
        f"  Gold ↔ Oil:        {gold_oil_corr:+.3f}",
        "",
        "EVENT IMPACT",
    ] + (impact_df.to_string(index=False).split("\n") if not impact_df.empty else ["  Insufficient data"]) + [
        "",
        "=" * 60,
        "END OF REPORT",
    ])
    st.download_button(
        "⬇  EXPORT ANALYTICAL REPORT (.TXT)",
        data=report_text,
        file_name=f"iran_conflict_report_{start_date}_{end_date}.txt",
        mime="text/plain",
    )