import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIG & CUSTOM CSS
# ---------------------------------------------------------
st.set_page_config(
    page_title="Global Green Bond & Carbon Tracker",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #0F766E;
        padding: 14px 18px;
        border-radius: 8px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
    }
    div[data-testid="stMetricLabel"] { font-size: 0.85rem; color: #475569; font-weight: 600; }
    div[data-testid="stMetricValue"] { font-size: 1.65rem; color: #0F172A; font-weight: 700; }
    h1, h2, h3 { color: #0F172A; letter-spacing: -0.02em; }
</style>
""", unsafe_allow_html=True)

PROCESSED_DIR = "data/processed"

@st.cache_data
def load_data():
    map_df = pd.read_csv(os.path.join(PROCESSED_DIR, "map_data_combined.csv"))
    ts_df = pd.read_csv(os.path.join(PROCESSED_DIR, "imf_green_bonds_timeseries.csv"))
    sec_df = pd.read_csv(os.path.join(PROCESSED_DIR, "cbi_by_sector.csv"))
    ov_df = pd.read_csv(os.path.join(PROCESSED_DIR, "cfbl_green_bond_overlap.csv"))
    # Clean country display names
    for df in (map_df, ts_df, ov_df):
        if "Country" in df.columns:
            df["Country"] = (
                df["Country"]
                .str.replace(", P.R.: Mainland", "", regex=False)
                .str.replace(", Rep. of", "", regex=False)
            )
    return map_df, ts_df, sec_df, ov_df

df_map, df_ts, df_sector, df_overlap = load_data()

# ---------------------------------------------------------
# HEADER & TOP KPI RIBBON
# ---------------------------------------------------------
st.title("Global Green Bond Market & Carbon Footprint Tracker")
st.caption("Cross-country sustainable debt issuance (IMF, World Bank, CBI) vs. banking sector carbon intensity across 114 economies")

total_cumul = df_map["Green_Cumul_Best"].sum()
total_2024 = df_map["Green_2024_Best"].sum()
active_countries = int((df_map["Green_Cumul_Best"] > 0).sum())
cbi_certified = df_map["CBI_USD_B"].sum()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Cumulative Green Issuance", f"${total_cumul:,.1f}B")
k2.metric("2024 Annual Issuance", f"${total_2024:,.1f}B")
k3.metric("CBI-Certified Volume", f"${cbi_certified:,.1f}B")
k4.metric("Active Issuing Economies", f"{active_countries} / {len(df_map)}")

st.markdown("---")

# ---------------------------------------------------------
# NAVIGATION TABS
# ---------------------------------------------------------
tab_map, tab_trends, tab_carbon = st.tabs([
    "🌍 Global Issuance Map",
    "📈 Historical Growth & Sectors",
    "⚖️ Carbon Intensity vs. Green Bonds",
])

# =========================================================
# TAB 1: GLOBAL MAP + TOP ISSUERS RANKING
# =========================================================
with tab_map:
    METRIC_OPTIONS = {
        "Cumulative Green Bond Issuance ($B)": {
            "col": "Green_Cumul_Best",
            "unit": "$B",
            "scale": ["#E6F4F1", "#5EEAD4", "#0D9488", "#115E59", "#042F2E"],
            "desc": "Total cumulative green bond volume issued across all tracked years (best estimate across IMF & World Bank).",
        },
        "2024 Green Bond Issuance ($B)": {
            "col": "Green_2024_Best",
            "unit": "$B",
            "scale": ["#EFF6FF", "#93C5FD", "#2563EB", "#1E40AF", "#172554"],
            "desc": "Annual green bond issuance recorded in 2024.",
        },
        "Sovereign Share of Green Bonds (%)": {
            "col": "Sov_Share_Pct",
            "unit": "%",
            "scale": ["#F0FDF4", "#86EFAC", "#16A34A", "#166534", "#052E16"],
            "desc": "Percentage of a country's cumulative green bonds issued directly by the sovereign government.",
        },
        "Bank Loan Carbon Intensity (tCO2e / $M)": {
            "col": "CFBL_2018",
            "unit": "tCO2e/$M",
            "scale": ["#FEF2F2", "#FCA5A5", "#DC2626", "#991B1B", "#450A0A"],
            "desc": "IMF Carbon Footprint of Bank Loans (CFBL) — emissions intensity of domestic bank lending portfolios.",
        },
    }

    ctrl_col, info_col = st.columns([1.2, 2.8])
    with ctrl_col:
        selected_label = st.selectbox("Indicator", list(METRIC_OPTIONS.keys()))
    meta = METRIC_OPTIONS[selected_label]
    col_name = meta["col"]
    with info_col:
        st.info(meta["desc"])

    plot_df = df_map.dropna(subset=[col_name]).copy()
    plot_df = plot_df[plot_df[col_name] > 0]

    map_col, rank_col = st.columns([2.2, 1])

    with map_col:
        fig_map = px.choropleth(
            plot_df,
            locations="ISO3",
            color=col_name,
            hover_name="Country",
            custom_data=["Green_Cumul_Best", "Green_2024_Best", "Sov_Share_Pct", "Data_Sources"],
            color_continuous_scale=meta["scale"],
            projection="natural earth",
        )
        fig_map.update_traces(
            marker_line_color="#CBD5E1",
            marker_line_width=0.5,
            hovertemplate=(
                "<b>%{hovertext}</b><br>"
                f"{selected_label}: <b>%{{z:,.2f}}</b><br>"
                "Cumulative Issuance: $%{customdata[0]:,.1f}B<br>"
                "2024 Issuance: $%{customdata[1]:,.1f}B<br>"
                "Sovereign Share: %{customdata[2]:.1f}%<br>"
                "Sources: %{customdata[3]}<extra></extra>"
            ),
        )
        fig_map.update_geos(
            showframe=False,
            showcoastlines=True,
            coastlinecolor="#94A3B8",
            coastlinewidth=0.5,
            showocean=True,
            oceancolor="#F1F5F9",
            showland=True,
            landcolor="#E2E8F0",
            lataxis_range=[-55, 80],
        )
        fig_map.update_layout(
            margin=dict(l=0, r=0, t=10, b=0),
            height=480,
            paper_bgcolor="rgba(0,0,0,0)",
            coloraxis_colorbar=dict(
                title=meta["unit"],
                thickness=12,
                len=0.65,
                x=0.01,
                y=0.35,
                bgcolor="rgba(255,255,255,0.85)",
            ),
        )
        st.plotly_chart(fig_map, use_container_width=True)

    with rank_col:
        top12 = plot_df.nlargest(12, col_name).sort_values(col_name, ascending=True)
        fig_bar = px.bar(
            top12,
            x=col_name,
            y="Country",
            orientation="h",
            text=top12[col_name].map(lambda v: f"{v:,.1f}"),
            color=col_name,
            color_continuous_scale=meta["scale"],
            title=f"Top 12 Economies — {meta['unit']}",
        )
        fig_bar.update_traces(textposition="outside", cliponaxis=False)
        fig_bar.update_layout(
            height=480,
            margin=dict(l=10, r=45, t=40, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="#E2E8F0", title=""),
            yaxis=dict(title=""),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

# =========================================================
# TAB 2: HISTORICAL TRAJECTORY & USE OF PROCEEDS
# =========================================================
with tab_trends:
    c_left, c_right = st.columns([1.4, 1])

    with c_left:
        st.subheader("Global Annual Green Bond Issuance (2012–2024)")
        ts_recent = df_ts[df_ts["Year"] >= 2012].copy()
        top6_names = (
            ts_recent.groupby("Country")["Green_Issuance_USD_B"]
            .sum()
            .nlargest(6)
            .index.tolist()
        )
        ts_recent["Group"] = ts_recent["Country"].where(ts_recent["Country"].isin(top6_names), "Rest of World")
        ts_grouped = ts_recent.groupby(["Year", "Group"], as_index=False)["Green_Issuance_USD_B"].sum()

        fig_area = px.bar(
            ts_grouped,
            x="Year",
            y="Green_Issuance_USD_B",
            color="Group",
            color_discrete_sequence=["#0F766E", "#14B8A6", "#0284C7", "#3B82F6", "#6366F1", "#8B5CF6", "#CBD5E1"],
            labels={"Green_Issuance_USD_B": "Annual Issuance ($B)", "Group": "Issuer"},
        )
        fig_area.update_layout(
            height=430,
            margin=dict(l=10, r=10, t=15, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(dtick=1, showgrid=False),
            yaxis=dict(gridcolor="#E2E8F0"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        )
        st.plotly_chart(fig_area, use_container_width=True)

    with c_right:
        st.subheader("Use of Proceeds (CBI Certified)")
        top_sec = df_sector.nlargest(10, "Total_USD_B").sort_values("Total_USD_B", ascending=True)
        fig_sec = px.bar(
            top_sec,
            x="Total_USD_B",
            y="Primary_Sector",
            orientation="h",
            text=top_sec["Total_USD_B"].map(lambda v: f"${v:,.1f}B"),
            color_discrete_sequence=["#0F766E"],
            labels={"Total_USD_B": "Certified Volume ($B)", "Primary_Sector": ""},
        )
        fig_sec.update_traces(textposition="outside", cliponaxis=False)
        fig_sec.update_layout(
            height=430,
            margin=dict(l=10, r=55, t=15, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(gridcolor="#E2E8F0"),
        )
        st.plotly_chart(fig_sec, use_container_width=True)

# =========================================================
# TAB 3: CARBON FOOTPRINT VS. GREEN BOND OVERLAP
# =========================================================
with tab_carbon:
    st.subheader("Are High-Carbon Banking Systems Issuing Green Bonds?")
    st.caption("Comparing IMF Carbon Footprint of Bank Loans (CFBL) against cumulative green bond issuance across overlapping economies")

    ov_clean = df_overlap.dropna(subset=["CFBL_2018", "Green_Cumulative_USD_B"]).copy()
    fig_scat = px.scatter(
        ov_clean,
        x="CFBL_2018",
        y="Green_Cumulative_USD_B",
        size="Green_Cumulative_USD_B",
        color="CFBL_Trend",
        text="Country",
        color_continuous_scale="RdYlGn_r",
        labels={
            "CFBL_2018": "Bank Loan Carbon Intensity (tCO2e / $M)",
            "Green_Cumulative_USD_B": "Cumulative Green Bond Issuance ($B)",
            "CFBL_Trend": "Carbon Trend",
        },
        height=460,
    )
    fig_scat.update_traces(textposition="top center", marker=dict(line=dict(width=1, color="#0F172A")))
    fig_scat.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="#E2E8F0"),
        yaxis=dict(gridcolor="#E2E8F0"),
    )
    st.plotly_chart(fig_scat, use_container_width=True)

    with st.expander("View Full Country Table (114 Economies)"):
        display_cols = [
            "Country", "ISO3", "Green_Cumul_Best", "Green_2024_Best",
            "Sov_Share_Pct", "CBI_USD_B", "CFBL_2018", "Data_Sources"
        ]
        st.dataframe(
            df_map[display_cols].sort_values("Green_Cumul_Best", ascending=False),
            use_container_width=True,
            hide_index=True,
        )
