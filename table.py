import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="Transparent Table with Borders Full Width", layout="wide")

# CSS for background animation, hiding header/footer, transparent table with black borders, full width
st.markdown(
    """
    <style>
    /* Hide Streamlit header and footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}

    /* Animated pastel gradient background */
    .stApp {
        background: linear-gradient(-45deg, #a8edea, #fed6e3, #a8edea, #fed6e3);
        background-size: 400% 400%;
        animation: gradientAnimation 15s ease infinite;
        min-height: 100vh;
    }

    @keyframes gradientAnimation {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    /* Transparent table with black borders, full width */
    .stDataFrame, .stTable {
        background-color: rgba(255, 255, 255, 0) !important;  /* fully transparent */
        color: #000; /* text color */
    }

    .stDataFrame table, .stTable table {
        border-collapse: collapse;
        width: 100% !important;  /* full width */
    }

    /* Table cells borders */
    .stDataFrame table th,
    .stDataFrame table td,
    .stTable table th,
    .stTable table td {
        border: 2px solid black !important;
        padding: 8px; /* thoda padding for better readability */
        text-align: left;
    }

    /* Optional: transparent buttons */
    .stButton>button {
        background-color: rgba(255, 214, 240, 0.7);
        color: #000;
        border-radius: 10px;
        border: none;
        padding: 0.6em 1.2em;
        font-size: 16px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sample data
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Score": [85, 92, 78, 88, 95],
    "Grade": ["A", "A+", "B+", "A", "A+"]
}

df = pd.DataFrame(data)

# Display table
st.table(df)

st.write("Animated pastel gradient background ke upar transparent table with solid black borders aur full width!")
