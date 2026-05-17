import streamlit as st
from components.navbar import navbar




import time

st.set_page_config(
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()

st.markdown("""
<div class="hero">

<h1 class="title">
Best code your <br>
website or app today
</h1>

<p class="subtitle">
Describe what you want and Horizons builds it for you.
Best code, valuable tech skills — launch in 1 click, just send your requirements.
</p>

</div>
""", unsafe_allow_html=True)

# col1, col2, col3 = st.columns([3,2,3])

# with col2:

#     if st.button(
#         "Start for free",
#         use_container_width=True
#     ):
#         st.switch_page("pages/started.py")
        
# with col2:

#     st.markdown(
#         '<div class="start-btn">',
#         unsafe_allow_html=True
#     )

#     if st.button(
#         "Start for making websitewiht free",
#         use_container_width=True
#     ):
#         st.switch_page("pages/started.py")

#     st.markdown(
#         '</div>',
#         unsafe_allow_html=True
#     )  

# col1, col2 = st.columns(2)

# with col1:
#     st.header("Start below")
# vote1 = st.button("Start")
# with col2:
#     st.header("Join us")
# vote2 = st.button("Join")
# if vote1:
#  st.switch_page("pages/started.py")
# elif vote2:
#  st.switch_page("pages/register.py")
c1, c2, c3, c4, c5 = st.columns([2,1,2,1,1])


with c3:
    if st.button("Get Started"):
        st.switch_page("pages/started.py")
        
 

    
         


# st.markdown("""
# <p class="note">
# For use there is no coding background required.
# </p>
# """, unsafe_allow_html=True)

st.markdown("""
<div class="reviews">
Excellent ⭐⭐⭐⭐⭐ 67,075 reviews on Magic|Site
</div>
""", unsafe_allow_html=True)








import time

st.set_page_config(layout="wide")

# ======================
# CSS
# ======================

st.markdown("""
<style>

.stApp{
    background-color:#050816;
}

/* Card Box */
# .card{
#     background:#0f172a;
#     padding:20px;
#     border-radius:20px;
#     border:1px solid rgba(255,255,255,0.1);
#     min-height:220px;
#     color:white;
# }

/* Name */
.name{
    font-size:22px;
    font-weight:bold;
    margin-top:10px;
}

/* Role */
.role{
    color:#9ca3af;
    font-size:15px;
    margin-bottom:15px;
}

/* Text */
.text{
    font-size:17px;
    line-height:1.6;
}

</style>
""", unsafe_allow_html=True)

# ======================
# DATA
# ======================

top_cards = [
    {
        "name": "Ivana Mikleus",
        "role": "Digital Specialist",
        "image": "https://randomuser.me/api/portraits/women/11.jpg",
        "text": "Hostinger Horizons is a new and innovative way to create MVPs."
    },

    {
        "name": "Eric Hill",
        "role": "AI Engineer",
        "image": "https://randomuser.me/api/portraits/men/12.jpg",
        "text": "You won't believe how easy it is to build apps using AI."
    },

    {
        "name": "Albert Bermejo",
        "role": "Content Creator",
        "image": "https://randomuser.me/api/portraits/men/13.jpg",
        "text": "This platform helped me launch my idea faster."
    },
    
]

bottom_cards = [
    {
        "name": "Jordi Robert",
        "role": "Founder",
        "image": "https://randomuser.me/api/portraits/men/14.jpg",
        "text": "It was extremely easy to set up everything."
    },

    {
        "name": "Steve Salihu",
        "role": "Developer",
        "image": "https://randomuser.me/api/portraits/men/15.jpg",
        "text": "You can now build web apps using prompts."
    },

    {
        "name": "Abhihephaestus",
        "role": "Designer",
        "image": "https://randomuser.me/api/portraits/men/16.jpg",
        "text": "This AI builder creates apps very quickly."
    }
]

# ======================
# CARD FUNCTION
# ======================

def show_cards(cards):

    cols = st.columns(3)

    for i, card in enumerate(cards):

        with cols[i]:

            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.image(card["image"], width=60)

            st.markdown(
                f'<div class="name">{card["name"]}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="role">{card["role"]}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="text">{card["text"]}</div>',
                unsafe_allow_html=True
            )

            st.markdown('</div>', unsafe_allow_html=True)

# ======================
# MOVING EFFECT
# ======================

top_placeholder = st.empty()
bottom_placeholder = st.empty()

while True:

    with top_placeholder.container():
        show_cards(top_cards)

    with bottom_placeholder.container():
        show_cards(bottom_cards)

    time.sleep(1)

    # Top Row Right Move
    top_cards = [top_cards[-1]] + top_cards[:-1]

    # Bottom Row Left Move
    bottom_cards = bottom_cards[1:] + [bottom_cards[0]]





