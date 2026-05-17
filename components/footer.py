import streamlit as st

st.set_page_config(layout="wide")

# =========================
# CSS
# =========================

st.markdown("""
<style>

.stApp{
    background:#050816;
}

/* Footer */
.footer{
    background:#050816;
    color:white;
    padding:50px;
    margin-top:50px;
    border-top:1px solid rgba(255,255,255,0.2);
}

/* Headings */
.footer-heading{
    font-size:22px;
    font-weight:bold;
    margin-bottom:20px;
    color:white;
}

/* Links */
.footer-link{
    color:#d1d5db;
    margin-bottom:12px;
    font-size:17px;
}

/* Bottom */
.bottom-text{
    margin-top:40px;
    color:#d1d5db;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# TOP TEXT
# =========================

st.markdown("""
<div class="footer">

<div style="font-size:20px; margin-bottom:40px; color:white;">
Hostinger  ›  Horizons
</div>
""", unsafe_allow_html=True)

# =========================
# GRID
# =========================

col1, col2, col3, col4, col5 = st.columns(5)

# =========================
# COLUMN 1
# =========================

with col1:

    st.markdown('<div class="footer-heading">PRODUCT</div>', unsafe_allow_html=True)

    links = [
        "Pricing",
        "Roadmap",
        "Features",
        "No-code platform",
        "1-click launch",
        "Latest LLMs",
        "Third-party integrations",
        "Design from images",
        "Content editing mode",
        "Built-in SEO",
        "Code editing"
    ]

    for item in links:
        st.markdown(f'<div class="footer-link">{item}</div>', unsafe_allow_html=True)

# =========================
# COLUMN 2
# =========================

with col2:

    st.markdown('<div class="footer-heading">RESOURCES</div>', unsafe_allow_html=True)

    links = [
        "Community",
        "Horizons FAQs",
        "Tutorials",
        "Videos",
        "Blog",
        "Knowledge Base"
    ]

    for item in links:
        st.markdown(f'<div class="footer-link">{item}</div>', unsafe_allow_html=True)

# =========================
# COLUMN 3
# =========================

with col3:

    st.markdown('<div class="footer-heading">PARTNERSHIP</div>', unsafe_allow_html=True)

    links = [
        "Referral program",
        "Affiliate program",
        "Partners program"
    ]

    for item in links:
        st.markdown(f'<div class="footer-link">{item}</div>', unsafe_allow_html=True)

# =========================
# COLUMN 4
# =========================

with col4:

    st.markdown('<div class="footer-heading">MORE FROM Magic|Website</div>', unsafe_allow_html=True)

    links = [
        "Web hosting",
        "WordPress Hosting",
        "Hosting for WooCommerce",
        "Cloud hosting",
        "VPS hosting",
        "Hosting for agencies",
        "Domains",
        "Domain transfer",
        "Email marketing",
        "Business email",
        "Sitemap"
    ]

    for item in links:
        st.markdown(f'<div class="footer-link">{item}</div>', unsafe_allow_html=True)

# =========================
# COLUMN 5
# =========================

with col5:

    st.markdown('<div class="footer-heading">COMPANY</div>', unsafe_allow_html=True)

    links = [
        "About Hostinger",
        "Our technology",
        "Contact us"
    ]

    for item in links:
        st.markdown(f'<div class="footer-link">{item}</div>', unsafe_allow_html=True)

# =========================
# BOTTOM SECTION
# =========================

st.markdown("""
<div class="bottom-text">

© 2004-2026 Hostinger – Premium Web Hosting, Cloud, VPS, AI Website Builder & Domain Registration Services.

</div>
""", unsafe_allow_html=True)