import streamlit as st

# Page configuration
st.set_page_config(page_title="Animated Gradient Boxes", layout="wide")

# CSS for animated gradient boxes with hover effect
st.markdown(
    """
    <style>
    /* Hide header/footer */
    header, footer {visibility: hidden;}

    /* Main page background (optional, subtle) */
    .stApp {
        background-color: #f5f5f5;
        min-height: 100vh;
        padding: 2rem;
    }

    /* Gradient boxes */
    .gradient-box {
        background: linear-gradient(-45deg, #a8edea, #fed6e3, #a8edea, #fed6e3);
        background-size: 400% 400%;
        animation: gradientAnimation 10s ease infinite;
        border: 2px solid black;
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    /* Hover effect */
    .gradient-box:hover {
        transform: scale(1.03);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }

    /* Gradient animation */
    @keyframes gradientAnimation {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    /* Box content styling */
    .box-title {
        font-size: 24px;
        font-weight: bold;
        color: #000;
        margin-bottom: 10px;
    }
    .box-text {
        font-size: 16px;
        color: #000;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Function to render a box
def render_box(title, text):
    st.markdown(f"""
        <div class="gradient-box">
            <div class="box-title">{title}</div>
            <div class="box-text">{text}</div>
        </div>
    """, unsafe_allow_html=True)

# Example boxes
render_box("Box 1", "Yeh first animated gradient box hai.")
render_box("Box 2", "Yeh doosra box, hover effect ke saath.")
render_box("Box 3", "Aur yeh teesra box, stylish borders aur animation ke saath.")
