# This creates the main landing page for the Streamlit application.
# Contains an introduction to the project and guide users to other pages.

# Import Streamlit
import streamlit as st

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
    /* Yellow Gingham Background */
    .stApp {
        background-color: #ffffff; /* base color */
        background-image: 
            linear-gradient(45deg, #fff9b0 25%, transparent 25%),
            linear-gradient(-45deg, #fff9b0 25%, transparent 25%),
            linear-gradient(45deg, transparent 75%, #fff9b0 75%),
            linear-gradient(-45deg, transparent 75%, #fff9b0 75%);
        background-size: 40px 40px; /* size of each square */
        background-position: 0 0, 0 20px, 20px -20px, -20px 0px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# st.set_page_config() is used to configure the page's appearance in the browser tab.
# It's good practice to set this as the first Streamlit command in your script.
st.set_page_config(
    page_title="Homepage",  # The title that appears in the browser tab
    page_icon="🏠",         # An emoji that appears as the icon in the browser tab
)

# WELCOME PAGE TITLE
st.title("Welcome to the Data Dashboard! 📊")

# INTRODUCTORY TEXT
st.write("""
This application is designed to collect and visualize data.
You can navigate to the different pages using the sidebar on the left.

### How to use this app:
- **Survey Page**: Go here to input new data into our CSV file.
- **Visuals Page**: Go here to see the data visualized in different graphs.

This project is part of CS 1301's Lab 2.
""")

# OPTIONAL: ADD AN IMAGE
# 1. Navigate to the 'images' folder in your Lab02 directory.
# 2. Place your image file (e.g., 'welcome_image.png') inside that folder.
# 3. Uncomment the line below and change the filename to match yours.
#
# st.image("images/welcome_image.png")
