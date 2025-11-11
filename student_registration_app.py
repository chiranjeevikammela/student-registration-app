import streamlit as st
import os

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="Greenfield School", page_icon="🎓", layout="wide")

# ------------------ HEADER ------------------
st.markdown(
    """
    <style>
    .header {
        background-color: #1a73e8;
        color: white;
        padding: 15px;
        text-align: center;
        font-size: 28px;
        font-weight: bold;
        border-radius: 5px;
    }
    .scroll-container {
        display: flex;
        overflow-x: auto;
        gap: 10px;
        padding: 15px;
        scroll-behavior: smooth;
    }
    .scroll-container img {
        height: 200px;
        border-radius: 10px;
        transition: transform 0.3s;
    }
    .scroll-container img:hover {
        transform: scale(1.05);
    }
    .card {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    footer {
        background-color: #111827;
        color: #cbd5e1;
        text-align: center;
        padding: 20px;
        margin-top: 30px;
        border-radius: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------ PAGE CONTENT ------------------
st.markdown("<div class='header'>🏫 Greenfield School</div>", unsafe_allow_html=True)

st.markdown("### 📚 Welcome to Greenfield School")
st.write(
    "Providing quality education and nurturing young minds for a brighter future. "
    "Our mission is to help students excel academically and personally in a joyful learning environment."
)

# ------------------ IMAGE SCROLLER ------------------
st.markdown("## 🖼️ School Gallery")

# Fetch all image paths
image_folder = "images"
if not os.path.exists(image_folder):
    st.warning("⚠️ No 'images' folder found. Please create one and add your school photos.")
else:
    image_files = [f for f in os.listdir(image_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if image_files:
        html = "<div class='scroll-container'>"
        for img in image_files:
            html += f"<img src='images/{img}' alt='{img}'>"
        html += "</div>"
        st.markdown(html, unsafe_allow_html=True)
    else:
        st.info("No images found in the folder.")

# ------------------ ABOUT SECTION ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("### 🎯 About Us")
st.write(
    "Greenfield School is known for its holistic approach to education, modern teaching methods, and vibrant campus life. "
    "We offer a diverse range of academic and extracurricular programs designed to develop leadership and creativity."
)
st.markdown("</div>", unsafe_allow_html=True)

# ------------------ CONTACT SECTION ------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("### 📞 Contact Us")
st.write("📍 Greenfield Road, Hyderabad, Telangana, India")
st.write("📧 info@greenfieldschool.edu")
st.write("📞 +91 90000 00000")
st.markdown("</div>", unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown("<footer>© 2025 Greenfield School. All Rights Reserved.</footer>", unsafe_allow_html=True)
