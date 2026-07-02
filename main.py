import streamlit as st 
import pandas as pd 
import os 
import streamlit.components.v1 as components


# ---------------- PAGE CONFIG ---------------- 
st.set_page_config( 
    page_title="AutoEDA", 
    layout="wide" 
)
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)


 # ---------------- CUSTOM CSS ---------------- 
st.markdown(""" 
 <style> 
 
 /* REMOVE TOP SPACE */ 
 section.main > div {padding-top:0rem !important;} 
 .block-container {padding-top:0rem !important;} 
 header {visibility:hidden;} 
 
 /* GLOBAL */ 
 html, body { 
    background: linear-gradient(135deg, #fdfbfb, #ebedee); 
    font-family: 'Segoe UI', sans-serif; 
} 

/* NAVBAR */ 
.nav-link{
    color:black!important;
    text-decoration:none!important;
    font-size:20px;
    font-weight:600;
    margin-left:28px;
    transition:0.3s;
}

.nav-link:hover{
    color:black!important;
    transform:scale(1.20);
}

/* MAIN CARD */ 
.card { 
    background: white; 
    border-radius: 18px; 
    padding: 30px;
     margin-bottom: 70px; 
     box-shadow: 0px 10px 25px rgba(0,0,0,0.08); 
} 

/* IMPORTANT SECTION CARD */ 
.important { 
    border-left: 8px solid; 
} 

/* COLORS */ 
.about { border-color: #ff8080; } 
.work { border-color: #6366f1; } 
.upload { border-color: #f59e0b; } 
.features { border-color: #47d147; } 

/* CENTER */ 
.center { 
    text-align: center; 
} 

/* HOW IT WORKS & FEATURES*/ 
.steps { 
    display: flex; 
    gap: 28px; 
    justify-content: space-between; 
    margin-top: 30px; 
} 

.step { 
    width: 25%;     
    min-height: 200px; 
    background: linear-gradient(135deg, #e0e7ff, #fdf2f8); 
    padding: 28px; 
    border-radius: 20px; 
    text-align: center; 
} 

.step h4 { 
    font-size: 22px; 
    font-weight: 600; 
    margin-bottom: 12px; 
} 

.step p { 
    font-size: 16px; 
    line-height: 1.6; 
} 



/* TRY OUR MODEL BUTTON */ 
.card.important.try {
    margin-bottom: 10px !important;  /* reduce from 70px to 20px */
}

.stButton button {
    background: linear-gradient(135deg,#22c55e,#16a34a) !important;
    color: white !important;
    font-size: 18px;
    font-weight: 600;
    padding: 14px 34px;
    border-radius: 18px;
}
            

/* MAIN UPLOAD CARD */ 
.upload-card { 
    border-left: 8px solid #f59e0b; 
    border-radius: 18px; 
    background: #ffffff; 
    padding: 35px 40px; 
    min-height: 250px; 
    box-shadow: 0 8px 30px rgba(0,0,0,0.05); 
    margin-bottom: 40px; 
    margin-top: 10px;
} 

.upload-header { 
    text-align: center; 
} 

div[data-testid="stFileUploader"] section { 
    border: 3px dashed #6366f1; 
    background: #f8fafc; 
    border-radius: 14px; 
} 

div[data-testid="stFileUploader"] { 
    margin-top: -130px; 
    padding: 0 80px 50px 80px; 
} 
            

/* Remove bottom padding to fix footer space */
.block-container {
    padding-bottom: 0rem !important;
}

/* FOOTER */
.footer {
    background: linear-gradient(135deg, #1e3a8a, #6b21a8);
    color: #e5e7eb;
    padding: 60px 80px 30px 80px;
    border-radius: 0;
    margin-top: 80px;


}

.footer-top {
    display: flex;
    justify-content: space-between;
    gap: 60px;
    flex-wrap: wrap;
}

.footer-brand {
    max-width: 320px;
}

.footer-brand h2 {
    font-size: 36px;
    font-weight: 600;
    margin-bottom: 8px;
}

.footer-brand p {
    font-size: 15px;
    line-height: 1.6;
    color: #d1d5db;
}

.footer-columns {
    display: flex;
    gap: 80px;
    flex-wrap: wrap;
}

.footer-column h4 {
    font-size: 18px;
    margin-bottom: 12px;
    color: #ffffff;
    position: relative;
}

.footer-column h4::after {
    content: "";
    width: 30px;
    height: 3px;
    background: #8b5cf6;
    position: absolute;
    left: 0;
    bottom: -6px;
}

.footer-column a {
    display: block;
    color: #d1d5db;
    text-decoration: none;
    margin: 10px 0;
    font-size: 14px;
}

.footer-column a:hover {
    color: #ffffff;
}

.footer-bottom {
    border-top: 1px solid rgba(255,255,255,0.2);
    margin-top: 40px;
    padding-top: 20px;
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    font-size: 14px;
}


</style> 
""", unsafe_allow_html=True) 





# ---------------- NAVBAR ----------------
c1,c2 = st.columns([3,5])

with c1:
    col_logo, col_text = st.columns([1,4])

    with col_logo:
        st.image("icon.png", width=60)

    with col_text:
        st.markdown("""
        <div style="display:flex;align-items:center;height:60px;">
            <h1 style="margin:0;padding:0;margin-left:-50px;">AutoEDA</h1>
        </div>
        """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div style="display:flex;justify-content:flex-end;align-items:center;height:60px;">
    <a class="nav-link" href="#about">About</a>
    <a class="nav-link" href="#how">How it works</a>
    <a class="nav-link" href="#try">Try</a>
    <a class="nav-link" href="#upload">Upload</a>
    <a class="nav-link" href="#features">Features</a>
    </div>
    """, unsafe_allow_html=True)





# ---------------- ABOUT ---------------- 
st.markdown(""" 
<div class="card important about center" id="about"> 
    <h3>🚀 About AutoEDA</h3> 
    <p> 
    AutoEDA is your go-to solution for seamless data preprocessing. Our tool automatically cleans and preprocesses your datasets, eliminating null variables and inconsistencies, ensuring your data is ready for exploratory data analysis (EDA) and model building. By simplifying the data preparation process, we empower users to focus on deriving insights and creating robust machine learning models without the hassle of manual data cleaning. 
    </p> 
</div> 
""", unsafe_allow_html=True) 





# ---------------- HOW IT WORKS ---------------- 
st.markdown(""" 
<div class="card important work center" id="how"> 
    <h3>⚙️ How It Works</h3>    
    <div class="steps"> 
        <div class="step"> 
            <h4>📤 Upload Your Data</h4> 
            <p>Easily upload your dataset or document in one click</p> 
        </div> 
        <div class="step"> 
            <h4>🧠 Automated Analysis</h4> 
            <p>Our model processes and analyzes your input automatically.</p> 
        </div> 
        <div class="step"> 
            <h4>📊 View Insights</h4> 
            <p>Get instant insights, visualizations, or predictions.</p> 
        </div> 
        <div class="step"> 
            <h4>📥 Download Results</h4> 
            <p>Export your results for further use.</p> 
        </div> 
    </div> 
</div> 
""", unsafe_allow_html=True) 





# ---------------- TRY OUR MODEL ----------------
st.markdown("""
<div class="card important try center" id="try">
    <h3>🧪 Try our model</h3>
    <p>Click below to load an example dataset and explore AutoEDA instantly.</p>
</div>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns([4.7,2.2,4.7])

with col2:
    example_btn = st.button("✨ Use Example Dataset", key="example_btn")

if example_btn:
    df = pd.read_csv("example_dataset/titanic.csv")

    st.session_state.df = df
    st.session_state.new_df = df.copy()

    st.success("✅ Using example dataset!")
    st.switch_page("pages/analysis.py")



        
# ---------------- UPLOAD ---------------- 
with st.container(): 
    st.markdown(""" 
    <div class="upload-card" id="upload"> 
        <div class="upload-header"> 
            <h3>📁 Upload Dataset</h3> 
            <p>Upload your CSV file and get instant insights, visualizations, and statistics.</p> 
        </div> 
    </div> 
    """, unsafe_allow_html=True) 
    
    uploaded_file = st.file_uploader(
    "",
    type=["csv"],
    label_visibility="collapsed"
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.session_state.df = df
    st.session_state.new_df = df.copy()

    st.success("✅ Dataset uploaded successfully!")

    st.switch_page("pages/analysis.py")





# ---------------- FEATURES ---------------- 
st.markdown(""" 
<div class="card important features center" id="features"> 
    <h3>✨ Features</h3> 
    <div class="steps"> 
        <div class="step"> 
            <h4>📊 Interactive Exploration</h4> 
            <p>Explore your datasets with interactive visualizations</p> 
        </div> 
        <div class="step"> 
            <h4>📈 Stunning Charts</h4> 
            <p>Visualize data with beautiful and informative charts.</p> 
        </div> 
        <div class="step"> 
            <h4>🛠️ Effortless Preprocessing</h4> 
            <p>Streamline data preprocessing and preparation.</p> 
        </div> 
        <div class="step"> 
            <h4>📥 Export Results</h4> 
            <p>Download processed datasets or reports.</p> 
        </div> 
    </div>
</div> 
""", unsafe_allow_html=True)




# ---------------- FOOTER ---------------- 
st.markdown("""
<style>
.footer {
    position: relative;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: transparent;
    color: #e5e7eb;
    text-align: center;
}

.footer-content {
    background: linear-gradient(135deg, #1e3a8a, #6b21a8);
    color: #e5e7eb;
    padding: 60px 80px 30px 80px;
    width: 100vw;
    position: relative;
    left: 50%;
    right: 50%;
    margin-left: -50vw;
    margin-right: -50vw;
}
</style>
<div class="footer-content">
<div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:60px; max-width: 1200px; margin: 0 auto; text-align: left;">
<div style="max-width:320px;">
<h2 style="font-size:36px; margin-bottom:8px; font-weight:600;">AutoEDA</h2>
<p style="font-size:14px; line-height:1.6;">Automated Exploratory Data Analysis</p>
<p style="font-size:14px; color:#d1d5db; line-height:1.6;">
Instant insights, zero hassle.<br>
Empower your data journey with our automated analysis platform.
</p>
</div>
<div style="display:flex; gap:80px; flex-wrap:wrap;">
<div>
<h4 style="font-size:18px; margin-bottom:12px; color:#ffffff;">Company</h4>
<a href="About_Us" target="_self" style="font-size:14px; color:#d1d5db; text-decoration:none; display:block; margin:5px 0;">About Us</a>
<a href="FAQ" target="_self" style="font-size:14px; color:#d1d5db; text-decoration:none; display:block; margin:5px 0;">FAQ</a>
</div>
<div>
<h4 style="font-size:18px; margin-bottom:12px; color:#ffffff;">Legal</h4>
<a href="Privacy_Policy" target="_self" style="font-size:14px; color:#d1d5db; text-decoration:none; display:block; margin:5px 0;">Privacy Policy</a>
<a href="Terms_of_Service" target="_self" style="font-size:14px; color:#d1d5db; text-decoration:none; display:block; margin:5px 0;">Terms of Service</a>
</div>
<div>
<h4 style="font-size:18px; margin-bottom:12px; color:#ffffff;">Contact</h4>
<p style="font-size:14px; color:#d1d5db;">📧 Email</p>
<p style="font-size:14px; color:#d1d5db;">🐙 GitHub</p>
<p style="font-size:14px; color:#d1d5db;">💼 LinkedIn</p>
</div>
</div>
</div>
<hr style="margin:40px auto; border:1px solid rgba(255,255,255,0.2); max-width: 1200px;">
<div style="display:flex; justify-content:space-between; flex-wrap:wrap; font-size:14px; max-width: 1200px; margin: 0 auto;">
<span>© 2025 AutoEDA. All rights reserved.</span>
<span>Privacy Policy | Terms of Service</span>
</div>
</div>
""", unsafe_allow_html=True)