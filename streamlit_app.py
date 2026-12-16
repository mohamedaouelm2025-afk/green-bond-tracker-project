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
                "desc": "Volume total cumulé d'obligations vertes émises sur l'ensemble de la période suiv
