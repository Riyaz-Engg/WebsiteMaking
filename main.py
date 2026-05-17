import streamlit as st
from components.navbar import navbar


st.set_page_config(
    page_title="Magic Horizons",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()

st.switch_page("pages/home.py")

st.markdown("""
<p class="note">
No credit card required.
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class="reviews">
Excellent ⭐⭐⭐⭐⭐ 67,075 reviews on Trustpilot
</div>
""", unsafe_allow_html=True)







