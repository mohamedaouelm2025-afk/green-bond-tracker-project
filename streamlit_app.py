import os
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="3D Green Bond & Carbon Observatory | Mohamed Aouel",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------
# LIVE MOVING BOTANICAL PARTICLE & AURORA BACKGROUND (60 FPS)
# ---------------------------------------------------------
components.html(
    """
    <script>
    (function() {
        const parentDoc = window.parent.document;
        if (parentDoc.getElementById("living-green-canvas")) return;

        const canvas = parentDoc.createElement("canvas");
        canvas.id = "living-green-canvas";
        Object.assign(canvas.style, {
            position: "fixed",
            top: "0",
            left: "0",
            width: "100vw",
            height: "100vh",
            zIndex: "0",
            pointerEvents: "none",
            background: "radial-gradient(circle at 20% 20%, #0b291e 0%, #061812 55%, #030d0a 100%)"
        });
        parentDoc.body.prepend(canvas);

        const ctx = canvas.getContext("2d");
        let w, h;
        function resize() {
            w = canvas.width = window.parent.innerWidth;
            h = canvas.height = window.parent.innerHeight;
        }
        resize();
        window.parent.addEventListener("resize", resize);

        // Floating bioluminescent botanical particles & leaves
        const particles = Array.from({ length: 75 }, () => ({
            x: Math.random() * w,
            y: Math.random() * h,
            r: 1.5 + Math.random() * 3.8,
            vx: (Math.random() - 0.5) * 0.45,
            vy: -0.25 - Math.random() * 0.55,
            alpha: 0.25 + Math.random() * 0.55,
            hue: 140 + Math.random() * 30,
            phase: Math.random() * Math.PI * 2
        }));

        let t = 0;
        function animate() {
            t += 0.012;
            ctx.clearRect(0, 0, w, h);

            // Flowing emerald aurora ribbons
            for (let i = 0; i < 3; i++) {
                ctx.beginPath();
                ctx.moveTo(0, h);
                for (let x = 0; x <= w; x += 28) {
                    const y = h * (0.35 + i * 0.2)
                        + Math.sin(x * 0.0025 + t + i * 1.7) * 75
                        + Math.cos(x * 0.0012 - t * 0.8) * 45;
                    ctx.lineTo(x, y);
                }
                ctx.lineTo(w, h);
                ctx.closePath();
                const grad = ctx.createLinearGradient(0, 0, w, h);
                grad.addColorStop(0, `rgba(16, 185, 129, ${0.045 - i * 0.01})`);
                grad.addColorStop(0.5, `rgba(52, 211, 153, ${0.06 - i * 0.012})`);
                grad.addColorStop(1, `rgba(5, 150, 105, ${0.035})`);
                ctx.fillStyle = grad;
                ctx.fill();
            }

            // Drifting glowing botanical spores
            for (const p of particles) {
                p.x += p.vx + Math.sin(t + p.phase) * 0.25;
                p.y += p.vy;
                if (p.y < -10) { p.y = h + 10; p.x = Math.random() * w; }
                if (p.x < -10) p.x = w + 10;
                if (p.x > w + 10) p.x = -10;

                const glow = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 3.2);
                glow.addColorStop(0, `hsla(${p.hue}, 85%, 68%, ${p.alpha})`);
                glow.addColorStop(1, `hsla(${p.hue}, 85%, 50%, 0)`);
                ctx.fillStyle = glow;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r * 3.2, 0, Math.PI * 2);
                ctx.fill();
            }

            requestAnimationFrame(animate);
        }
        animate();
    })();
    </script>
    """,
    height=0,
)

# ---------------------------------------------------------
# FROSTED GLASSMORPHISM & 3D DEPTH CSS
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #ECFDF5;
    }

    /* Make Streamlit wrapper transparent so live canvas shines through */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: transparent !important;
    }

    .block-container {
        position: relative;
        z-index: 2;
        padding-top: 2.6rem;
        padding-bottom: 2.2rem;
        max-width: 1420px;
    }

    /* Frosted Glass Hero Card */
    .hero-card {
        background: linear-gradient(135deg, rgba(13, 47, 34, 0.78) 0%, rgba(22, 78, 56, 0.65) 100%);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        padding: 1.6rem 2rem;
        border-radius: 18px;
        color: #FFFFFF;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(167, 243, 208, 0.28);
        border: 1px solid rgba(110, 231, 183, 0.32);
        margin-bottom: 0.9rem;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(16, 185, 129, 0.22);
        color: #6EE7B7;
        border: 1px solid rgba(110, 231, 183, 0.45);
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        margin-bottom: 0.55rem;
    }
    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        margin: 0 0 0.35rem 0;
        background: linear-gradient(90deg, #FFFFFF 0%, #A7F3D0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.02em;
    }
    .hero-sub {
        font-size: 0.95rem;
        color: #D1FAE5;
        margin: 0;
        opacity: 0.9;
    }

    /* 3D Floating Glass KPI Cards */
    div[data-testid="stMetric"] {
        background: rgba(12, 42, 31, 0.68);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(110, 231, 183, 0.28);
        border-left: 5px solid #10B981;
        padding: 15px 18px;
        border-radius: 14px;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.35);
        transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px) scale(1.01);
        border-color: #6EE7B7;
        box-shadow: 0 18px 36px rgba(16, 185, 129, 0.22);
    }
    div[data-testid="stMetricLabel"] {
        font-size: 0.8rem;
        color: #6EE7B7 !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.7rem;
        color: #FFFFFF !important;
        font-weight: 800;
    }

    /* Glass Pill Tabs */
    div[data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(10, 35, 26, 0.72);
        backdrop-filter: blur(12px);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(110, 231, 183, 0.22);
        margin-bottom: 0.8rem;
    }
    button[data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 10px;
        padding: 9px 18px;
        color: #A7F3D0 !important;
        font-weight: 600;
        border: none !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%) !important;
        color: #041B13 !important;
        font-weight: 800 !important;
        box-shadow: 0 4px 14px rgba(16, 185, 129, 0.4);
    }

    /* Inputs & Expanders in Dark Glass */
    div[data-baseweb="select"] > div, div[data-testid="stExpander"] {
        background-color: rgba(12, 42, 31, 0.75) !important;
        border-color: rgba(110, 231, 183, 0.3) !important;
        color: #ECFDF5 !important;
        border-radius: 10px;
    }
    h1, h2, h3, p, label, span {
        color: #ECFDF5;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# BILINGUAL DICTIONARY (EN / FR)
# ---------------------------------------------------------
TEXT = {
    "EN": {
        "badge": "3D Sustainable Finance Observatory • 114 Economies",
        "title": "Global Green Bond Market & Carbon Footprint Tracker",
        "subtitle": "Live rotating 3D Earth & multi-dimensional ESG analytics (IMF, World Bank, Climate Bonds Initiative)",
        "kpi_cumul": "Cumulative Green Issuance",
        "kpi_2024": "2024 Annual Issuance",
        "kpi_cbi": "CBI-Certified Volume",
        "kpi_countries": "Active Issuing Economies",
        "tabs": [
            "🌍 Live Spinning 3D Earth",
            "🏔️ 3D Growth Terrain & Sectors",
            "🔮 3D Carbon vs. Green Cloud",
        ],
        "indicator_label": "Global 3D Indicator",
        "spin_label": "Auto-Spin Earth",
        "globe_hint": "Earth rotates live in 3D • Drag anywhere to spin manually • Scroll to zoom • Hover any country",
        "metrics": {
            "cumul": {
                "label": "Cumulative Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Total cumulative green bond volume issued across all tracked years (best estimate across IMF & World Bank).",
                "scale": ["#064E3B", "#059669", "#10B981", "#34D399", "#A7F3D0"],
            },
            "y2024": {
                "label": "2024 Green Bond Issuance ($B)",
                "unit": "$B",
                "desc": "Annual green bond issuance recorded in 2024.",
                "scale": ["#065F46", "#0D9488", "#14B8A6", "#5EEAD4", "#CCFBF1"],
            },
            "sov": {
                "label": "Sovereign Share of Green Bonds (%)",
                "unit": "%",
                "desc": "Percentage of a country's cumulative green bonds issued directly by the sovereign government.",
                "scale": ["#1A2E05", "#4D7C0F", "#84CC16", "#BEF264", "#ECFCCB"],
            },
            "cfbl": {
                "label": "Bank Loan Carbon Intensity (tCO2e / $M)",
                "unit": "tCO2e/$M",
                "desc": "IMF Carbon Footprint of Bank Loans (CFBL) — emissions intensity of domestic bank lending portfolios.",
                "scale": ["#451A03", "#B45309", "#F59E0B", "#FCD34D", "#FEF3C7"],
            },
        },
        "hover_cumul": "Cumulative Issuance",
        "hover_2024": "2024 Issuance",
        "hover_sov": "Sovereign Share",
        "hover_sources": "Sources",
        "top12": "Top 12 Economies",
        "spotlight_label": "🔎 Country Spotlight — Inspect a single economy:",
        "spot_cumul": "Cumulative Green Bonds",
        "spot_2024": "2024 Issuance",
        "spot_sov": "Sovereign Share",
        "spot_cbi": "CBI Certified",
        "spot_cfbl": "Bank Carbon Intensity",
        "ts_title": "3D Issuance Elevation Terrain (Top 10 Economies, 2014–2024)",
        "ts_sub": "Drag to rotate the 3D issuance mountain range across time and countries",
        "sec_title": "Use of Proceeds (CBI Certified)",
        "sec_x": "Certified Volume ($B)",
        "ov_title": "3D Space: Banking Carbon Intensity × Cumulative Issuance × 2024 Momentum",
        "ov_sub": "Rotate the 3D cube to explore how high-carbon banking economies compare against green bond issuance",
        "ov_x": "Bank Carbon Intensity (tCO2e/$M)",
        "ov_y": "Cumulative Green Bonds ($B)",
        "ov_z": "2024 Issuance ($B)",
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
        "badge": "Observatoire 3D de la Finance Durable • 114 Économies",
        "title": "Observatoire Mondial des Obligations Vertes & de l'Empreinte Carbone",
        "subtitle": "Globe terrestre 3D en rotation & analytique ESG multidimensionnelle (FMI, Banque Mondiale, CBI)",
        "kpi_cumul": "Émissions Vertes Cumulées",
        "kpi_2024": "Émissions Annuelles 2024",
        "kpi_cbi": "Volume Certifié CBI",
        "kpi_countries": "Économies Émettrices Actives",
        "tabs": [
            "🌍 Globe Terrestre 3D Rotatif",
            "🏔️ Relief 3D & Secteurs",
            "🔮 Nuage 3D Carbone vs Vert",
        ],
        "indicator_label": "Indicateur 3D Mondial",
        "spin_label": "Rotation Auto du Globe",
        "globe_hint": "Le globe tourne en 3D • Faites glisser pour pivoter librement • Zoomez à la molette • Survolez un pays",
        "metrics": {
            "cumul": {
                "label": "Émissions Cumulées d'Obligations Vertes (Mds $)",
                "unit": "Mds $",
                "desc": "Volume total cumulé d'obligations vertes émises sur l'ensemble de la période suivie (FMI & Banque Mondiale).",
                "scale": ["#064E3B", "#059669", "#10B981", "#34D399", "#A7F3D0"],
            },
            "y2024": {
                "label": "Émissions d'Obligations Vertes en 2024 (Mds $)",
                "unit": "Mds $",
                "desc": "Volume annuel d'obligations vertes enregistrées en 2024.",
                "scale": ["#065F46", "#0D9488", "#14B8A6", "#5EEAD4", "#CCFBF1"],
            },
            "sov": {
                "label": "Part Souveraine des Obligations Vertes (%)",
                "unit": "%",
                "desc": "Part des obligations vertes cumulées d'un pays émises directement par l'État souverain.",
                "scale": ["#1A2E05", "#4D7C0F", "#84CC16", "#BEF264", "#ECFCCB"],
            },
            "cfbl": {
                "label": "Intensité Carbone des Prêts Bancaires (tCO2e / M$)",
                "unit": "tCO2e/M$",
                "desc": "Empreinte carbone des prêts bancaires du FMI (CFBL) — intensité d'émissions des portefeuilles bancaires.",
                "scale": ["#451A03", "#B45309", "#F59E0B", "#FCD34D", "#FEF3C7"],
            },
        },
        "hover_cumul": "Émissions cumulées",
        "hover_2024": "Émissions 2024",
        "hover_sov": "Part souveraine",
        "hover_sources": "Sources",
        "top12": "Top 12 des Économies",
        "spotlight_label": "🔎 Focus Pays — Explorer une économie en détail :",
        "spot_cumul": "Obligations Vertes Cumulées",
        "spot_2024": "Émissions 2024",
        "spot_sov": "Part Souveraine",
        "spot_cbi": "Certifié CBI",
        "spot_cfbl": "Intensité Carbone Bancaire",
        "ts_title": "Relief 3D des Émissions (Top 10 des Économies, 2014–2024)",
        "ts_sub": "Faites pivoter la chaîne de montagnes 3D des émissions par année et par pays",
        "sec_title": "Affectation des Fonds (Certifiés CBI)",
        "sec_x": "Volume Certifié (Mds $)",
        "ov_title": "Espace 3D : Intensité Carbone Bancaire × Émissions Cumulées × Élan 2024",
        "ov_sub": "Faites pivoter le cube 3D pour comparer l'intensité carbone bancaire aux émissions d'obligations vertes",
        "ov_x": "Intensité Carbone Bancaire (tCO2e/M$)",
        "ov_y": "Obligations Vertes Cumulées (Mds $)",
        "ov_z": "Émissions 2024 (Mds $)",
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
        format_func=lambda x: "🇬🇧 English" if x == "EN" else "🇫🇷 Français",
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
# TAB 1: SELF-SPINNING 3D EARTH GLOBE + TOP 12 + SPOTLIGHT
# =========================================================
with tab_map:
    metric_keys = ["cumul", "y2024", "sov", "cfbl"]
    col_map = {
        "cumul": "Green_Cumul_Best",
        "y2024": "Green_2024_Best",
        "sov": "Sov_Share_Pct",
        "cfbl": "CFBL_2018",
    }

    c_ind, c_spin = st.columns([2.2, 1], vertical_alignment="center")
    with c_ind:
        selected_key = st.selectbox(
            T["indicator_label"],
            options=metric_keys,
            format_func=lambda k: T["metrics"][k]["label"],
        )
    with c_spin:
        auto_spin = st.toggle(f"🔄 {T['spin_label']}", value=True)

    meta = T["metrics"][selected_key]
    col_name = col_map[selected_key]

    st.caption(f"💡 {meta['desc']}  |  🖱️ *{T['globe_hint']}*")

    plot_df = df_map.dropna(subset=[col_name]).copy()
    plot_df = plot_df[plot_df[col_name] > 0]

    globe_col, rank_col = st.columns([1.45, 1], vertical_alignment="center")

    with globe_col:
        # Build 360-degree animated rotation frames for a literally spinning 3D Earth
        angles = list(range(-180, 180, 6)) if auto_spin else [15]
        frames = [
            go.Frame(layout=dict(geo=dict(projection_rotation=dict(lon=lon, lat=18, roll=0))))
            for lon in angles
        ]

        fig_globe = go.Figure(
            data=[
                go.Choropleth(
                    locations=plot_df["ISO3"],
                    z=plot_df[col_name],
                    text=plot_df["Country"],
                    customdata=np.stack(
                        [
                            plot_df["Green_Cumul_Best"].fillna(0),
                            plot_df["Green_2024_Best"].fillna(0),
                            plot_df["Sov_Share_Pct"].fillna(0),
                            plot_df["Data_Sources"].fillna(""),
                        ],
                        axis=-1,
                    ),
                    colorscale=meta["scale"],
                    marker_line_color="#6EE7B7",
                    marker_line_width=0.6,
                    colorbar=dict(
                        title=dict(text=meta["unit"], font=dict(color="#ECFDF5")),
                        tickfont=dict(color="#ECFDF5"),
                        thickness=12,
                        len=0.58,
                        x=0.01,
                        y=0.5,
                        bgcolor="rgba(6, 24, 18, 0.72)",
                        bordercolor="rgba(110, 231, 183, 0.35)",
                        borderwidth=1,
                    ),
                    hovertemplate=(
                        "<b>%{text}</b><br>"
                        f"{meta['label']}: <b>%{{z:,.2f}}</b><br>"
                        f"{T['hover_cumul']}: $%{{customdata[0]:,.1f}}B<br>"
                        f"{T['hover_2024']}: $%{{customdata[1]:,.1f}}B<br>"
                        f"{T['hover_sov']}: %{{customdata[2]:.1f}}%<br>"
                        f"{T['hover_sources']}: %{{customdata[3]}}<extra></extra>"
                    ),
                )
            ],
            frames=frames,
        )

        fig_globe.update_geos(
            projection_type="orthographic",
            projection_rotation=dict(lon=15, lat=18, roll=0),
            showframe=False,
            showcoastlines=True,
            coastlinecolor="#34D399",
            coastlinewidth=0.85,
            showocean=True,
            oceancolor="#06211A",
            showland=True,
            landcolor="#0D382B",
            showcountries=True,
            countrycolor="#1E5B47",
            countrywidth=0.5,
            showlakes=True,
            lakecolor="#06211A",
            bgcolor="rgba(0,0,0,0)",
        )

        layout_kwargs = dict(
            margin=dict(l=0, r=0, t=5, b=5),
            height=540,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            dragmode="pan",
        )
        if auto_spin:
            layout_kwargs["updatemenus"] = [
                dict(
                    type="buttons",
                    showactive=False,
                    x=0.02,
                    y=0.05,
                    bgcolor="rgba(12, 42, 31, 0.85)",
                    bordercolor="#34D399",
                    font=dict(color="#ECFDF5", size=11),
                    buttons=[
                        dict(
                            label="▶ Spin",
                            method="animate",
                            args=[
                                None,
                                dict(
                                    frame=dict(duration=90, redraw=True),
                                    fromcurrent=True,
                                    transition=dict(duration=0),
                                    mode="immediate",
                                ),
                            ],
                        ),
                        dict(
                            label="❚❚ Pause",
                            method="animate",
                            args=[
                                [None],
                                dict(
                                    frame=dict(duration=0, redraw=False),
                                    mode="immediate",
                                    transition=dict(duration=0),
                                ),
                            ],
                        ),
                    ],
                )
            ]

        fig_globe.update_layout(**layout_kwargs)
        st.plotly_chart(
            fig_globe,
            use_container_width=True,
            config={"scrollZoom": True, "displayModeBar": False},
        )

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
        fig_bar.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#ECFDF5"),
            marker=dict(line=dict(color="#A7F3D0", width=0.6)),
        )
        fig_bar.update_layout(
            height=520,
            margin=dict(l=10, r=52, t=44, b=10),
            paper_bgcolor="rgba(10, 35, 26, 0.55)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#ECFDF5"),
            title_font=dict(color="#6EE7B7", size=15),
            coloraxis_showscale=False,
            xaxis=dict(showgrid=True, gridcolor="rgba(110, 231, 183, 0.14)", title=""),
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
# TAB 2: 3D SURFACE ELEVATION TERRAIN & SECTORS
# =========================================================
with tab_trends:
    c_left, c_right = st.columns([1.45, 1])

    with c_left:
        st.subheader(T["ts_title"])
        st.caption(T["ts_sub"])
        ts_recent = df_ts[df_ts["Year"] >= 2014].copy()
        top10_countries = (
            ts_recent.groupby("Country")["Green_Issuance_USD_B"]
            .sum()
            .nlargest(10)
            .index.tolist()
        )
        piv = (
            ts_recent[ts_recent["Country"].isin(top10_countries)]
            .pivot_table(index="Country", columns="Year", values="Green_Issuance_USD_B", aggfunc="sum")
            .reindex(top10_countries)
            .fillna(0)
        )

        fig_surface = go.Figure(
            data=[
                go.Surface(
                    z=piv.values,
                    x=piv.columns.astype(str),
                    y=piv.index,
                    colorscale=["#064E3B", "#059669", "#10B981", "#34D399", "#A7F3D0"],
                    colorbar=dict(title="$B", tickfont=dict(color="#ECFDF5"), title_font=dict(color="#ECFDF5")),
                    contours=dict(
                        z=dict(show=True, usecolormap=True, highlightcolor="#FFFFFF", project_z=True)
                    ),
                )
            ]
        )
        fig_surface.update_layout(
            height=470,
            margin=dict(l=0, r=0, t=10, b=0),
            paper_bgcolor="rgba(10, 35, 26, 0.55)",
            font=dict(color="#ECFDF5"),
            scene=dict(
                xaxis=dict(title="Year", backgroundcolor="rgba(6,24,18,0.6)", gridcolor="#1E5B47"),
                yaxis=dict(title="", backgroundcolor="rgba(6,24,18,0.6)", gridcolor="#1E5B47"),
                zaxis=dict(title="Issuance ($B)", backgroundcolor="rgba(6,24,18,0.6)", gridcolor="#1E5B47"),
                camera=dict(eye=dict(x=1.65, y=-1.65, z=1.15)),
            ),
        )
        st.plotly_chart(fig_surface, use_container_width=True)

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
            color_continuous_scale=["#059669", "#10B981", "#34D399", "#A7F3D0"],
            labels={"Total_USD_B": T["sec_x"], "Primary_Sector": ""},
        )
        fig_sec.update_traces(textposition="outside", cliponaxis=False, textfont=dict(color="#ECFDF5"))
        fig_sec.update_layout(
            height=470,
            margin=dict(l=10, r=58, t=15, b=10),
            paper_bgcolor="rgba(10, 35, 26, 0.55)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#ECFDF5"),
            coloraxis_showscale=False,
            xaxis=dict(gridcolor="rgba(110, 231, 183, 0.14)"),
        )
        st.plotly_chart(fig_sec, use_container_width=True)

# =========================================================
# TAB 3: TRUE 3D SCATTER CLOUD (CARBON VS GREEN BONDS)
# =========================================================
with tab_carbon:
    st.subheader(T["ov_title"])
    st.caption(T["ov_sub"])

    ov_clean = df_overlap.dropna(subset=["CFBL_2018", "Green_Cumulative_USD_B", "Green_2024_USD_B"]).copy()
    fig_3d = px.scatter_3d(
        ov_clean,
        x="CFBL_2018",
        y="Green_Cumulative_USD_B",
        z="Green_2024_USD_B",
        size="Green_Cumulative_USD_B",
        color="CFBL_Trend",
        text="Country",
        color_continuous_scale=["#34D399", "#FBBF24", "#EF4444"],
        labels={
            "CFBL_2018": T["ov_x"],
            "Green_Cumulative_USD_B": T["ov_y"],
            "Green_2024_USD_B": T["ov_z"],
            "CFBL_Trend": T["ov_color"],
        },
        height=520,
    )
    fig_3d.update_traces(
        textfont=dict(color="#ECFDF5", size=10),
        marker=dict(line=dict(width=1, color="#FFFFFF"), opacity=0.92),
    )
    fig_3d.update_layout(
        margin=dict(l=0, r=0, t=10, b=0),
        paper_bgcolor="rgba(10, 35, 26, 0.55)",
        font=dict(color="#ECFDF5"),
        scene=dict(
            xaxis=dict(backgroundcolor="rgba(6,24,18,0.65)", gridcolor="#1E5B47"),
            yaxis=dict(backgroundcolor="rgba(6,24,18,0.65)", gridcolor="#1E5B47"),
            zaxis=dict(backgroundcolor="rgba(6,24,18,0.65)", gridcolor="#1E5B47"),
        ),
    )
    st.plotly_chart(fig_3d, use_container_width=True)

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
        border-top: 1px solid rgba(110, 231, 183, 0.28);
        text-align: center;
        font-size: 0.8rem;
        color: #A7F3D0;
        letter-spacing: 0.03em;
    ">
        {T['footer']}
    </div>
    """,
    unsafe_allow_html=True,
)
        
