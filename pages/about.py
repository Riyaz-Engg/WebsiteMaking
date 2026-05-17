import streamlit as st

from components.navbar import navbar

st.set_page_config(layout="wide")

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()
# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="About Page",
    layout="wide"
)

# =========================
# CSS
# =========================

# st.markdown("""
# <style>

# .stApp{
#     background-color:#050816;
# }

# h1,h2,h3,p{
#     color:white;
# }

# .feature-box{
#     background:#111827;
#     padding:25px;
#     border-radius:20px;
#     text-align:center;
#     border:1px solid rgba(255,255,255,0.08);
#     min-height:230px;
# }

# .team-box{
#     background:#111827;
#     padding:25px;
#     border-radius:20px;
#     text-align:center;
#     border:1px solid rgba(255,255,255,0.08);
# }

# div.stButton > button{
#     background:#6d4aff;
#     color:white;
#     border:none;
#     border-radius:40px;
#     padding:14px 35px;
#     font-size:20px;
#     font-weight:bold;
# }

# div.stButton > button:hover{
#     background:#7c5cff;
#     color:white;
# }

# </style>
# """, unsafe_allow_html=True)

# =========================
# HERO SECTION
# =========================

st.title("About Our Platform")

st.write(
    "Build modern websites and AI applications faster than ever before."
)

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# STORY SECTION
# =========================

st.header("Our Story")

st.write(
    """
    Our platform helps creators, startups, and developers 
    build websites and AI-powered applications easily.

    We focus on modern design, simple development, 
    and fast performance so anyone can turn ideas into reality.
    """
)

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# FEATURES SECTION
# =========================

st.header("What We Offer")

col1, col2, col3 = st.columns(3)

with col1:

    # st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.image("https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg")

    st.subheader("🚀 Fast Development")

    st.write(
        "Build websites and apps quickly using AI-powered tools."
    )

    st.markdown('</div>', unsafe_allow_html=True)

with col2:

    # st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.image("https://images.pexels.com/photos/34804017/pexels-photo-34804017.jpeg")

    st.subheader("🎨 Modern Design")

    st.write(
        "Create responsive and beautiful interfaces easily."
    )

    st.markdown('</div>', unsafe_allow_html=True)

with col3:

    # st.markdown('<div class="feature-box">', unsafe_allow_html=True)
    st.image("https://images.pexels.com/photos/16380905/pexels-photo-16380905.jpeg")

    st.subheader("🤖 AI Integration")

    st.write(
        "Add smart AI features into your projects effortlessly."
    )

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# TEAM SECTION
# =========================

st.header("Meet Our Team")


team1, team2, team3 = st.columns(3)

with team1:

    st.markdown('<div class="team-box">', unsafe_allow_html=True)

    st.image(
        "https://randomuser.me/api/portraits/men/11.jpg",
        width=120
    )

    st.subheader("Avinash Mishra")

    st.write("Founder & CEO")

    st.markdown('</div>', unsafe_allow_html=True)

with team2:

    st.markdown('<div class="team-box">', unsafe_allow_html=True)

    st.image(
        "https://randomuser.me/api/portraits/men/12.jpg",
        width=120
    )

    st.subheader("Naveen Patel")

    st.write("UI/UX Designer")

    st.markdown('</div>', unsafe_allow_html=True)

with team3:

    st.markdown('<div class="team-box">', unsafe_allow_html=True)

    st.image(
        "https://randomuser.me/api/portraits/men/13.jpg",
        width=120
    )

    st.subheader("David Miller")

    st.write("AI Engineer")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# =========================
# CTA SECTION
# =========================

st.title("Ready to Build Something Amazing?")

st.write(
    "Join thousands of creators already using our platform."
)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([2,2,1])

with col2:

    if st.button("Get Started"):
        st.switch_page("pages/started.py")
        