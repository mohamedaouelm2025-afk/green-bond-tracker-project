import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Green Bond Tracker", layout="wide")
st.title("Global Green Bond Issuance & Carbon Footprint Tracker")
st.caption("Interactive dashboard built on processed IMF, World Bank, and Climate Bonds Initiative (CBI) datasets")

PROCESSED_DIR = "data/processed"

@st.cache_data
def load_csv(filename):
    path = os.path.join(PROCESSED_DIR, filename)
    return pd.read_csv(path) if os.path.exists(path) else None

df_map = load_csv("map_data_combined.csv")
df_ts = load_csv("green_bonds_timeseries.csv")
df_sector = load_csv("cbi_by_sector.csv")
df_overlap = load_csv("cfbl_green_bond_overlap.csv")

def find_col(df, candidates):
    if df is None:
        return None
    lower_map = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in lower_map:
            return lower_map[cand.lower()]
    for c in df.columns:
        for cand in candidates:
            if cand.lower() in c.lower():
                return c
    return None

tab1, tab2, tab3, tab4 = st.tabs([
    "🌍 Global Map",
    "📈 Issuance Over Time",
    "🏭 Sectors & Carbon Overlap",
    "📂 Processed Datasets"
])

# --- TAB 1: GLOBAL CHOROPLETH MAP ---
with tab1:
    if df_map is not None:
        iso_col = find_col(df_map, ["iso3", "iso_a3", "iso", "country_code", "iso2"])
        country_col = find_col(df_map, ["country", "country_name", "economy", "name"])
        num_cols = df_map.select_dtypes(include="number").columns.tolist()

        if iso_col and num_cols:
            metric_col = st.selectbox("Select metric to map across countries:", num_cols, index=0)
            loc_mode = "ISO-3" if df_map[iso_col].astype(str).str.len().median() == 3 else "country names"
            locations = df_map[iso_col] if loc_mode == "ISO-3" else (df_map[country_col] if country_col else df_map[iso_col])

            c1, c2, c3 = st.columns(3)
            c1.metric("Countries in Dataset", f"{len(df_map):,}")
            c2.metric(f"Total ({metric_col})", f"{df_map[metric_col].sum():,.2f}")
            if country_col:
                top_row = df_map.sort_values(metric_col, ascending=False).iloc[0]
                c3.metric("Highest Country", f"{top_row[country_col]}")

            fig_map = px.choropleth(
                df_map,
                locations=locations,
                locationmode=loc_mode,
                color=metric_col,
                hover_name=country_col if country_col else iso_col,
                color_continuous_scale="Emrld",
                title=f"Global Distribution: {metric_col}"
            )
            fig_map.update_layout(margin=dict(l=0, r=0, t=40, b=0), height=520)
            st.plotly_chart(fig_map, use_container_width=True)
        else:
            st.dataframe(df_map, use_container_width=True)
    else:
        st.warning("Could not find `data/processed/map_data_combined.csv`.")

# --- TAB 2: TIME SERIES ---
with tab2:
    if df_ts is not None:
        year_col = find_col(df_ts, ["year", "date", "period", "time"])
        val_cols = [c for c in df_ts.select_dtypes(include="number").columns if c != year_col]
        country_col = find_col(df_ts, ["country", "country_name", "economy", "region"])

        if year_col and val_cols:
            y_metric = st.selectbox("Select time-series metric:", val_cols, index=0)
            if country_col:
                top_countries = (
                    df_ts.groupby(country_col)[y_metric].sum()
                    .sort_values(ascending=False).head(8).index.tolist()
                )
                selected = st.multiselect(
                    "Filter countries:",
                    options=sorted(df_ts[country_col].dropna().unique()),
                    default=top_countries
                )
                ts_plot = df_ts[df_ts[country_col].isin(selected)]
                fig_ts = px.line(
                    ts_plot, x=year_col, y=y_metric, color=country_col, markers=True,
                    title=f"{y_metric} Over Time by Country"
                )
            else:
                fig_ts = px.bar(df_ts, x=year_col, y=y_metric, title=f"{y_metric} Over Time")
            st.plotly_chart(fig_ts, use_container_width=True)
        else:
            st.dataframe(df_ts, use_container_width=True)

# --- TAB 3: SECTORS & CARBON FOOTPRINT OVERLAP ---
with tab3:
    col_left, col_right = st.columns(2)
    with col_left:
        st.subheader("CBI Certified Bonds by Sector")
        if df_sector is not None:
            sec_col = find_col(df_sector, ["sector", "use_of_proceeds", "category"])
            sec_nums = df_sector.select_dtypes(include="number").columns.tolist()
            if sec_col and sec_nums:
                fig_sec = px.bar(
                    df_sector.sort_values(sec_nums[0], ascending=True),
                    x=sec_nums[0], y=sec_col, orientation="h",
                    color=sec_nums[0], color_continuous_scale="Emrld"
                )
                st.plotly_chart(fig_sec, use_container_width=True)
            else:
                st.dataframe(df_sector, use_container_width=True)

    with col_right:
        st.subheader("Bank Loan Carbon Footprint vs. Green Bonds")
        if df_overlap is not None:
            ov_nums = df_overlap.select_dtypes(include="number").columns.tolist()
            ov_country = find_col(df_overlap, ["country", "country_name", "iso3", "iso2"])
            if len(ov_nums) >= 2:
                fig_ov = px.scatter(
                    df_overlap,
                    x=ov_nums[0], y=ov_nums[1],
                    hover_name=ov_country if ov_country else None,
                    size=ov_nums[0] if (df_overlap[ov_nums[0]] > 0).all() else None,
                    color_discrete_sequence=["#10b981"]
                )
                st.plotly_chart(fig_ov, use_container_width=True)
            else:
                st.dataframe(df_overlap, use_container_width=True)

# --- TAB 4: EXPLORE ALL PROCESSED CSVs ---
with tab4:
    if os.path.isdir(PROCESSED_DIR):
        processed_files = sorted([f for f in os.listdir(PROCESSED_DIR) if f.endswith(".csv")])
        chosen = st.selectbox("Inspect any processed dataset:", processed_files)
        df_inspect = load_csv(chosen)
        st.caption(f"{len(df_inspect):,} rows × {len(df_inspect.columns)} columns")
        st.dataframe(df_inspect, use_container_width=True)
