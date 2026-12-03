import io
import pandas as pd
import streamlit as st
from sensor_simulation import SOURCES, generate_dataset, generate_reading

st.set_page_config(page_title="AQUASENTINEL", page_icon="💧", layout="wide")
st.title("💧 AQUASENTINEL")
st.subheader("Smart Groundwater Quality Monitoring System")
st.caption("Interactive demonstration using simulated readings, not live sensor data.")

if "readings" not in st.session_state:
    st.session_state.readings = generate_dataset(10)

def dataframe():
    df = pd.DataFrame(st.session_state.readings)
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date")

def status(row):
    if not 6.5 <= row["ph"] <= 8.5 or row["tds"] > 500 or row["turbidity"] > 5:
        return "Needs attention"
    return "Within demo limits"

with st.sidebar:
    st.header("Controls")
    source = st.selectbox("Select water source", ["All sources"] + list(SOURCES))
    if st.button("Generate new simulated readings", use_container_width=True):
        for sid in SOURCES:
            st.session_state.readings.append(generate_reading(sid))
        st.success("New readings generated.")
    if st.button("Reset demonstration data", use_container_width=True):
        st.session_state.readings = generate_dataset(10)
        st.success("Data reset.")

df = dataframe()
view = df if source == "All sources" else df[df["source_id"] == source]
latest = view.groupby("source_id", as_index=False).tail(1).copy()
latest["status"] = latest.apply(status, axis=1)

st.info("These values are randomly simulated for demonstration. No physical sensors are connected.")
a, b, c, d = st.columns(4)
a.metric("Sources displayed", latest["source_id"].nunique())
b.metric("Average pH", f'{latest["ph"].mean():.2f}' if not latest.empty else "—")
c.metric("Average TDS", f'{latest["tds"].mean():.0f} ppm' if not latest.empty else "—")
d.metric("Average turbidity", f'{latest["turbidity"].mean():.2f} NTU' if not latest.empty else "—")

st.subheader("Latest reading by source")
st.dataframe(latest[["source_id", "date", "ph", "tds", "turbidity", "temperature", "status"]],
             use_container_width=True, hide_index=True)

st.subheader("Water parameter trends")
parameter = st.selectbox("Choose parameter", ["ph", "tds", "turbidity", "temperature"],
    format_func=lambda x: {"ph":"pH", "tds":"TDS (ppm)", "turbidity":"Turbidity (NTU)", "temperature":"Temperature (°C)"}[x])
if not view.empty:
    chart = view.pivot_table(index="date", columns="source_id", values=parameter, aggfunc="mean")
    st.line_chart(chart, use_container_width=True)

st.subheader("All simulated readings")
st.dataframe(view.sort_values("date", ascending=False), use_container_width=True, hide_index=True)
csv_data = view.to_csv(index=False).encode("utf-8")
st.download_button("Download readings as CSV", csv_data, "aquasentinel_readings.csv", "text/csv")

with st.expander("Parameter explanations"):
    st.markdown("""
    - **pH:** acidity or alkalinity of water.
    - **TDS:** estimated dissolved substances, shown in ppm.
    - **Turbidity:** cloudiness of water, shown in NTU.
    - **Temperature:** water temperature in °C.

    The displayed status uses simple demonstration thresholds. It is not a laboratory test
    or a certification that water is safe to drink.
    """)
st.caption("AQUASENTINEL college mini-project | Streamlit dashboard")
