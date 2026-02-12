import streamlit as st

# Page configuration
st.set_page_config(page_title="Animated Pastel Gradient Left", layout="wide")

# CSS for hiding header/footer, background animation, left-aligned content
st.markdown(
    """
    <style>
    /* Hide Streamlit header and footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}

    /* Animated pastel gradient background for the app */
    .stApp {
        background: linear-gradient(-45deg, #a8edea, #fed6e3, #a8edea, #fed6e3);
        background-size: 400% 400%;
        animation: gradientAnimation 15s ease infinite;
        min-height: 100vh; /* full screen height */
    }

    @keyframes gradientAnimation {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    /* Keep content left-aligned */
    .css-18e3th9 {  /* Streamlit main content container */
        display: block;
        text-align: left;
    }

    /* Optional: style buttons */
    .stButton>button {
        background-color: #ffd6f0;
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

# Streamlit content (left-aligned)
st.title("Animated Pastel Gradient Background")
st.write("Header aur footer hidden, content left-aligned, aur background animate ho raha hai!")
st.button("Click Me")
