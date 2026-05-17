import streamlit as st
from components.navbar import navbar

st.set_page_config(layout="wide")

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()

st.success("Welcome to Get Start Coding")

# st.write("""
# Here users can start building
# their website or app.
# """)





# =========================
# CSS
# =========================

st.markdown("""
<style>

# .stApp{
#     background:linear-gradient(to right,#050816,#0f172a);
# }

/* Main Box */
.register-box{
    background:#111827;
    width:450px;
    

    

# }

/* Heading */
.heading{
    color:white;
    font-size:38px;
    font-weight:bold;
    text-align:center;
    
}

/* Text */
.text{
    color:#9ca3af;
    text-align:center;
    margin-bottom:60px;
    font-size:18px;
}

/* Input Labels */
label{
    color:white !important;
}

# /* Button */
# div.stButton > button{
#     width:100%;
#     background:#6d4aff;
#     color:white;
#     border:none;
#     padding:14px;
#     border-radius:40px;
#     font-size:18px;
#     font-weight:bold;
# }

# div.stButton > button:hover{
#     background:#7c5cff;
#     color:white;
# }

</style>
""", unsafe_allow_html=True)

# =========================
# BOX START
# =========================

st.markdown('<div class="register-box">', unsafe_allow_html=True)

st.markdown("""
<div class="heading">
Start now
</div>

<div class="text">
Start building your amazing website today
</div>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3)

with col2:
    st.header("Run code step by step")
    st.code(""" Print("Hello world!")

  <h1>This is Heading tag 1</h1>

  <h2>This is Heading tag 2</h2>

  <h3>This is Heading tag 3 </h3>

  <span>This is span tag</span>

 """)

# =========================
# FORM
# =========================

# name = st.text_input("Full Name")

# email = st.text_input("Email Address")

# password = st.text_input(
#     "Password",
#     type="password"
# )

# confirm = st.text_input(
#     "Confirm Password",
#     type="password"
# )

# # =========================
# # BUTTON
# # =========================

# if st.button("Register"):

#     if password != confirm:
#         st.error("Passwords do not match")

#     elif name == "" or email == "" or password == "":
#         st.warning("Please fill all fields")

#     else:
#         st.success("Registration Successful")

# st.markdown('</div>', unsafe_allow_html=True)

# if st.button("Register"):
#     st.switch_page("pages/register.py")