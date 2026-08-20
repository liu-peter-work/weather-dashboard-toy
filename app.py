"""California Weather Dashboard.

An interactive Streamlit dashboard showing current conditions and forecasts
for California cities, sourced from the free Open-Meteo API.
"""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.locations import CALIFORNIA_LOCATIONS
from src.weather_client import describe_weather_code, fetch_forecast

st.set_page_config(page_title="California Weather Dashboard", page_icon="🌤️", layout="wide")


@st.cache_data(ttl=600, show_spinner=False)
def get_forecast(latitude: float, longitude: float, timezone: str) -> dict:
    return fetch_forecast(latitude, longitude, timezone=timezone)


def render_current_conditions(current: dict) -> None:
    description, emoji = describe_weather_code(current["weather_code"])
    cols = st.columns(5)
    cols[0].metric("Temperature", f"{current['temperature_2m']:.0f}°F")
    cols[1].metric("Feels like", f"{current['apparent_temperature']:.0f}°F")
    cols[2].metric("Humidity", f"{current['relative_humidity_2m']:.0f}%")
    cols[3].metric("Wind", f"{current['wind_speed_10m']:.0f} mph")
    cols[4].metric("Conditions", f"{emoji} {description}")


def render_hourly_chart(hourly: dict) -> None:
    df = pd.DataFrame(
        {
            "time": pd.to_datetime(hourly["time"]),
            "Temperature (°F)": hourly["temperature_2m"],
            "Precipitation chance (%)": hourly["precipitation_probability"],
        }
    ).head(48)
    fig = px.line(
        df,
        x="time",
        y="Temperature (°F)",
        title="48-Hour Temperature Trend",
        markers=True,
    )
    st.plotly_chart(fig, use_container_width=True)


def render_daily_forecast(daily: dict) -> None:
    df = pd.DataFrame(
        {
            "Date": pd.to_datetime(daily["time"]).strftime("%a %m/%d"),
            "High (°F)": daily["temperature_2m_max"],
            "Low (°F)": daily["temperature_2m_min"],
            "Rain chance (%)": daily["precipitation_probability_max"],
        }
    )
    df["Conditions"] = [describe_weather_code(c)[1] for c in daily["weather_code"]]
    st.dataframe(df, use_container_width=True, hide_index=True)


def main() -> None:
    st.title("🌤️ California Weather Dashboard")
    st.caption("Data source: [Open-Meteo](https://open-meteo.com) — free, open, no API key required.")

    city_name = st.sidebar.selectbox("Choose a California city", list(CALIFORNIA_LOCATIONS.keys()))
    location = CALIFORNIA_LOCATIONS[city_name]

    with st.spinner(f"Fetching latest data for {city_name}..."):
        forecast = get_forecast(location.latitude, location.longitude, location.timezone)

    st.subheader(f"Current conditions — {city_name}")
    render_current_conditions(forecast["current"])

    st.map(
        pd.DataFrame([{"lat": location.latitude, "lon": location.longitude}]),
        zoom=6,
    )

    st.subheader("Hourly forecast")
    render_hourly_chart(forecast["hourly"])

    st.subheader("7-day forecast")
    render_daily_forecast(forecast["daily"])


if __name__ == "__main__":
    main()
