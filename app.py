import streamlit as st
from fastf1.ergast import Ergast
import plotly.express as px
import pandas as pd
from telemetry import show_telemetry
st.set_page_config(
    page_title="F1 RaceVision",
    page_icon="🏎️",
    layout="wide"
)
st.markdown("""
<style>

[data-testid="stMetric"] {
    background-color: #1F1F25;
    border-top: 4px solid #E10600;
    padding: 20px;
    border-radius: 12px;
}

h1 {
    color: #E10600 !important;
}

h2, h3 {
    color: #FFFFFF !important;
}

.stButton > button {
    background-color: #E10600;
    color: white;
    border-radius: 8px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

st.title("🏎️ F1 RaceVision")
st.subheader("Formula 1 Race Analytics Dashboard")

ergast = Ergast()

@st.cache_data
def load_schedule(year):
    return ergast.get_race_schedule(season=year)

@st.cache_data
def load_results(year, round_number):
    response = ergast.get_race_results(
        season=year,
        round=round_number
    )

    if not response.content:
        raise ValueError("No race results available.")

    return response.content[0]

st.sidebar.title("Race Selection")

year = st.sidebar.selectbox(
    "Select Season",
    [2025, 2024, 2023, 2022, 2021, 2020]
)

try:
    schedule = load_schedule(year)

    race = st.sidebar.selectbox(
        "Select Grand Prix",
        schedule["raceName"].tolist()
    )

    round_number = int(
        schedule.loc[
            schedule["raceName"] == race,
            "round"
        ].iloc[0]
    )

    st.header(f"{year} {race}")
    enable_telemetry = st.sidebar.checkbox(
        "Enable Car Telemetry",
        value=False
    )
    if st.sidebar.button("Load Race Data"):
        with st.spinner("Fetching race results..."):
            results = load_results(year, round_number)

            results["Driver"] = (
                results["givenName"] + " " +
                results["familyName"]
            )

            winner = results.loc[
                results["position"] == 1
            ].iloc[0]

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Race Winner", winner["Driver"])
            col2.metric("Winning Team", winner["constructorName"])
            col3.metric("Total Drivers", len(results))
            col4.metric("Winner's Points", winner["points"])
            st.subheader("🏆 Race Results")

            st.dataframe(
                results[[
                    "position",
                    "Driver",
                    "constructorName",
                    "grid",
                    "points",
                    "status"
                ]],
                hide_index=True
            )

            st.success("Race data loaded successfully!")
            st.subheader("Driver Points Comparison")
            fig = px.bar(
                results,
                x="Driver",
                y="points",
                color="constructorName",
                title="Points Scored by Each Driver",
                template="plotly_dark"
            )

            st.plotly_chart(fig)
            st.subheader("Starting Grid vs Finishing Position")

            fig2 = px.bar(
                results,
                x="Driver",
                y=["grid", "position"],
                barmode="group",
                title="Starting Grid vs Race Finish",
                template="plotly_dark"
            )

            st.plotly_chart(fig2)
            st.subheader("Team Performance Analysis")

            team_points = results.groupby(
                "constructorName"
            )["points"].sum().reset_index()

            team_points = team_points.sort_values(
                "points", ascending=False
            )

            fig3 = px.bar(
                team_points,
                x="constructorName",
                y="points",
                color="constructorName",
                title="Total Points by Team",
                template="plotly_dark"
            )

            st.plotly_chart(fig3)
            st.subheader("Fastest Lap Analysis")

            if "fastestLapTime" in results.columns:
                lap_data = results.copy()

                lap_data["LapSeconds"] = pd.to_timedelta(
                    lap_data["fastestLapTime"],
                    errors="coerce"
                ).dt.total_seconds()

                lap_data = lap_data.dropna(
                    subset=["LapSeconds"]
                )

                lap_data = lap_data.sort_values("LapSeconds")

                if not lap_data.empty:
                    fig4 = px.bar(
                        lap_data,
                        x="Driver",
                        y="LapSeconds",
                        color="constructorName",
                        title="Fastest Lap by Driver",
                        template="plotly_dark"
                    )

                    st.plotly_chart(fig4)
                else:
                    st.info("No lap times available.")
            else:
                st.info("Fastest lap data unavailable.")

            st.subheader("Lap-by-Lap Performance")
            try:
                all_laps = []

                for _, driver in results.head(3).iterrows():
                    response = ergast.get_lap_times(
                        season=year,
                        round=round_number,
                        driver=driver["driverId"],
                        limit=100
                    )

                    for lap in response.content:
                        lap = lap.copy()
                        lap["Driver"] = driver["Driver"]
                        all_laps.append(lap)

                if all_laps:
                    laps = pd.concat(
                        all_laps, ignore_index=True
                    )

                    laps["LapSeconds"] = pd.to_timedelta(
                        laps["time"],
                        errors="coerce"
                    ).dt.total_seconds()

                    laps = laps.dropna(
                        subset=["LapSeconds"]
                    )

                    laps = laps.sort_values("number")

                    fig5 = px.line(
                        laps,
                        x="number",
                        y="LapSeconds",
                        color="Driver",
                        title="Lap Time Comparison",
                        markers=True,
                        template="plotly_dark"
                    )

                    st.plotly_chart(fig5)
                else:
                    st.info("Lap timing data unavailable.")

            except Exception as lap_error:
                st.warning(f"Lap analysis unavailable: {lap_error}")
            if enable_telemetry:
                with st.spinner("Loading car telemetry..."):
                    show_telemetry(
                    year,
                    round_number,
                    winner["driverCode"]
                )
except Exception as e:
    st.error(f"Unable to fetch data: {e}")