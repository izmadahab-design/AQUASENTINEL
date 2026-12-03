
import pandas as pd
import streamlit as st

from sensor_simulation import SOURCES, generate_dataset, generate_reading


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AQUASENTINEL",
    page_icon="💧",
    layout="wide"
)

st.title("💧 AQUASENTINEL")
st.subheader("Smart Groundwater Quality Monitoring System")
st.caption(
    "Interactive demonstration using simulated readings, not live sensor data."
)


# --------------------------------------------------
# INITIALIZE SESSION DATA
# --------------------------------------------------

if "readings" not in st.session_state:
    st.session_state.readings = generate_dataset(10)


# --------------------------------------------------
# DATAFRAME FUNCTION
# --------------------------------------------------

def dataframe():
    df = pd.DataFrame(st.session_state.readings)
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date")


# --------------------------------------------------
# WATER QUALITY STATUS FUNCTION
# --------------------------------------------------

def status(row):
    if (
        not 6.5 <= row["ph"] <= 8.5
        or row["tds"] > 500
        or row["turbidity"] > 5
    ):
        return "Needs attention"

    return "Within demo limits"


# --------------------------------------------------
# SIDEBAR CONTROLS
# --------------------------------------------------

with st.sidebar:

    st.header("Controls")

    source = st.selectbox(
        "Select water source",
        ["All sources"] + list(SOURCES)
    )

    if st.button(
        "Generate new simulated readings",
        width="stretch"
    ):
        for sid in SOURCES:
            st.session_state.readings.append(
                generate_reading(sid)
            )

        st.success("New readings generated.")

    if st.button(
        "Reset demonstration data",
        width="stretch"
    ):
        st.session_state.readings = generate_dataset(10)
        st.success("Data reset.")


# --------------------------------------------------
# PREPARE DATA
# --------------------------------------------------

df = dataframe()

if source == "All sources":
    view = df.copy()
else:
    view = df[df["source_id"] == source].copy()

latest = (
    view.groupby("source_id", as_index=False)
    .tail(1)
    .copy()
)

latest["status"] = latest.apply(status, axis=1)


# --------------------------------------------------
# INFORMATION MESSAGE
# --------------------------------------------------

st.info(
    "These values are randomly simulated for demonstration. "
    "No physical sensors are connected."
)


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

a, b, c, d = st.columns(4)

a.metric(
    "Sources displayed",
    latest["source_id"].nunique()
)

b.metric(
    "Average pH",
    f'{latest["ph"].mean():.2f}' if not latest.empty else "—"
)

c.metric(
    "Average TDS",
    f'{latest["tds"].mean():.0f} ppm'
    if not latest.empty else "—"
)

d.metric(
    "Average turbidity",
    f'{latest["turbidity"].mean():.2f} NTU'
    if not latest.empty else "—"
)


# --------------------------------------------------
# LATEST WATER QUALITY READINGS
# --------------------------------------------------

st.subheader("Latest reading by source")

st.dataframe(
    latest[
        [
            "source_id",
            "date",
            "ph",
            "tds",
            "turbidity",
            "temperature",
            "status"
        ]
    ],
    width="stretch",
    hide_index=True
)


# --------------------------------------------------
# WATER PARAMETER TRENDS
# --------------------------------------------------

st.subheader("Water parameter trends")

parameter = st.selectbox(
    "Choose parameter",
    ["ph", "tds", "turbidity", "temperature"],
    format_func=lambda x: {
        "ph": "pH",
        "tds": "TDS (ppm)",
        "turbidity": "Turbidity (NTU)",
        "temperature": "Temperature (°C)"
    }[x]
)

if not view.empty:

    chart = view.pivot_table(
        index="date",
        columns="source_id",
        values=parameter,
        aggfunc="mean"
    )

    st.line_chart(
        chart,
        width="stretch"
    )

else:
    st.warning("No readings available for the selected source.")


# --------------------------------------------------
# ALL SIMULATED READINGS
# --------------------------------------------------

st.subheader("All simulated readings")

st.dataframe(
    view.sort_values("date", ascending=False),
    width="stretch",
    hide_index=True
)


# --------------------------------------------------
# DOWNLOAD CSV REPORT
# --------------------------------------------------

csv_data = view.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download readings as CSV",
    data=csv_data,
    file_name="aquasentinel_readings.csv",
    mime="text/csv",
    width="stretch"
)


# --------------------------------------------------
# PARAMETER EXPLANATIONS
# --------------------------------------------------

with st.expander("Parameter explanations"):

    st.markdown("""
    - **pH:** Acidity or alkalinity of water.
    - **TDS:** Estimated dissolved substances, shown in ppm.
    - **Turbidity:** Cloudiness of water, shown in NTU.
    - **Temperature:** Water temperature in °C.

    The displayed status uses simple demonstration thresholds.
    It is not a laboratory test or a certification that water
    is safe to drink.
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.caption(
    "AQUASENTINEL college mini-project | Streamlit dashboard"
)
