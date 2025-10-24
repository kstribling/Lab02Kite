
import streamlit as st
import pandas as pd
import altair as alt
import os

st.markdown(
    """
    <style>
        html, body, [class*="css"]  {
            color: black !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

#Background
st.markdown(
    """
    <style>
    /* Striped background for the whole page */
    .stApp {
        background: repeating-linear-gradient(
            45deg,          /* angle of the stripes */
            #add8e6,        /* light blue stripe */
            #add8e6 20px,   /* stripe thickness */
            #ffffff 20px,   /* white stripe starts */
            #ffffff 40px    /* white stripe thickness */
        );
    }
    </style>
    """,
    unsafe_allow_html=True
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")

# DATA LOADING
st.divider()
st.header("Load Data")

# Load CSV
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    csv_data = pd.read_csv("data.csv")
    st.success("✅ CSV data loaded successfully!")
else:
    csv_data = pd.DataFrame(columns=["Category", "Value"])
    st.warning("⚠️ CSV file missing or empty.")

# JSON data directly from Python dictionary (no file needed)
json_data = {
    "chart_title": "Average Minutes Spent Exercising per Activity",
    "data_points": [
        {"label": "Running", "value": 40},
        {"label": "Yoga", "value": 30},
        {"label": "Swimming", "value": 25},
        {"label": "Football", "value": 15},
        {"label": "Hiking", "value": 30},
        {"label": "Surfing", "value": 28}
    ]
}
st.success("✅ JSON data loaded successfully from Python dict!")

# Convert JSON dict to DataFrame
json_df = pd.DataFrame(json_data.get("data_points", []))

# GRAPH CREATION
st.divider()
st.header("Graphs")

# --- GRAPH 1: STATIC GRAPH ---
st.subheader("Graph 1: Static — CSV Data Overview")
st.write("This static bar chart shows category values from the CSV file.")

if not csv_data.empty:
    st.bar_chart(csv_data.set_index("Category")["Value"])
else:
    st.info("No CSV data to display for this graph.")

# --- GRAPH 2: DYNAMIC GRAPH ---
st.subheader("Graph 2: Dynamic — Adjustable Line Chart")
st.write("Use the slider to select how many data rows to display. #NEW")

if not csv_data.empty:
    # Initialize session state for num_rows if it doesn't exist
    if "num_rows" not in st.session_state:
        st.session_state.num_rows = min(5, len(csv_data))  # default value

    # Use session state for the slider
    st.session_state.num_rows = st.slider(
        "Number of rows to show", 1, len(csv_data), st.session_state.num_rows
    )

    subset_csv = csv_data.head(st.session_state.num_rows)

    line_chart = alt.Chart(subset_csv).mark_line(point=True).encode(
        x="Category",
        y="Value"
    )
    st.altair_chart(line_chart, use_container_width=True)
else:
    st.info("No CSV data available for the dynamic chart.")

# --- GRAPH 3: DYNAMIC GRAPH (JSON Data) ---
st.subheader("Graph 3: Dynamic — JSON Data Chart")
st.write("You can edit the chart title and values below to update the graph dynamically.")

# Initialize session state for JSON data if it doesn't exist
if "json_data" not in st.session_state:
    st.session_state.json_data = json_data  # load from file initially

# Chart title
new_title = st.text_input("Chart Title:", st.session_state.json_data.get("chart_title", "JSON Chart"))
st.session_state.json_data["chart_title"] = new_title

# Editable JSON data points
st.write("Edit data points:")
for i, dp in enumerate(st.session_state.json_data.get("data_points", [])):
    col1, col2 = st.columns(2)
    new_label = col1.text_input(f"Label {i+1}", dp["label"], key=f"label_{i}")
    new_value = col2.number_input(f"Value {i+1}", min_value=0, value=dp["value"], key=f"value_{i}")
    st.session_state.json_data["data_points"][i]["label"] = new_label
    st.session_state.json_data["data_points"][i]["value"] = new_value

# Optional: Add a new data point
if st.button("Add new data point"):
    st.session_state.json_data["data_points"].append({"label": "New", "value": 0})

# Convert to DataFrame
json_df = pd.DataFrame(st.session_state.json_data.get("data_points", []))

# Plot chart
if not json_df.empty:
    json_chart = alt.Chart(json_df).mark_bar().encode(
        x="label",
        y="value"
    ).properties(title=st.session_state.json_data["chart_title"])
    st.altair_chart(json_chart, use_container_width=True)
else:
    st.info("No JSON data available for this graph.")
