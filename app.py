import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Freelance Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========== CUSTOM CSS (Black + Red Theme) ==========
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #0d0d0d 100%);
    }

    .stApp {
        background: #0a0a0a;
    }

    /* KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, rgba(220, 38, 38, 0.15), rgba(220, 38, 38, 0.05));
        border: 1px solid rgba(220, 38, 38, 0.3);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    .kpi-card:hover {
        border-color: rgba(220, 38, 38, 0.6);
        transform: translateY(-4px);
        box-shadow: 0 8px 32px rgba(220, 38, 38, 0.2);
    }
    .kpi-value {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ef4444, #dc2626);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .kpi-label {
        color: #9ca3af;
        font-size: 0.875rem;
        margin-top: 8px;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }

    /* Charts */
    .stPlotlyChart {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 16px;
    }

    /* Sidebar */
    .css-1d391kg, .css-163ttbj {
        background: #111111;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #dc2626, #991b1b);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        box-shadow: 0 4px 20px rgba(220, 38, 38, 0.4);
        transform: translateY(-2px);
    }

    /* Dataframe */
    .stDataFrame {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* Headers */
    h1 {
        background: linear-gradient(135deg, #ffffff, #ef4444);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }

    h2, h3 {
        color: #e5e7eb;
        font-weight: 600;
    }

    /* Text */
    p, span {
        color: #9ca3af;
    }

    /* Divider */
    hr {
        border-color: rgba(220, 38, 38, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# ========== LOAD DATA ==========
@st.cache_data
def load_data():
    df = pd.read_csv("data/orders.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# ========== SIDEBAR FILTERS ==========
st.sidebar.markdown("""
<div style="text-align: center; padding: 20px 0;">
    <h2 style="color: #ef4444; font-weight: 800; margin: 0;">⚡ FILTERS</h2>
    <p style="color: #6b7280; font-size: 0.8rem;">Customize your view</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Platform filter
platforms = st.sidebar.multiselect(
    "🌐 Platforms",
    options=df["platform"].unique(),
    default=df["platform"].unique()
)

# Category filter
categories = st.sidebar.multiselect(
    "📂 Categories",
    options=df["category"].unique(),
    default=df["category"].unique()
)

# Budget range
min_budget, max_budget = st.sidebar.slider(
    "💰 Budget Range ($)",
    min_value=int(df["budget"].min()),
    max_value=int(df["budget"].max()),
    value=(int(df["budget"].min()), int(df["budget"].max()))
)

# Date range
date_range = st.sidebar.date_input(
    "📅 Date Range",
    value=(df["date"].min().date(), df["date"].max().date()),
    min_value=df["date"].min().date(),
    max_value=df["date"].max().date()
)

# Status filter
status_filter = st.sidebar.multiselect(
    "📊 Status",
    options=df["status"].unique(),
    default=df["status"].unique()
)

st.sidebar.markdown("---")

# Reset button
if st.sidebar.button("🔄 Reset All Filters"):
    st.rerun()

# Apply filters
filtered_df = df[
    (df["platform"].isin(platforms)) &
    (df["category"].isin(categories)) &
    (df["budget"] >= min_budget) &
    (df["budget"] <= max_budget) &
    (df["date"] >= pd.Timestamp(date_range[0])) &
    (df["date"] <= pd.Timestamp(date_range[1])) &
    (df["status"].isin(status_filter))
]

# ========== HEADER ==========
col_title, col_date = st.columns([3, 1])
with col_title:
    st.markdown("""
    <div style="padding: 20px 0;">
        <h1 style="font-size: 3rem; margin: 0;">📊 Freelance Analytics</h1>
        <p style="color: #6b7280; font-size: 1.1rem; margin-top: 8px;">
            Real-time market analysis & order monitoring
        </p>
    </div>
    """, unsafe_allow_html=True)

with col_date:
    st.markdown(f"""
    <div style="text-align: right; padding: 30px 0;">
        <p style="color: #6b7280; font-size: 0.8rem; margin: 0;">LAST UPDATED</p>
        <p style="color: #ef4444; font-weight: 700; font-size: 1.1rem; margin: 0;">
            {datetime.now().strftime("%d %b %Y, %H:%M")}
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ========== KPI CARDS ==========
st.markdown("<h2 style='margin-bottom: 24px;'>📈 Key Metrics</h2>", unsafe_allow_html=True)

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{len(filtered_df):,}</div>
        <div class="kpi-label">Total Orders</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col2:
    avg_budget = filtered_df["budget"].mean()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">${avg_budget:,.0f}</div>
        <div class="kpi-label">Avg Budget</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col3:
    total_budget = filtered_df["budget"].sum()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">${total_budget:,.0f}</div>
        <div class="kpi-label">Total Market</div>
    </div>
    """, unsafe_allow_html=True)

with kpi_col4:
    avg_responses = filtered_df["responses"].mean()
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-value">{avg_responses:.1f}</div>
        <div class="kpi-label">Avg Responses</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ========== CHARTS ROW 1 ==========
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("<h3>🥧 Orders by Platform</h3>", unsafe_allow_html=True)
    platform_counts = filtered_df["platform"].value_counts().reset_index()
    platform_counts.columns = ["Platform", "Count"]

    fig_pie = px.pie(
        platform_counts,
        values="Count",
        names="Platform",
        hole=0.6,
        color_discrete_sequence=["#dc2626", "#991b1b", "#7f1d1d", "#ef4444"]
    )
    fig_pie.update_traces(textposition="outside", textinfo="percent+label")
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e5e7eb",
        showlegend=False,
        margin=dict(t=20, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with chart_col2:
    st.markdown("<h3>📊 Budget by Category</h3>", unsafe_allow_html=True)
    category_budget = filtered_df.groupby("category")["budget"].sum().reset_index().sort_values("budget", ascending=True)

    fig_bar = px.bar(
        category_budget,
        x="budget",
        y="category",
        orientation="h",
        color="budget",
        color_continuous_scale=["#7f1d1d", "#991b1b", "#dc2626", "#ef4444"]
    )
    fig_bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e5e7eb",
        xaxis_title="Total Budget ($)",
        yaxis_title="",
        coloraxis_showscale=False,
        margin=dict(t=20, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ========== CHARTS ROW 2 ==========
chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    st.markdown("<h3>📈 Daily Order Dynamics</h3>", unsafe_allow_html=True)
    daily_orders = filtered_df.groupby("date").size().reset_index(name="orders")

    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(
        x=daily_orders["date"],
        y=daily_orders["orders"],
        mode="lines+markers",
        line=dict(color="#dc2626", width=3),
        marker=dict(size=8, color="#ef4444", line=dict(color="#991b1b", width=2)),
        fill="tozeroy",
        fillcolor="rgba(220, 38, 38, 0.15)"
    ))
    fig_line.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e5e7eb",
        xaxis_title="Date",
        yaxis_title="Orders",
        margin=dict(t=20, b=20, l=20, r=20),
        hovermode="x unified"
    )
    st.plotly_chart(fig_line, use_container_width=True)

with chart_col4:
    st.markdown("<h3>💰 Budget Distribution</h3>", unsafe_allow_html=True)

    fig_hist = px.histogram(
        filtered_df,
        x="budget",
        nbins=20,
        color_discrete_sequence=["#dc2626"]
    )
    fig_hist.update_traces(marker_line_color="#991b1b", marker_line_width=2)
    fig_hist.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e5e7eb",
        xaxis_title="Budget ($)",
        yaxis_title="Frequency",
        margin=dict(t=20, b=20, l=20, r=20),
        bargap=0.1
    )
    st.plotly_chart(fig_hist, use_container_width=True)

st.markdown("---")

# ========== DATA TABLE ==========
st.markdown("<h2>📋 Recent Orders</h2>", unsafe_allow_html=True)

# Format dataframe for display
display_df = filtered_df.copy()
display_df["date"] = display_df["date"].dt.strftime("%Y-%m-%d")
display_df = display_df.sort_values("date", ascending=False)

st.dataframe(
    display_df,
    use_container_width=True,
    height=400,
    column_config={
        "id": st.column_config.NumberColumn("ID", width="small"),
        "platform": st.column_config.TextColumn("Platform", width="medium"),
        "category": st.column_config.TextColumn("Category", width="medium"),
        "budget": st.column_config.NumberColumn("Budget ($)", format="$%d", width="medium"),
        "date": st.column_config.TextColumn("Date", width="medium"),
        "status": st.column_config.TextColumn("Status", width="medium"),
        "responses": st.column_config.NumberColumn("Responses", width="small")
    }
)

st.markdown("---")

# ========== DOWNLOAD & FOOTER ==========
download_col1, download_col2 = st.columns([1, 3])

with download_col1:
    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="freelance_orders.csv",
        mime="text/csv"
    )

with download_col2:
    st.markdown("""
    <div style="text-align: right; color: #6b7280; font-size: 0.8rem; padding-top: 10px;">
        Data refreshed automatically | Built with Streamlit + Plotly
    </div>
    """, unsafe_allow_html=True)
