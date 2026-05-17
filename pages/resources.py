import streamlit as st
from components.navbar import navbar

st.set_page_config(layout="wide")

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()

st.title("Resources of code")

st.write("Go to Resources")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("See")
    # st.image("https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg")
    st.markdown('<a href="https://github.com/Riyaz-Engg/MasterWeb">'
    '<img src="https://images.pexels.com/photos/3872166/pexels-photo-3872166.jpeg"/>''</a>',
    unsafe_allow_html=True )
    # vote1 = st.button("select 1")
with col2:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/DescTops">'
    '<img src="https://images.pexels.com/photos/10725897/pexels-photo-10725897.jpeg"/>''</a>',
    unsafe_allow_html=True )
    
with col3:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/HRM">'
    '<img src="https://images.pexels.com/photos/546819/pexels-photo-546819.jpeg"/>''</a>',
    unsafe_allow_html=True )
    
# if vote1:
#  st.success("selected 1")
# elif vote2:
#  st.success("selected 2")
# elif vote3:
#  st.success("selected 3")




col1, col2, col3 = st.columns(3)

with col1:
    st.write("See")
    # st.image("https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg")
    st.markdown('<a href="https://github.com/Riyaz-Engg/Python__data">'
    '<img src="https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg"/>''</a>',
    unsafe_allow_html=True )

with col2:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/MasterWeb">'
    '<img src="https://images.pexels.com/photos/270632/pexels-photo-270632.jpeg"/>''</a>',
    unsafe_allow_html=True )
    
with col3:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/DescTops">'
    '<img src="https://images.pexels.com/photos/6308163/pexels-photo-6308163.jpeg"/>''</a>',
    unsafe_allow_html=True )


col1, col2, col3 = st.columns(3)

with col1:
    st.write("See")
    # st.image("https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg")
    st.markdown('<a href="https://github.com/Riyaz-Engg/MasterWeb">'
    '<img src="https://images.pexels.com/photos/2764993/pexels-photo-2764993.jpeg"/>''</a>',
    unsafe_allow_html=True )

with col2:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/DescTops">'
    '<img src="https://images.pexels.com/photos/1972464/pexels-photo-1972464.jpeg"/>''</a>',
    unsafe_allow_html=True )
    
with col3:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/HRM">'
    '<img src="https://images.pexels.com/photos/14553713/pexels-photo-14553713.jpeg"/>''</a>',
    unsafe_allow_html=True )


col1, col2, col3 = st.columns(3)

with col1:
    st.write("See")
    # st.image("https://images.pexels.com/photos/14553705/pexels-photo-14553705.jpeg")
    st.markdown('<a href="https://github.com/Riyaz-Engg/MasterWeb">'
    '<img src="https://images.pexels.com/photos/6308163/pexels-photo-6308163.jpeg"/>''</a>',
    unsafe_allow_html=True )

with col2:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/DescTops">'
    '<img src="https://images.pexels.com/photos/4976710/pexels-photo-4976710.jpeg"/>''</a>',
    unsafe_allow_html=True )
    
with col3:
    st.write("See")
    st.markdown('<a href="https://github.com/Riyaz-Engg/HRM">'
    '<img src="https://images.pexels.com/photos/546819/pexels-photo-546819.jpeg"/>''</a>',
    unsafe_allow_html=True )