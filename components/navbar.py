import streamlit as st
# from components.account_modal import show_account_modal

def navbar():

    col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(
        [2,1,1,1,1,1,1,1]
    )

    with col1:
        st.markdown("""
        <h6 style="
            color:white;
            font-size: 20px;
            font-weight: 40px;
            margin-left:50px;
            margin-bottom:10px;
        ">
        MAGIC | Site
        </h6>
        """, unsafe_allow_html=True)

    with col2:
        if st.button("Home"):
            st.switch_page("pages/home.py")

    with col3:
        if st.button("Component"):
            st.switch_page("pages/component.py")
      

    with col4:
        if st.button("Resources"):
            st.switch_page("pages/resources.py")

    with col5:
        if st.button("About"):
            st.switch_page("pages/about.py")

    with col6:
        st.markdown("""
        <p style="
            color:white;
            margin-top:8px;
            margin-right:40px;
            text-align: ;
        ">
        🇮🇳 English
        </p>
        """, unsafe_allow_html=True)

    with col8:
        if st.button("Contact Us"):
            st.switch_page("pages/contact.py")



