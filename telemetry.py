import requests
import pandas as pd
import streamlit as st
import plotly.express as px
from fastf1.ergast import Ergast


@st.cache_data(ttl=86400, show_spinner=False)
def fetch_data(endpoint, params):
    response = requests.get(
        f"https://api.openf1.org/v1/{endpoint}",
        params=params,
        timeout=15
    )
    response.raise_for_status()
    return pd.DataFrame(response.json())


def show_telemetry(year, race, driver):

    st.subheader("Car Telemetry Analysis")

    if year < 2023:
        st.info("Telemetry is available from 2023 onwards.")
        return

    try:
        schedule = Ergast().get_race_schedule(
            season=year,
            round=race
        )

        race_date = pd.Timestamp(
            schedule.iloc[0]["raceDate"]
        )

        sessions = fetch_data("sessions", {
            "year": year,
            "session_name": "Qualifying"
        })

        dates = pd.to_datetime(
            sessions["date_start"], utc=True
        ).dt.date

        session = sessions[
            dates == (race_date - pd.Timedelta(days=1)).date()
        ].iloc[0]

        session_key = int(session["session_key"])

        drivers = fetch_data("drivers", {
            "session_key": session_key,
            "name_acronym": driver
        })

        driver_number = int(
            drivers.iloc[0]["driver_number"]
        )

        laps = fetch_data("laps", {
            "session_key": session_key,
            "driver_number": driver_number
        })

        laps = laps.dropna(
            subset=["lap_duration", "date_start"]
        )

        fastest = laps.sort_values(
            "lap_duration"
        ).iloc[0]

        start = pd.Timestamp(fastest["date_start"])
        end = start + pd.Timedelta(
            seconds=float(fastest["lap_duration"])
        )

        params = {
            "session_key": session_key,
            "driver_number": driver_number,
            "date>": start.isoformat(),
            "date<": end.isoformat()
        }

        data = fetch_data("car_data", params)

        if data.empty:
            st.info("No telemetry data available.")
            return

        data["date"] = pd.to_datetime(
            data["date"], utc=True
        )

        data = data.sort_values("date")

        data["Seconds"] = (
            data["date"] - start
        ).dt.total_seconds()

        st.plotly_chart(px.line(
            data,
            x="Seconds",
            y="speed",
            title=f"{driver} - Speed Analysis",
            template="plotly_dark"
        ))

        st.plotly_chart(px.line(
            data,
            x="Seconds",
            y="throttle",
            title="Throttle Analysis",
            template="plotly_dark"
        ))

        location = fetch_data("location", params)

        if not location.empty:
            fig = px.scatter(
                location,
                x="x",
                y="y",
                title="Racing Circuit Map",
                template="plotly_dark"
            )

            fig.update_yaxes(
                scaleanchor="x",
                scaleratio=1
            )

            st.plotly_chart(fig)

    except Exception as e:
        st.warning(f"Telemetry unavailable: {e}")