import streamlit as st

# Page configuration
st.set_page_config(page_title="Grid of Gradient Boxes", layout="wide")

# CSS for gradient boxes and grid layout
st.markdown(
    """
    <style>
    /* Hide header/footer */
    header, footer {visibility: hidden;}

    /* Main page background */
    .stApp {
        background-color: #f5f5f5;
        min-height: 100vh;
        padding: 2rem;
    }

    /* Flex container for rows */
    .box-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1rem;
        flex-wrap: wrap; /* Responsive wrapping */
    }

    /* Gradient boxes */
    .gradient-box {
        flex: 1; /* take equal space in row */
        min-width: 200px; /* responsive minimum width */
        background: linear-gradient(-45deg, #a8edea, #fed6e3, #a8edea, #fed6e3);
        background-size: 400% 400%;
        animation: gradientAnimation 10s ease infinite;
        border: 2px solid black;
        border-radius: 15px;
        padding: 2rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        color: #000;
    }

    /* Hover effect */
    .gradient-box:hover {
        transform: scale(1.03);
        box-shadow: 0 10px 20px #F52E70;
    }

    @keyframes gradientAnimation {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    /* Box content */
    .box-title {
        font-size: 20px;
        font-weight: bold;
        margin-bottom: 8px;
    }
    .box-text {
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Function to render a box
def render_box(title, text):
    return f"""
    <div class="gradient-box">
        <div class="box-title">{title}</div>
        <div class="box-text">{text}</div>
    </div>
    """

# First row (4 boxes)
st.markdown(
    f"""
    <div class="box-row">
        {render_box("Box 1", "First box in row 1")}
        {render_box("Box 2", "Second box in row 1")}
        {render_box("Box 3", "Third box in row 1")}
        {render_box("Box 4", "Fourth box in row 1")}
    </div>
    """,
    unsafe_allow_html=True
)

# Second row (2 boxes)
st.markdown(
    f"""
    <div class="box-row">
        {render_box("Box 5", "First box in row 2")}
        {render_box("Box 6", "Second box in row 2")}
    </div>
    """,
    unsafe_allow_html=True
)
