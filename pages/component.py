import streamlit as st
from components.navbar import navbar

st.set_page_config(layout="wide")

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

navbar()

st.title("Components ground")

st.write("You can use codes for your well purpose")

st.header("Button")
st.code(""" <button style={{background:"#4F46E5", color:"white", border:"none", padding:"10px 20px", borderRadius:"8px"}}>
  Click Me
</button>
 """)

col1, col2, col3 = st.columns(3)

with col1:
    st.header("Carousel")
    st.code(""" <div style={{display:"flex", overflowX:"auto", gap:"15px"}}>

  <img src="https://picsum.photos/300/200?1" style={{borderRadius:"10px"}} />

  <img src="https://picsum.photos/300/200?2" style={{borderRadius:"10px"}} />

  <img src="https://picsum.photos/300/200?3" style={{borderRadius:"10px"}} />

</div>
 """)
with col2:
    st.header("Navbar")
    st.code(""" <nav style={{ background:"#4F46E5", padding:"15px 30px", display:"flex", justifyContent:"space-between", alignItems:"center", color:"white"}}>
  
  <h2 style={{margin:0}}>Logo</h2>
  <div style={{display:"flex", gap:"20px"}}>
    <a href="#" style={{color:"white", textDecoration:"none"}}>Home</a>
    <a href="#" style={{color:"white", textDecoration:"none"}}>About</a>
    <a href="#" style={{color:"white", textDecoration:"none"}}>Contact</a>
  </div>
</nav>
 """)
with col3:
    st.header("Search")
    st.code(""" <form action="/search" method="GET" role="search">
 
  <label for="site-search">Search the site:</label>

  <input type="search" id="site-search" name="q" placeholder="Enter keywords..." required>
  
  <button type="submit">Search</button>
</form>

 """)

st.header("Card")
st.code(""" <body style="
    margin:0;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    background:#f2f2f2;
    font-family:Arial; ">
    <div style="
        width:320px;
        background:white;
        padding:25px;
        border-radius:18px;
        text-align:center;
        box-shadow:0px 4px 15px rgba(0,0,0,0.1);
    ">
        <img 
            src="https://images.unsplash.com/photo-1522202176988-66273c2fd55f"
            style="
                width:100%;
                border-radius:12px; ">

        <h2 style="
            color:#222;
            margin-top:15px;
        ">
            Beautiful Card
        </h2>

        <p style="
            color:#666;
            font-size:15px;
            line-height:24px;
        ">
            This is a modern responsive card made using only HTML with inline CSS.
        </p>
        <button style="
            background:#4F46E5;
            color:white;
            border:none;
            padding:10px 18px;
            border-radius:8px;
            cursor:pointer;
            font-size:15px; ">
            Read More
        </button>
    </div>
 """)


col1, col2, col3 = st.columns(3)

with col1:
    st.header("Success")
    st.code(""" <div class="button-container">
  <button class="btn btn-success" onclick="this.classList.toggle('is-success')">Success</button>
</div>

 """)
with col2:
    st.header("Fail")
    st.code(""" <div class="button-container">
  <button class="btn btn-fail" onclick="this.classList.toggle('is-fail')">Fail</button>
</div>

 """)
with col3:
    st.header("Denied")
    st.code(""" <div class="button-container">
  <button class="btn btn-denied" onclick="this.classList.toggle('is-denied')">Denied</button>
</div>

 """)



