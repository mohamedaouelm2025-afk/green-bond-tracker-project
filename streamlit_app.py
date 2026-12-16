import os
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIG & LUSH GREENERY STYLING
# ---------------------------------------------------------
st.set_page_config(
    page_title="Green Bond & Carbon Tracker | Suivi des Obligations Vertes",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    .block-container { padding-top: 1.4rem; padding-bottom: 2.2rem; }
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #FFFFFF 0%, #EDF5EE 100%);
        border: 1px solid #C7DEC9;
        border-left: 5px solid #2D6A4F;
        padding: 15px 18px;
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(27, 67, 50, 0.06);
    }
    div[data-testid="stMetricLabel"] { font-size: 0.85rem; color: #3A5A40; font-weight: 600; }
    div[data-testid="stMetricValue"] { font-size: 1.65rem; color: #1B4332; font-weight: 700; }
    h1, h2, h3 { color: #1B4332; letter-spacing: -0.02em; }
    div[data-baseweb="tab-list"] { gap: 8px; }
    button[data-baseweb="tab"] {
        background-color: #E6EFE8;
        border-radius: 8px 8px 0 0;
        padding: 8px 18px;
        color: #1B4332;
        font-weight: 600;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #2D6A4F !important;
        color: #FFFFFF !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# BILINGUAL DICTIONARY (EN / FR)
# ---------------------------------------------------------
TEXT = {
    "EN": {
        "title": "Global Green Bond Market & Carbon Footprint Tracker",
        "subtitle": "Cross-country sustainable debt issuance (IMF, World Bank, CBI) vs. banking carbon intensity across 114 economies",
        "kpi_cumul": "Cumulative Green Issuance",
        "kpi_2024": "2024 Annual Issuance",
        "kpi_cbi": "CBI-Certified Volume",
        "kpi_countries": "Active Issuing Economies",
        "tabs": [
            "🌿 Global Issuance Map",
            "📈 Historical Growth & Sectors",
            "⚖️ Carbon Intensity vs. Green Bonds",
        ],
        "indicator_label": "Select Global Indicator",
        "metrics": {
            "cumul": {
                "label": "Cumulative Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Total cumulative green bond volume issued across all tracked years (best estimate across IMF & World Bank).",
                "scale": ["#E8F5E9", "#A5D6A7", "#52B788", "#2D6A4F", "#1B4332"],
            },
            "y2024": {
                "label": "2024 Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Annual green bond issuance recorded in 2024.",
                "scale": ["#ECFDF5", "#6EE7B7", "#10B981", "#047857", "#064E3B"],
            },
            "sov": {
                "label": "Sovereign Share of Green Bonds (%)",
                "unit": "%",
                "desc": "Percentage of a country's cumulative green bonds issued directly by the sovereign government.",
                "scale": ["#F1F8E9", "#AED581", "#7CB342", "#558B2F", "#33691E"],
            },
            "cfbl": {
                "label": "Bank Loan Carbon Intensity (tCO2e / $M)",
                "unit": "tCO2e/$M",
                "desc": "IMF Carbon Footprint of Bank Loans (CFBL) — emissions intensity of domestic bank lending portfolios.",
                "scale": ["#FFF8E7", "#FCD34D", "#D97706", "#9A3412", "#451A03"],
            },
        },
        "hover_cumul": "Cumulative Issuance",
        "hover_2024": "2024 Issuance",
        "hover_sov": "Sovereign Share",
        "hover_sources": "Sources",
        "top12": "Top 12 Economies",
        "ts_title": "Global Annual Green Bond Issuance (2012–2024)",
        "ts_y": "Annual Issuance ($B)",
        "ts_issuer": "Issuer",
        "rest_world": "Rest of World",
        "sec_title": "Use of Proceeds (CBI Certified)",
        "sec_x": "Certified Volume ($B)",
        "ov_title": "Are High-Carbon Banking Systems Issuing Green Bonds?",
        "ov_sub": "Comparing IMF Carbon Footprint of Bank Loans (CFBL) against cumulative green bond issuance across overlapping economies",
        "ov_x": "Bank Loan Carbon Intensity (tCO2e / $M)",
        "ov_y": "Cumulative Green Bond Issuance ($B)",
        "ov_color": "Carbon Trend",
        "expander": "View Full Country Table (114 Economies)",
        "table_cols": {
            "Country": "Country",
            "ISO3": "ISO3",
            "Green_Cumul_Best": "Cumulative ($B)",
            "Green_2024_Best": "2024 ($B)",
            "Sov_Share_Pct": "Sovereign Share (%)",
            "CBI_USD_B": "CBI Certified ($B)",
            "CFBL_2018": "Bank Carbon Intensity",
            "Data_Sources": "Sources",
        },
    },
    "FR": {
        "title": "Observatoire Mondial des Obligations Vertes & de l'Empreinte Carbone",
        "subtitle": "Émissions d'obligations durables (FMI, Banque Mondiale, CBI) vs intensité carbone des prêts bancaires dans 114 économies",
        "kpi_cumul": "Émissions Vertes Cumulées",
        "kpi_2024": "Émissions Annuelles 2024",
        "kpi_cbi": "Volume Certifié CBI",
        "kpi_countries": "Économies Émettrices Actives",
        "tabs": [
            "🌿 Carte Mondiale des Émissions",
            "📈 Croissance & Secteurs",
            "⚖️ Intensité Carbone vs Obligations Vertes",
        ],
        "indicator_label": "Sélectionner un indicateur mondial",
        "metrics": {
            "cumul": {
                "label": "Émissions Cumulées d'Obligations Vertes (Mds $)",
                "unit": "Mds $",
                "desc": "Volume total cumulé d'obligations vertes émises sur l'ensemble de la période suivie (meilleure estimation FMI & Banque Mondiale).",
                "scale": ["#E8F5E9", "#A5D6A7", "#52B788", "#2D6A4F", "#1B4332"],
            },
            "y2024": {
                "label": "Émissions d'Obligations Vertes en 2024 (Mds $)",
                "unit": "Mds $",
                "desc": "Volume annuel d'obligations vertes enregistrées en 2024.",
                "scale": ["#ECFDF5", "#6EE7B7", "#10B981", "#047857", "#064E3B"],
            },
            "sov": {
                "label": "Part Souveraine des Obligations Vertes (%)",
                "unit": "%",
                "desc": "Part des obligations vertes cumulées d'un pays émises directement par l'État souverain.",
                "scale": ["#F1F8E9", "#AED581", "#7CB342", "#558B2F", "#33691E"],
            },
            "cfbl": {
                "label": "Intensité Carbone des Prêts Bancaires (tCO2e / M$)",
                "unit": "tCO2e/M$",
                "desc": "Empreinte carbone des prêts bancaires du FMI (CFBL) — intensité d'émissions des portefeuilles de crédit nationaux.",
                "scale": ["#FFF8E7", "#FCD34D", "#D97706", "#9A3412", "#451A03"],
            },
        },
        "hover_cumul": "Émissions cumulées",
        "hover_2024": "Émissions 2024",
        "hover_sov": "Part souveraine",
        "hover_sources": "Sources",
        "top12": "Top 12 des Économies",
        "ts_title": "Émissions Annuelles Mondiales d'Obligations Vertes (2012–2024)",
        "ts_y": "Émissions Annuelles (Mds $)",
        "ts_issuer": "Émetteur",
        "rest_world": "Reste du monde",
        "sec_title": "Affectation des Fonds (Certifiés CBI)",
        "sec_x": "Volume Certifié (Mds $)",
        "ov_title": "Les Systèmes Bancaires Fortement Carbonés Émettent-ils des Obligations Vertes ?",
        "ov_sub": "Comparaison entre l'empreinte carbone des prêts bancaires (FMI) et les émissions cumulées d'obligations vertes",
        "ov_x": "Intensité Carbone des Prêts Bancaires (tCO2e / M$)",
        "ov_y": "Émissions Cumulées d'Obligations Vertes (Mds $)",
        "ov_color": "Tendance Carbone",
        "expander": "Afficher le tableau complet des pays (114 économies)",
        "table_cols": {
            "Country": "Pays",
            "ISO3": "ISO3",
            "Green_Cumul_Best": "Cumulé (Mds $)",
            "Green_2024_Best": "2024 (Mds $)",
            "Sov_Share_Pct": "Part Souveraine (%)",
            "CBI_USD_B": "Certifié CBI (Mds $)",
            "CFBL_2018": "Intensité Carbone Bancaire",
            "Data_Sources": "Sources",
        },
    },
}

PROCESSED_DIR = "data/processed"

@st.cache_data
def load_data():
    map_df = pd.read_csv(os.path.join(PROCESSED_DIR, "map_data_combined.csv"))
    ts_df = pd.read_csv(os.path.join(PROCESSED_DIR, "imf_green_bonds_timeseries.csv"))
    sec_df = pd.read_csv(os.path.join(PROCESSED_DIR, "cbi_by_sector.csv"))
    ov_df = pd.read_csv(os.path.join(PROCESSED_DIR, "cfbl_green_bond_overlap.csv"))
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
# TOP BAR: TITLE + LANGUAGE SWITCHER (EN / FR)
# ---------------------------------------------------------
head_col, lang_col = st.columns([5.2, 1])
with lang_col:
    lang_choice = st.radio(
        "Language / Langue",
        options=["EN", "FR"],
        format_func=lambda x: "🇬🇧 EN" if x == "EN" else "🇫🇷 FR",
        horizontal=True,
        label_visibility="collapsed",
    )

T = TEXT[lang_choice]

with head_col:
    st.title(T["title"])
    st.caption(T["subtitle"])

# ---------------------------------------------------------
# KPI RIBBON
# ---------------------------------------------------------
total_cumul = df_map["Green_Cumul_Best"].sum()
total_2024 = df_map["Green_2024_Best"].sum()
active_countries = int((df_map["Green_Cumul_Best"] > 0).sum())
cbi_certified = df_map["CBI_USD_B"].sum()

k1, k2, k3, k4 = st.columns(4)
k1.metric(T["kpi_cumul"], f"${total_cumul:,.1f}B")
k2.metric(T["kpi_2024"], f"${total_2024:,.1f}B")
k3.metric(T["kpi_cbi"], f"${cbi_certified:,.1f}B")
k4.metric(T["kpi_countries"], f"{active_countries} / {len(df_map)}")

st.write("")

# ---------------------------------------------------------
# NAVIGATION TABS
# ---------------------------------------------------------
tab_map, tab_trends, tab_carbon = st.tabs(T["tabs"])

# =========================================================
# TAB 1: GLOBAL MAP + TOP 12 RANKING
# =========================================================
with tab_map:
    metric_keys = ["cumul", "y2024", "sov", "cfbl"]
    col_map = {
        "cumul": "Green_Cumul_Best",
        "y2024": "Green_2024_Best",
        "sov": "Sov_Share_Pct",
        "cfbl": "CFBL_2018",
    }

    ctrl_col, info_col = st.columns([1.3, 2.7])
    with ctrl_col:
        selected_key = st.selectbox(
            T["indicator_label"],
            options=metric_keys,
            format_func=lambda k: T["metrics"][k]["label"],
        )
    meta = T["metrics"][selected_key]
    col_name = col_map[selected_key]

    with info_col:
        st.success(meta["desc"])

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
            marker_line_color="#B7CEBA",
            marker_line_width=0.6,
            hovertemplate=(
                "<b>%{hovertext}</b><br>"
                f"{meta['label']}: <b>%{{z:,.2f}}</b><br>"
                f"{T['hover_cumul']}: $%{{customdata[0]:,.1f}}B<br>"
                f"{T['hover_2024']}: $%{{customdata[1]:,.1f}}B<br>"
                f"{T['hover_sov']}: %{{customdata[2]:.1f}}%<br>"
                f"{T['hover_sources']}: %{{customdata[3]}}<extra></extra>"
            ),
        )
        fig_map.update_geos(
            showframe=False,
            showcoastlines=True,
            coastlinecolor="#84A98C",
            coastlinewidth=0.6,
            showocean=True,
            oceancolor="#EDF4EE",
            showland=True,
            landcolor="#DDE8DF",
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
                bgcolor="rgba(255,255,255,0.88)",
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
            title=f"{T['top12']} ({meta['unit']})",
        )
        fig_bar.update_traces(textposition="outside", cliponaxis=False)
        fig_bar.update_layout(
            height=480,
            margin=dict(l=10, r=48, t=40, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="#DCE8DD", title=""),
            yaxis=dict(title=""),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

# =========================================================
# TAB 2: HISTORICAL GROWTH & SECTORS
# =========================================================
with tab_trends:
    c_left, c_right = st.columns([1.4, 1])

    with c_left:
        st.subheader(T["ts_title"])
        ts_recent = df_ts[df_ts["Year"] >= 2012].copy()
        top6_names = (
            ts_recent.groupby("Country")["Green_Issuance_USD_B"]
            .sum()
            .nlargest(6)
            .index.tolist()
        )
        ts_recent["Group"] = ts_recent["Country"].where(
            ts_recent["Country"].isin(top6_names), T["rest_world"]
        )
        ts_grouped = ts_recent.groupby(["Year", "Group"], as_index=False)["Green_Issuance_USD_B"].sum()

        fig_area = px.bar(
            ts_grouped,
            x="Year",
            y="Green_Issuance_USD_B",
            color="Group",
            color_discrete_sequence=[
                "#1B4332", "#2D6A4F", "#40916C", "#52B788", "#74C69D", "#95D5B2", "#CBD8CE"
            ],
            labels={"Green_Issuance_USD_B": T["ts_y"], "Group": T["ts_issuer"]},
        )
        fig_area.update_layout(
            height=430,
            margin=dict(l=10, r=10, t=15, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis=dict(dtick=1, showgrid=False),
            yaxis=dict(gridcolor="#DCE8DD"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        )
        st.plotly_chart(fig_area, use_container_width=True)

    with c_right:
        st.subheader(T["sec_title"])
        top_sec = df_sector.nlargest(10, "Total_USD_B").sort_values("Total_USD_B", ascending=True)
        fig_sec = px.bar(
            top_sec,
            x="Total_USD_B",
            y="Primary_Sector",
            orientation="h",
            text=top_sec["Total_USD_B"].map(lambda v: f"${v:,.1f}B"),
            color="Total_USD_B",
            color_continuous_scale=["#74C69D", "#40916C", "#2D6A4F", "#1B4332"],
            labels={"Total_USD_B": T["sec_x"], "Primary_Sector": ""},
        )
        fig_sec.update_traces(textposition="outside", cliponaxis=False)
        fig_sec.update_layout(
            height=430,
            margin=dict(l=10, r=58, t=15, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            coloraxis_showscale=False,
            xaxis=dict(gridcolor="#DCE8DD"),
        )
        st.plotly_chart(fig_sec, use_container_width=True)

# =========================================================
# TAB 3: CARBON INTENSITY VS. GREEN BONDS
# =========================================================
with tab_carbon:
    st.subheader(T["ov_title"])
    st.caption(T["ov_sub"])

    ov_clean = df_overlap.dropna(subset=["CFBL_2018", "Green_Cumulative_USD_B"]).copy()
    fig_scat = px.scatter(
        ov_clean,
        x="CFBL_2018",
        y="Green_Cumulative_USD_B",
        size="Green_Cumulative_USD_B",
        color="CFBL_Trend",
        text="Country",
        color_continuous_scale=["#1B4332", "#74C69D", "#FBBF24", "#B45309"],
        labels={
            "CFBL_2018": T["ov_x"],
            "Green_Cumulative_USD_B": T["ov_y"],
            "CFBL_Trend": T["ov_color"],
        },
        height=460,
    )
    fig_scat.update_traces(textposition="top center", marker=dict(line=dict(width=1, color="#1B4332")))
    fig_scat.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="#DCE8DD"),
        yaxis=dict(gridcolor="#DCE8DD"),
    )
    st.plotly_chart(fig_scat, use_container_width=True)

    with st.expander(T["expander"]):
        cols = list(T["table_cols"].keys())
        renamed = df_map[cols].sort_values("Green_Cumul_Best", ascending=False).rename(columns=T["table_cols"])
        st.dataframe(renamed, use_container_width=True, hide_index=True)
        # ---------------------------------------------------------
# PIED DE PAGE / FOOTER COPYRIGHT
# ---------------------------------------------------------
footer_text = (
    "© 2026 Mohamed Aouel — Tous droits réservés"
    if lang_choice == "FR"
    else "© 2026 Mohamed Aouel — All rights reserved"
)

st.markdown(
    f"""
    <div style="
        margin-top: 2.5rem;
        padding-top: 0.9rem;
        border-top: 1px solid #C7DEC9;
        text-align: center;
        font-size: 0.78rem;
        color: #52796F;
        letter-spacing: 0.02em;
    ">
        {footer_text}
    </div>
    """,
    unsafe_allow_html=True,
)

