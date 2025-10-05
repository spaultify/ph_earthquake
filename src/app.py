import streamlit as st
import pydeck as pdk
from main import fetch_data
from datetime import datetime
import pandas as pd

st.write("Hello world")


df = fetch_data()

# Format dates for better display
df["formatted_time"] = pd.to_datetime(df["time"]).dt.strftime("%a, %b %d, %Y")
df["formatted_updated"] = pd.to_datetime(df["updated"]).dt.strftime("%a, %b %d, %Y")

# st.map(df, latitude="latitude", longitude="longitude")
st.write(df[["latitude", "longitude"]])

# Add debug information
st.write("Number of points:", len(df))
st.write(
    "Coordinate range:",
    f"Latitude: [{df['latitude'].min():.4f}, {df['latitude'].max():.4f}]",
    f"Longitude: [{df['longitude'].min():.4f}, {df['longitude'].max():.4f}]",
)

st.pydeck_chart(
    pdk.Deck(
        initial_view_state=pdk.ViewState(
            latitude=12.23430535651166,
            longitude=122.66026186605528,
            zoom=5,
            pitch=0,
            bearing=0,
        ),
        layers=[
            pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position=["longitude", "latitude"],
                pickable=True,
                opacity=0.8,
                stroked=True,
                filled=True,
                radius_min_pixels=4,
                radius_max_pixels=100,
                get_fill_color=[255, 0, 0, 200],  # Brighter red color
                get_line_color=[0, 0, 0],
            )
        ],
        tooltip={
            "html": "<b>Earthquake Details:</b><br/>"
            "<b>Place:</b> {place}<br/>"
            "<b>Time:</b> {formatted_time}<br/>"
            "<b>Magnitude:</b> {mag} {magType}<br/>"
            "<b>Depth:</b> {depth} km<br/>"
            "<b>Last Updated:</b> {formatted_updated}",
        },
    )
)

st.write(df)
