import os
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIG & LUSH BOTANICAL STYLING
# ---------------------------------------------------------
st.set_page_config(
    page_title="Green Bond & Carbon Tracker | Mohamed Aouel",
    page_icon="\U0001F33F",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    .block-container {
        padding-top: 2.6rem;
        padding-bottom: 2.2rem;
        max-width: 1400px;
    }

    /* Botanical Hero Banner */
    .hero-card {
        background: linear-gradient(125deg, #0D2B1F 0%, #1B4332 52%, #2D6A4F 100%);
        padding: 1.55rem 2rem;
        border-radius: 16px;
        color: #FFFFFF;
        box-shadow: 0 10px 26px rgba(13, 43, 31, 0.16);
        border: 1px solid rgba(149, 213, 178, 0.25);
        margin-bottom: 0.9rem;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(149, 213, 178, 0.18);
        color: #B7E4C7;
        border: 1px solid rgba(183, 228, 199, 0.35);
        padding: 3px 11px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 1.75rem;
        font-weight: 800;
        margin: 0 0 0.35rem 0;
        color: #FFFFFF;
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .hero-sub {
        font-size: 0.94rem;
        color: #D8F3DC;
        margin: 0;
        opacity: 0.92;
    }

    /* Elevated KPI Cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #FFFFFF 0%, #EEF6F0 100%);
        border: 1px solid #C7DEC9;
        border-left: 5px solid #2D6A4F;
        padding: 14px 18px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(27, 67, 50, 0.06);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 18px rgba(27, 67, 50, 0.11);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.82rem;
        color: #3A5A40;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.65rem;
        color: #1B4332;
        font-weight: 800;
    }

    /* Clean Pill Tabs */
    div[data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #E6EFE8;
        padding: 6px;
        border-radius: 12px;
        margin-bottom: 0.75rem;
    }
    button[data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 8px;
        padding: 8px 18px;
        color: #1B4332;
        font-weight: 600;
        border: none !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background-color: #1B4332 !important;
        color: #FFFFFF !important;
        box-shadow: 0 2px 6px rgba(27, 67, 50, 0.22);
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# BILINGUAL DICTIONARY (EN / FR) - SAFE UNICODE ESCAPES
# ---------------------------------------------------------
TEXT = {
    "EN": {
        "badge": "Sustainable Finance Observatory • 114 Economies",
        "title": "Global Green Bond Market & Carbon Footprint Tracker",
        "subtitle": "Interactive 3D geospatial analysis of green debt issuance (IMF, World Bank, CBI) vs. banking sector carbon intensity",
        "kpi_cumul": "Cumulative Green Issuance",
        "kpi_2024": "2024 Annual Issuance",
        "kpi_cbi": "CBI-Certified Volume",
        "kpi_countries": "Active Issuing Economies",
        "tabs": [
            "\U0001F30D Interactive 3D Earth",
            "\U0001F4C8 Historical Growth & Sectors",
            "\u2696\uFE0F Carbon Intensity vs. Green Bonds",
        ],
        "indicator_label": "Global Indicator",
        "camera_label": "Rotate Earth Focus",
        "globe_hint": "Drag the globe to spin in 3D • Scroll to zoom • Hover any country for details",
        "views": {
            "americas": ("\U0001F30E Americas & Atlantic", -45, 18),
            "europe": ("\U0001F30D Europe & Mediterranean", 15, 46),
            "asia": ("\U0001F30F Asia-Pacific", 105, 22),
            "mea": ("\U0001F30D Middle East & Africa", 28, 5),
        },
        "metrics": {
            "cumul": {
                "label": "Cumulative Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Total cumulative green bond volume issued across all tracked years (best estimate across IMF & World Bank).",
                "scale": ["#D8F3DC", "#95D5B2", "#52B788", "#2D6A4F", "#081C15"],
            },
            "y2024": {
                "label": "2024 Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Annual green bond issuance recorded in 2024.",
                "scale": ["#D1FAE5", "#6EE7B7", "#10B981", "#047857", "#022C22"],
            },
            "sov": {
                "label": "Sovereign Share of Green Bonds (%)",
                "unit": "%",
                "desc": "Percentage of a country's cumulative green bonds issued directly by the sovereign government.",
                "scale": ["#ECFCCB", "#BEF264", "#84CC16", "#4D7C0F", "#1A2E05"],
            },
            "cfbl": {
                "label": "Bank Loan Carbon Intensity (tCO2e / $M)",
                "unit": "tCO2e/$M",
                "desc": "IMF Carbon Footprint of Bank Loans (CFBL) — emissions intensity of domestic bank lending portfolios.",
                "scale": ["#FEF3C7", "#FBBF24", "#D97706", "#9A3412", "#451A03"],
            },
        },
        "hover_cumul": "Cumulative Issuance",
        "hover_2024": "2024 Issuance",
        "hover_sov": "Sovereign Share",
        "hover_sources": "Sources",
        "top12": "Top 12 Economies",
        "spotlight_label": "\U0001F50E Country Spotlight — Inspect a single economy:",
        "spot_cumul": "Cumulative Green Bonds",
        "spot_2024": "2024 Issuance",
        "spot_sov": "Sovereign Share",
        "spot_cbi": "CBI Certified",
        "spot_cfbl": "Bank Carbon Intensity",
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
        "footer": "© 2026 Mohamed Aouel — All rights reserved",
    },
    "FR": {
        "badge": "Observatoire de la Finance Durable • 114 Économies",
        "title": "Observatoire Mondial des Obligations Vertes & de l'Empreinte Carbone",
        "subtitle": "Analyse géospatiale 3D des émissions d'obligations vertes (FMI, Banque Mondiale, CBI) vs intensité carbone bancaire",
        "kpi_cumul": "Émissions Vertes Cumulées",
        "kpi_2024": "Émissions Annuelles 2024",
        "kpi_cbi": "Volume Certifié CBI",
        "kpi_countries": "Économies Émettrices Actives",
        "tabs": [
            "\U0001F30D Globe Terrestre 3D Interactif",
            "\U0001F4C8 Croissance & Secteurs",
            "\u2696\uFE0F Intensité Carbone vs Obligations Vertes",
        ],
        "indicator_label": "Indicateur Mondial",
        "camera_label": "Orienter le Globe",
        "globe_hint": "Faites glisser le globe pour le faire tourner en 3D • Zoomez à la molette • Survolez un pays",
        "views": {
            "europe": ("\U0001F30D Europe & Méditerranée", 15, 46),
            "americas": ("\U0001F30E Amériques & Atlantique", -45, 18),
            "asia": ("\U0001F30F Asie-Pacifique", 105, 22),
            "mea": ("\U0001F30D Moyen-Orient & Afrique", 28, 5),
        },
        "metrics": {
            "cumul": {
                "label": "Émissions Cumulées d'Obligations Vertes (Mds $)",
                "unit": "Mds $",
                "desc": "Volume total cumulé d'obligations vertes émises sur l'ensemble de la période suivie (meilleure estimation FMI & Banque Mondiale).",
                "scale": ["#D8F3DC", "#95D5B2", "#52B788", "#2D6A4F", "#081C15"],
            },
            "y2024": {
                "label": "Émissions d'Obligations Vertes en 2024 (Mds $)",
                "unit": "Mds $",
                "desc": "Volume annuel d'obligations vertes enregistrées en 2024.",
                "scale": ["#D1FAE5", "#6EE7B7", "#10B981", "#047857", "#022C22"],
            },
            "sov": {
                "label": "Part Souveraine des Obligations Vertes (%)",
                "unit": "%",
                "desc": "Part des obligations vertes cumulées d'un pays émises directement par l'État souverain.",
                "scale": ["#ECFCCB", "#BEF264", "#84CC16", "#4D7C0F", "#1A2E05"],
            },
            "cfbl": {
                "label": "Intensité Carbone des Prêts Bancaires (tCO2e / M$)",
                "unit": "tCO2e/M$",
                "desc": "Empreinte carbone des prêts bancaires du FMI (CFBL) — intensité d'émissions des portefeuilles de crédit nationaux.",
                "scale": ["#FEF3C7", "#FBBF24", "#D97706", "#9A3412", "#451A03"],
            },
        },
        "hover_cumul": "Émissions cumulées",
        "hover_2024": "Émissions 2024",
        "hover_sov": "Part souveraine",
        "hover_sources": "Sources",
        "top12": "Top 12 des Économies",
        "spotlight_label": "\U0001F50E Focus Pays — Explorer une économie en détail :",
        "spot_cumul": "Obligations Vertes Cumulées",
        "spot_2024": "Émissions 2024",
        "spot_sov": "Part Souveraine",
        "spot_cbi": "Certifié CBI",
        "spot_cfbl": "Intensité Carbone Bancaire",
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
        "footer": "© 2026 Mohamed Aouel — Tous droits réservés",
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
# LANGUAGE STATE + BOTANICAL HERO BANNER + CLEAR TOGGLE BAR
# ---------------------------------------------------------
if "lang" not in st.session_state:
    st.session_state["lang"] = "EN"

T = TEXT[st.session_state["lang"]]

st.markdown(
    f"""
    <div class="hero-card">
        <div class="hero-badge">{T['badge']}</div>
        <div class="hero-title">{T['title']}</div>
        <p class="hero-sub">{T['subtitle']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

_, lang_col = st.columns([4.4, 1.4], vertical_alignment="center")
with lang_col:
    chosen_lang = st.segmented_control(
        "Language / Langue",
        options=["EN", "FR"],
        default=st.session_state["lang"],
        format_func=lambda x: "\U0001F1EC\U0001F1E7 English" if x == "EN" else "\U0001F1EB\U0001F1F7 Français",
        selection_mode="single",
        label_visibility="collapsed",
        key="lang_selector",
    )
    if chosen_lang and chosen_lang != st.session_state["lang"]:
        st.session_state["lang"] = chosen_lang
        st.rerun()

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
# TAB 1: INTERACTIVE 3D EARTH + TOP 12 + SPOTLIGHT
# =========================================================
with tab_map:
    metric_keys = ["cumul", "y2024", "sov", "cfbl"]
    col_map = {
        "cumul": "Green_Cumul_Best",
        "y2024": "Green_2024_Best",
        "sov": "Sov_Share_Pct",
        "cfbl": "CFBL_2018",
    }

    c_ind, c_cam = st.columns([1.45, 1.55], vertical_alignment="bottom")
    with c_ind:
        selected_key = st.selectbox(
            T["indicator_label"],
            options=metric_keys,
            format_func=lambda k: T["metrics"][k]["label"],
        )
    with c_cam:
        view_keys = list(T["views"].keys())
        selected_view = st.segmented_control(
            T["camera_label"],
            options=view_keys,
            default=view_keys[0],
            format_func=lambda v: T["views"][v][0],
            selection_mode="single",
        ) or view_keys[0]

    meta = T["metrics"][selected_key]
    col_name = col_map[selected_key]
    _, lon_center, lat_center = T["views"][selected_view]

    st.caption(f"\U0001F4A1 {meta['desc']}  |  \U0001F5B1\uFE0F *{T['globe_hint']}*")

    plot_df = df_map.dropna(subset=[col_name]).copy()
    plot_df = plot_df[plot_df[col_name] > 0]

    globe_col, rank_col = st.columns([1.45, 1], vertical_alignment="center")

    with globe_col:
        fig_globe = px.choropleth(
            plot_df,
            locations="ISO3",
            color=col_name,
            hover_name="Country",
            custom_data=["Green_Cumul_Best", "Green_2024_Best", "Sov_Share_Pct", "Data_Sources"],
            color_continuous_scale=meta["scale"],
            projection="orthographic",
        )
        fig_globe.update_traces(
            marker_line_color="#52796F",
            marker_line_width=0.65,
            hovertemplate=(
                "<b>%{hovertext}</b><br>"
                f"{meta['label']}: <b>%{{z:,.2f}}</b><br>"
                f"{T['hover_cumul']}: $%{{customdata[0]:,.1f}}B<br>"
                f"{T['hover_2024']}: $%{{customdata[1]:,.1f}}B<br>"
                f"{T['hover_sov']}: %{{customdata[2]:.1f}}%<br>"
                f"{T['hover_sources']}: %{{customdata[3]}}<extra></extra>"
            ),
        )
        fig_globe.update_geos(
            projection_rotation=dict(lon=lon_center, lat=lat_center, roll=0),
            showframe=False,
            showcoastlines=True,
            coastlinecolor="#40916C",
            coastlinewidth=0.75,
            showocean=True,
            oceancolor="#DDF0EA",
            showland=True,
            landcolor="#E8F0EA",
            showcountries=True,
            countrycolor="#B7CEBA",
            countrywidth=0.45,
            showlakes=True,
            lakecolor="#DDF0EA",
        )
        fig_globe.update_layout(
            margin=dict(l=0, r=0, t=5, b=5),
            height=530,
            paper_bgcolor="rgba(0,0,0,0)",
            dragmode="pan",
            coloraxis_colorbar=dict(
                title=meta["unit"],
                thickness=12,
                len=0.58,
                x=0.02,
                y=0.5,
                bgcolor="rgba(255,255,255,0.88)",
                bordercolor="#C7DEC9",
                borderwidth=1,
            ),
        )
        st.plotly_chart(fig_globe, use_container_width=True, config={"scrollZoom": True, "displayModeBar": False})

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
            height=510,
            margin=dict(l=10, r=52, t=42, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="#DCE8DD", title=""),
            yaxis=dict(title=""),
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={"displayModeBar": False})

    # Interactive Country Spotlight Drawer
    st.markdown("---")
    countries_sorted = sorted(df_map["Country"].dropna().unique())
    default_idx = countries_sorted.index("France") if "France" in countries_sorted else 0
    chosen_country = st.selectbox(T["spotlight_label"], options=countries_sorted, index=default_idx)
    row = df_map[df_map["Country"] == chosen_country].iloc[0]

    s1, s2, s3, s4, s5 = st.columns(5)
    s1.metric(T["spot_cumul"], f"${row['Green_Cumul_Best']:,.2f}B" if pd.notna(row["Green_Cumul_Best"]) else "N/A")
    s2.metric(T["spot_2024"], f"${row['Green_2024_Best']:,.2f}B" if pd.notna(row["Green_2024_Best"]) else "N/A")
    s3.metric(T["spot_sov"], f"{row['Sov_Share_Pct']:.1f}%" if pd.notna(row["Sov_Share_Pct"]) else "N/A")
    s4.metric(T["spot_cbi"], f"${row['CBI_USD_B']:,.2f}B" if pd.notna(row["CBI_USD_B"]) else "N/A")
    s5.metric(T["spot_cfbl"], f"{row['CFBL_2018']:,.1f}" if pd.notna(row["CFBL_2018"]) else "N/A")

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
            height=440,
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
            height=440,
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
# FOOTER COPYRIGHT
# ---------------------------------------------------------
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
        {T['footer']}
    </div>
    """,
    unsafe_allow_html=True,
)
