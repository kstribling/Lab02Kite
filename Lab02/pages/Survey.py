import streamlit as st
import pandas as pd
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

st.markdown(
    """
    <style>
    /* Light purple polka dot background */
    .stApp {
        background-color: #f8f8ff; /* soft background color */
        background-image: radial-gradient(#d8bfd8 10%, transparent 10%);
        background-size: 30px 30px; /* size of each dot */
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.set_page_config(page_title="Survey", page_icon="📝")

st.title("Data Collection Survey 📝")
st.write("Please fill out the form below to add your data to the dataset.")

with st.form("survey_form"):
    category_input = st.text_input("Enter a category:")
    value_input = st.text_input("Enter a corresponding value:")

    submitted = st.form_submit_button("Submit Data")

    if submitted:
        if category_input and value_input:
            new_row = f"{category_input},{value_input}\n"
            # Create the file if it doesn't exist
            file_exists = os.path.exists("data.csv")

            with open("data.csv", "a") as f:
                # Write header if file is empty
                if not file_exists or os.path.getsize("data.csv") == 0:
                    f.write("Category,Value\n")
                f.write(new_row)

            st.success("✅ Your data has been submitted!")
            st.write(f"You entered: **Category:** {category_input}, **Value:** {value_input}")
        else:
            st.warning("⚠️ Please fill out both fields before submitting.")

st.divider()
st.header("Current Data in CSV")

if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    try:
        current_data_df = pd.read_csv("data.csv")
        st.dataframe(current_data_df)
    except Exception as e:
        st.error(f"Error reading CSV file: {e}")
        st.warning("Try submitting new data to recreate the file.")
else:
    st.warning("The 'data.csv' file is empty or does not exist yet.")

