import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================================
# NEXUS | DEEP WINE × OBSIDIAN BLACK
# =====================================================

st.set_page_config(
    page_title="NEXUS | Data Intelligence",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- COLOUR PALETTE ----------------

BLACK = "#090809"
SOFT_BLACK = "#151114"
BURGUNDY = "#5B1025"
DEEP_WINE = "#3A0A18"
ROSE = "#C58A9A"
CHAMPAGNE = "#C6A477"
IVORY = "#F4ECEC"
MUTED = "#A99BA0"

# ---------------- CUSTOM CSS ----------------

st.html(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
}}

.stApp {{
    background:
        radial-gradient(ellipse at 10% 0%, #3A0A1830, transparent 35%),
        radial-gradient(ellipse at 90% 100%, #5B102520, transparent 35%),
        {BLACK};
    color: {IVORY};
}}

header[data-testid="stHeader"] {{
    background: transparent;
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}}

section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #151114, #090809);
    border-right: 1px solid #5B102550;
}}

section[data-testid="stSidebar"] * {{
    color: {IVORY};
    font-family: 'DM Sans', sans-serif;
}}

h1, h2, h3 {{
    font-family: 'Playfair Display', serif !important;
    color: {IVORY} !important;
}}

.stApp p, .stApp label {{
    font-family: 'DM Sans', sans-serif;
}}

.hero {{
    background: linear-gradient(120deg, #5B1025, #3A0A18 55%, #151114);
    border: 1px solid #C6A47755;
    border-radius: 22px;
    padding: 38px 42px;
    margin-bottom: 28px;
    box-shadow: 0 18px 55px #00000070;
}}

.hero-label {{
    color: #E1BFC8;
    font-size: 11px;
    letter-spacing: 5px;
    font-weight: 700;
}}

.hero-title {{
    color: #FFFFFF;
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 12px;
}}

.hero-subtitle {{
    color: #E7D6DB;
    font-size: 14px;
    margin-top: 12px;
    letter-spacing: 1px;
}}

.kpi-card {{
    background: linear-gradient(145deg, #21171B, #100D0F);
    border: 1px solid #5B102580;
    border-radius: 17px;
    padding: 23px;
    min-height: 125px;
    box-shadow: 0 10px 30px #00000045;
    cursor: pointer;
    transform: translateY(0);
    transition: transform 280ms ease, box-shadow 280ms ease,
                border-color 280ms ease;
    animation: nexusRise 650ms ease both;
}}

.kpi-card:hover {{
    transform: translateY(-7px) scale(1.015);
    border-color: {CHAMPAGNE};
    box-shadow: 0 18px 38px #00000080, 0 0 18px #5B102530;
}}

.kpi-card:active {{
    transform: translateY(-2px) scale(0.985);
    box-shadow: 0 7px 18px #00000070;
}}

@keyframes nexusRise {{
    from {{ opacity: 0; transform: translateY(22px); }}
    to   {{ opacity: 1; transform: translateY(0); }}
}}

@keyframes nexusSlideLeft {{
    from {{ opacity: 0; transform: translateX(-24px); }}
    to   {{ opacity: 1; transform: translateX(0); }}
}}

@keyframes nexusSlideRight {{
    from {{ opacity: 0; transform: translateX(24px); }}
    to   {{ opacity: 1; transform: translateX(0); }}
}}

/* Gentle movement for chart columns and chart images */

div[data-testid="stColumn"] {{
    transition: transform 280ms ease, filter 280ms ease;
}}

div[data-testid="stColumn"]:hover {{
    transform: translateY(-4px);
    filter: drop-shadow(0 12px 18px #00000055);
}}

div[data-testid="stColumn"]:active {{
    transform: translateY(-1px) scale(0.995);
}}

div[data-testid="stImage"] {{
    border-radius: 14px;
    overflow: hidden;
    animation: nexusRise 700ms ease both;
    transition: transform 280ms ease, box-shadow 280ms ease;
}}

div[data-testid="stImage"]:hover {{
    transform: scale(1.012);
    box-shadow: 0 14px 30px #00000070;
}}

.chart-title {{
    animation: nexusRise 600ms ease both;
    transition: transform 250ms ease, color 250ms ease;
}}

.chart-title:hover {{
    transform: translateX(5px);
    color: {CHAMPAGNE};
}}

@media (prefers-reduced-motion: reduce) {{
    .kpi-card, div[data-testid="stColumn"], div[data-testid="stImage"],
    .chart-title {{
        animation: none !important;
        transition: none !important;
    }}
}}

.kpi-label {{
    color: {ROSE};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}}

.kpi-value {{
    color: {IVORY};
    font-family: 'Playfair Display', serif;
    font-size: 31px;
    font-weight: 700;
    margin-top: 12px;
}}

.kpi-line {{
    height: 3px;
    width: 42px;
    background: {CHAMPAGNE};
    border-radius: 10px;
    margin-top: 12px;
}}

.section-heading {{
    font-family: 'Playfair Display', serif !important;
    color: {IVORY};
    font-size: 32px;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-top: 38px;
    margin-bottom: 7px;
}}

.section-caption {{
    color: {MUTED};
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    letter-spacing: 3px;
    margin-bottom: 25px;
}}

.chart-title {{
    font-family: 'DM Sans', sans-serif;
    color: {IVORY};
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 0.3px;
    margin: 12px 0;
}}

div[data-testid="stButton"] button {{
    background: linear-gradient(110deg, {BURGUNDY}, {DEEP_WINE});
    color: white;
    border: 1px solid {CHAMPAGNE}70;
    border-radius: 10px;
    font-weight: 600;
}}

div[data-testid="stButton"] button:hover {{
    border: 1px solid {CHAMPAGNE};
    color: white;
}}

div[data-testid="stDownloadButton"] button {{
    background: {BURGUNDY};
    color: white;
    border: 1px solid {CHAMPAGNE}70;
    border-radius: 10px;
}}

div[data-testid="stDataFrame"] {{
    border: 1px solid #5B102555;
    border-radius: 12px;
}}

hr {{
    border-color: #5B102555;
}}

footer {{
    visibility: hidden;
}}
</style>
""")

# ---------------- DATA LOADING ----------------

BASE_DIR = Path(__file__).parent
CLEAN_FILE = BASE_DIR / "data" / "cleaned_data.csv"
RAW_FILE = BASE_DIR / "data" / "e-shop clothing 2008.csv"

@st.cache_data
def load_data():
    if CLEAN_FILE.exists():
        df = pd.read_csv(CLEAN_FILE)
    elif RAW_FILE.exists():
        df = pd.read_csv(RAW_FILE, sep=";")
    else:
        return pd.DataFrame()

    if "date" not in df.columns:
        if all(c in df.columns for c in ["year", "month", "day"]):
            df["date"] = pd.to_datetime(
                dict(
                    year=df["year"],
                    month=df["month"],
                    day=df["day"]
                ),
                errors="coerce"
            )

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    if "price" in df.columns:
        df["price"] = pd.to_numeric(df["price"], errors="coerce")

    return df

df = load_data()

if df.empty:
    st.error("Dataset not found. Please check your data folder.")
    st.stop()

CATEGORY = "page 1 (main category)"
MODEL = "page 2 (clothing model)"
COLOUR = "colour"
PRICE = "price"

# ---------------- SIDEBAR ----------------

st.sidebar.markdown(
    f"""
    <div style="padding:15px 0 22px 0;">
        <div style="color:{CHAMPAGNE};font-size:11px;
        letter-spacing:4px;font-weight:700;">NEXUS</div>
        <div style="font-family:'Playfair Display';
        font-size:27px;color:{IVORY};">Control Panel</div>
        <div style="color:{MUTED};font-size:11px;">
        DATA EXPLORATION SYSTEM
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if st.sidebar.button("↺ RESET ALL FILTERS", use_container_width=True):
    st.session_state.clear()
    st.rerun()

filtered = df.copy()

# Date filter

if "date" in filtered.columns:
    valid_dates = filtered["date"].dropna()

    if not valid_dates.empty:
        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        date_range = st.sidebar.date_input(
            "DATE RANGE",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            key="date_filter"
        )

        if isinstance(date_range, tuple) and len(date_range) == 2:
            filtered = filtered[
                filtered["date"].dt.date.between(
                    date_range[0], date_range[1]
                )
            ]

# Category filter

if CATEGORY in filtered.columns:
    categories = sorted(filtered[CATEGORY].dropna().unique().tolist())

    selected_category = st.sidebar.selectbox(
        "CATEGORY",
        ["All Categories"] + categories,
        key="category_filter"
    )

    if selected_category != "All Categories":
        filtered = filtered[filtered[CATEGORY] == selected_category]

# Price filter

if PRICE in filtered.columns:
    min_price = float(df[PRICE].min())
    max_price = float(df[PRICE].max())

    if min_price < max_price:
        price_range = st.sidebar.slider(
            "PRICE RANGE",
            min_value=min_price,
            max_value=max_price,
            value=(min_price, max_price),
            key="price_filter"
        )

        filtered = filtered[
            filtered[PRICE].between(price_range[0], price_range[1])
        ]

# Colour filter

if COLOUR in filtered.columns:
    colours = sorted(
        filtered[COLOUR].dropna().astype(str).unique().tolist()
    )

    selected_colours = st.sidebar.multiselect(
        "COLOUR SELECTION",
        colours,
        default=colours,
        key="colour_filter"
    )

    filtered = filtered[
        filtered[COLOUR].astype(str).isin(selected_colours)
    ]

# Search filter

if MODEL in filtered.columns:
    search_text = st.sidebar.text_input(
        "SEARCH CLOTHING MODEL",
        placeholder="Enter model name...",
        key="model_search"
    )

    if search_text:
        filtered = filtered[
            filtered[MODEL].astype(str).str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

st.sidebar.markdown("---")
st.sidebar.caption(f"Showing {len(filtered):,} filtered records")

# ---------------- HERO ----------------

st.html("""
<div class="hero">
    <div class="hero-label">DATA INTELLIGENCE • 2008 COLLECTION</div>
    <div class="hero-title">NEXUS</div>
    <div class="hero-subtitle">
        An elegant exploration of online clothing shopping data.
        Discover patterns, categories and pricing insights.
    </div>
</div>
""")

# ---------------- KPI CARDS ----------------

st.html('<div class="section-heading">Overview</div>')
st.html('<div class="section-caption">YOUR DATA AT A GLANCE</div>')

if not filtered.empty:
    total_records = len(filtered)
    avg_price = filtered[PRICE].mean() if PRICE in filtered.columns else 0
    max_price = filtered[PRICE].max() if PRICE in filtered.columns else 0
    min_price = filtered[PRICE].min() if PRICE in filtered.columns else 0
else:
    total_records = 0
    avg_price = max_price = min_price = 0

k1, k2, k3, k4 = st.columns(4)

kpis = [
    ("TOTAL RECORDS", f"{total_records:,}"),
    ("AVERAGE PRICE", f"{avg_price:.2f}"),
    ("HIGHEST PRICE", f"{max_price:.2f}"),
    ("LOWEST PRICE", f"{min_price:.2f}")
]

for col, (label, value) in zip([k1, k2, k3, k4], kpis):
    with col:
        st.html(f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-line"></div>
        </div>
        """)

if filtered.empty:
    st.warning("No records match your selected filters.")
    st.stop()
    # ---------------- CHART SETTINGS ----------------

sns.set_theme(style="darkgrid")

plt.rcParams.update({
    "figure.facecolor": SOFT_BLACK,
    "axes.facecolor": SOFT_BLACK,
    "axes.edgecolor": "#5B1025",
    "axes.labelcolor": IVORY,
    "axes.labelsize": 10,
    "axes.titlesize": 14,
    "axes.titleweight": "semibold",
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "text.color": IVORY,
    "grid.color": "#3A2B31",
    "grid.alpha": 0.4
})

PALETTE = [
    BURGUNDY,
    ROSE,
    CHAMPAGNE,
    "#7D344B",
    "#A65C70",
    "#D9B6BF",
    "#4B1C2B",
    "#8F7180"
]

sample = filtered.sample(
    n=min(5000, len(filtered)),
    random_state=42
)

def style_chart(fig, ax, title):
    ax.set_title(
        title,
        color=IVORY,
        fontsize=13,
        fontweight="semibold",
        fontfamily="DejaVu Sans",
        pad=16
    )

    ax.tick_params(colors=MUTED, labelsize=8)
    ax.xaxis.label.set_color(IVORY)
    ax.yaxis.label.set_color(IVORY)

    for spine in ax.spines.values():
        spine.set_color("#5B1025")

    fig.tight_layout()
    return fig

def display_chart(fig):
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

def chart_heading(number, title):
    st.markdown(
        f'<div class="chart-title">{number} — {title}</div>',
        unsafe_allow_html=True
    )

# ---------------- VISUAL ANALYTICS ----------------

st.html('<div class="section-heading">Visual Analytics</div>')
st.html('<div class="section-caption">TEN PERSPECTIVES • ONE DATASET</div>')

# ROW 1: PIE + HISTOGRAM

col1, col2 = st.columns(2)

with col1:
    chart_heading("01", "Category Distribution")

    if CATEGORY in filtered.columns:
        fig, ax = plt.subplots(figsize=(6, 4.5))

        counts = filtered[CATEGORY].value_counts()

        wedges, texts, autotexts = ax.pie(
            counts.values,
            labels=counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=PALETTE,
            pctdistance=0.70,
            labeldistance=1.12,
            textprops={
                "color": IVORY,
                "fontsize": 9,
                "fontfamily": "DejaVu Sans"
            },
            wedgeprops={
                "edgecolor": BLACK,
                "linewidth": 2
            }
        )

        for text in autotexts:
            text.set_color("white")
            text.set_fontsize(9)
            text.set_fontweight("bold")

        ax.set_title(
            "Clothing Category Distribution",
            color=IVORY,
            fontsize=13,
            fontweight="semibold",
            pad=18
        )

        fig.tight_layout()
        display_chart(fig)

with col2:
    chart_heading("02", "Price Distribution")

    if PRICE in filtered.columns:
        fig, ax = plt.subplots(figsize=(6, 4.5))

        sns.histplot(
            filtered[PRICE].dropna(),
            bins=30,
            kde=True,
            color=ROSE,
            ax=ax
        )

        ax.set_xlabel("Price")
        ax.set_ylabel("Frequency")

        style_chart(fig, ax, "Distribution of Clothing Prices")
        display_chart(fig)

# ROW 2: LINE + BAR

col1, col2 = st.columns(2)

with col1:
    chart_heading("03", "Daily Data Trend")

    if "date" in filtered.columns:
        daily = (
            filtered.dropna(subset=["date"])
            .groupby("date")
            .size()
            .reset_index(name="records")
            .sort_values("date")
        )

        fig, ax = plt.subplots(figsize=(6, 4.5))

        ax.plot(
            daily["date"],
            daily["records"],
            color=ROSE,
            linewidth=2.5
        )

        ax.fill_between(
            daily["date"],
            daily["records"],
            color=BURGUNDY,
            alpha=0.35
        )

        ax.set_xlabel("Date")
        ax.set_ylabel("Records")

        style_chart(fig, ax, "Daily Record Trend")
        fig.autofmt_xdate()
        display_chart(fig)

with col2:
    chart_heading("04", "Category Comparison")

    if CATEGORY in filtered.columns:
        category_counts = filtered[CATEGORY].value_counts()

        fig, ax = plt.subplots(figsize=(6, 4.5))

        ax.bar(
            category_counts.index.astype(str),
            category_counts.values,
            color=PALETTE[:len(category_counts)]
        )

        ax.set_xlabel("Category")
        ax.set_ylabel("Number of Records")
        ax.tick_params(axis="x", rotation=25)

        style_chart(fig, ax, "Records by Clothing Category")
        display_chart(fig)

# ROW 3: SCATTER + BOX

col1, col2 = st.columns(2)

with col1:
    chart_heading("05", "Price Relationship")

    if PRICE in sample.columns and "order" in sample.columns:
        fig, ax = plt.subplots(figsize=(6, 4.5))

        ax.scatter(
            sample["order"],
            sample[PRICE],
            color=ROSE,
            alpha=0.45,
            s=12
        )

        ax.set_xlabel("Order")
        ax.set_ylabel("Price")

        style_chart(fig, ax, "Order Number vs Price")
        display_chart(fig)

with col2:
    chart_heading("06", "Price by Category")

    if CATEGORY in sample.columns and PRICE in sample.columns:
        fig, ax = plt.subplots(figsize=(6, 4.5))

        sns.boxplot(
            data=sample,
            x=CATEGORY,
            y=PRICE,
            hue=CATEGORY,
            palette=PALETTE,
            legend=False,
            ax=ax
        )

        ax.tick_params(axis="x", rotation=25)

        style_chart(fig, ax, "Price Spread Across Categories")
        display_chart(fig)
        # ROW 4: HEATMAP + AREA

col1, col2 = st.columns(2)

with col1:
    chart_heading("07", "Correlation Heatmap")

    numeric_data = filtered.select_dtypes(include=np.number)

    if numeric_data.shape[1] >= 2:
        correlation = numeric_data.corr()

        fig, ax = plt.subplots(figsize=(6, 4.5))

        sns.heatmap(
            correlation,
            annot=True,
            cmap="rocket",
            fmt=".2f",
            linewidths=0.5,
            ax=ax,
            annot_kws={"size": 7}
        )

        style_chart(fig, ax, "Numerical Feature Correlation")
        display_chart(fig)

with col2:
    chart_heading("08", "Monthly Activity")

    if all(c in filtered.columns for c in ["year", "month"]):
        monthly = (
            filtered.groupby(["year", "month"])
            .size()
            .reset_index(name="records")
        )

        monthly["period"] = (
            monthly["year"].astype(str)
            + "-"
            + monthly["month"].astype(str).str.zfill(2)
        )

        fig, ax = plt.subplots(figsize=(6, 4.5))

        ax.fill_between(
            range(len(monthly)),
            monthly["records"],
            color=BURGUNDY,
            alpha=0.85
        )

        ax.plot(
            range(len(monthly)),
            monthly["records"],
            color=CHAMPAGNE,
            linewidth=2
        )

        ax.set_xticks(range(len(monthly)))
        ax.set_xticklabels(monthly["period"], rotation=45)
        ax.set_xlabel("Month")
        ax.set_ylabel("Records")

        style_chart(fig, ax, "Monthly Record Activity")
        display_chart(fig)

# ROW 5: COUNT + VIOLIN

col1, col2 = st.columns(2)

with col1:
    chart_heading("09", "Colour Frequency")

    if COLOUR in sample.columns:
        fig, ax = plt.subplots(figsize=(6, 4.5))

        colour_counts = sample[COLOUR].value_counts().head(12)

        sns.countplot(
            data=sample[sample[COLOUR].isin(colour_counts.index)],
            y=COLOUR,
            order=colour_counts.index,
            hue=COLOUR,
            palette=PALETTE,
            legend=False,
            ax=ax
        )

        style_chart(fig, ax, "Most Frequent Clothing Colours")
        display_chart(fig)

with col2:
    chart_heading("10", "Price Density")

    if CATEGORY in sample.columns and PRICE in sample.columns:
        top_categories = (
            sample[CATEGORY].value_counts().head(6).index
        )

        violin_data = sample[
            sample[CATEGORY].isin(top_categories)
        ]

        fig, ax = plt.subplots(figsize=(6, 4.5))

        sns.violinplot(
            data=violin_data,
            x=CATEGORY,
            y=PRICE,
            hue=CATEGORY,
            palette=PALETTE,
            legend=False,
            cut=0,
            ax=ax
        )

        ax.tick_params(axis="x", rotation=20)

        style_chart(fig, ax, "Price Density Across Categories")
        display_chart(fig)

# ---------------- DATASET EXPLORER ----------------

st.html('<div class="section-heading">Dataset Explorer</div>')
st.html('<div class="section-caption">EXPLORE THE FILTERED DATA</div>')

st.dataframe(
    filtered.head(100),
    use_container_width=True,
    height=350
)

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="↓ DOWNLOAD FILTERED DATASET",
    data=csv,
    file_name="nexus_filtered_dataset.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------

st.markdown("---")

st.html(f"""
<div style="text-align:center;padding:25px 0;">
    <div style="font-family:'Playfair Display';
    font-size:25px;color:{IVORY};letter-spacing:4px;">
        NEXUS
    </div>
    <div style="color:{ROSE};font-size:10px;
    letter-spacing:3px;margin-top:8px;">
        DEEP WINE × OBSIDIAN BLACK
    </div>
    <div style="color:{MUTED};font-size:11px;margin-top:12px;">
        DATA VISUALIZATION DASHBOARD • 2026
    </div>
</div>
""")