import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Green Bond Tracker", layout="wide")
st.title("Global Green Bond Issuance & Carbon Footprint Tracker")
st.caption("Interactive geospatial tracker across 114 countries")

# Replace with the ArcGIS map link from the repository's README
ARCGIS_MAP_URL = "https://www.arcgis.com/apps/..."
components.iframe(ARCGIS_MAP_URL, height=650, scrolling=True)
