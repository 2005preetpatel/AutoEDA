import streamlit as st

st.set_page_config(
    page_title="Terms of Service - AutoEDA",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* ---------------- IMPORTS ---------------- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

/* ---------------- RESET & BASE ---------------- */
[data-testid="stSidebar"] { display: none; }
section.main > div { padding-top: 0rem !important; }
[data-testid="stImage"] { mix-blend-mode: multiply; }
.block-container { padding-top: 0rem !important; padding-bottom: 0rem !important; }
header { visibility: hidden; }
footer { visibility: hidden; }

html, body, .stApp {
    background-color: #f8fafc; /* Light base */
    background-image: 
        radial-gradient(at 0% 0%, hsla(253,16%,95%,1) 0, transparent 50%), 
        radial-gradient(at 50% 0%, hsla(225,39%,95%,1) 0, transparent 50%), 
        radial-gradient(at 100% 0%, hsla(339,49%,95%,1) 0, transparent 50%);
    background-size: 100% 100%;
    background-attachment: fixed;
    font-family: 'Inter', sans-serif;
    color: #1e293b; /* Dark text */
}

/* ---------------- ANIMATIONS ---------------- */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.animate-fade-in {
    animation: fadeIn 0.8s ease-out forwards;
    opacity: 0;
}

.delay-1 { animation-delay: 0.1s; }
.delay-2 { animation-delay: 0.2s; }
.delay-3 { animation-delay: 0.3s; }
.delay-4 { animation-delay: 0.4s; }
.delay-5 { animation-delay: 0.5s; }

/* ---------------- COMPONENTS ---------------- */

/* Navbar */
.nav-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20px 40px;
    background: rgba(255, 255, 255, 0.7);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(0, 0, 0, 0.05);
    position: sticky;
    top: 0;
    z-index: 100;
}

.brand {
    font-size: 24px;
    font-weight: 800;
    background: linear-gradient(135deg, #2563eb, #9333ea);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.5px;
}

/* Hero */
.hero-section {
    text-align: center;
    padding: 100px 20px 60px 20px;
    position: relative;
    overflow: hidden;
}

.hero-title {
    font-size: 64px;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 20px;
    color: #111827;
    background: linear-gradient(to right, #111827, #4b5563);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    font-size: 20px;
    color: #475569;
    max-width: 700px;
    margin: 0 auto;
    line-height: 1.6;
}

/* Glass Cards Grid */
.content-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
    gap: 30px;
    padding: 0 40px 80px 40px;
    max-width: 1400px;
    margin: 0 auto;
}

.glass-card {
    background: rgba(255, 255, 255, 0.6);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.5);
    border-radius: 24px;
    padding: 40px;
    height: 100%;
    transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
    display: flex;
    flex-direction: column;
}

.glass-card:hover {
    transform: translateY(-5px);
    background: rgba(255, 255, 255, 0.9);
    border-color: rgba(37, 99, 235, 0.2); 
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

.card-header {
    display: flex;
    align-items: center;
    margin-bottom: 20px;
}

.card-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 40px;
    height: 40px;
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 12px;
    font-weight: 700;
    font-size: 16px;
    margin-right: 15px;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.2);
    flex-shrink: 0;
}

.card-title {
    font-size: 20px;
    font-weight: 700;
    color: #1e293b;
    line-height: 1.3;
}

.card-text {
    color: #64748b;
    line-height: 1.7;
    font-size: 16px;
}

.card-text ul {
    margin-top: 10px;
    padding-left: 20px;
}

.card-text li {
    margin-bottom: 5px;
}

/* Button Override */
div.stButton > button {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    padding: 12px 30px;
    font-weight: 600;
    border-radius: 30px;
    box-shadow: 0 10px 25px rgba(37, 99, 235, 0.2);
    transition: all 0.3s ease;
}

div.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 15px 35px rgba(37, 99, 235, 0.4);
}

/* Utility */
.mb-20 { margin-bottom: 20px; }
.accent-text { color: #7c3aed; font-weight: 600; text-transform: uppercase; letter-spacing: 2px; font-size: 14px; }
</style>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------
c1, c2 = st.columns([6,1])
with c1:
    col_logo, col_text = st.columns([1, 10])
    with col_logo:
        st.image("icon.png", width=60)
    with col_text:
        st.markdown("""
        <div style="display:flex;align-items:center;height:60px;">
            <h1 style="margin:0;padding:0;margin-left:-50px;">AutoEDA</h1>
        </div>
        """, unsafe_allow_html=True)
with c2:
    if st.button("🏠 Return Home"):
        st.switch_page("main.py")

# ---------------- HERO ----------------
st.markdown("""
<div class="hero-section animate-fade-in">
<div class="accent-text mb-20">Legal</div>
<div class="hero-title">Terms of Service</div>
<div class="hero-subtitle">
Please read these Terms of Service carefully before using the AutoEDA platform.
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- TERMS GRID ----------------
st.markdown("""
<div class="content-grid">

<!-- Card 1 -->
<div class="glass-card animate-fade-in delay-1">
<div class="card-header">
<div class="card-icon">1</div>
<div class="card-title">Acceptance of Terms</div>
</div>
<div class="card-text">
By accessing and using the Auto EDA website, you agree to comply with these Terms of Service. If you do not agree, please do not use the platform.
</div>
</div>

<!-- Card 2 -->
<div class="glass-card animate-fade-in delay-1">
<div class="card-header">
<div class="card-icon">2</div>
<div class="card-title">Description of Service</div>
</div>
<div class="card-text">
Auto EDA provides automated exploratory data analysis tools that allow users to upload datasets and generate analytical insights and visualizations.
</div>
</div>

<!-- Card 3 -->
<div class="glass-card animate-fade-in delay-2">
<div class="card-header">
<div class="card-icon">3</div>
<div class="card-title">User Responsibilities</div>
</div>
<div class="card-text">
Users agree to:
<ul>
<li>Upload only data they have the right to use</li>
<li>Not upload illegal, harmful, or sensitive personal data</li>
<li>Use the platform for lawful purposes only</li>
</ul>
</div>
</div>

<!-- Card 4 -->
<div class="glass-card animate-fade-in delay-2">
<div class="card-header">
<div class="card-icon">4</div>
<div class="card-title">Data Privacy</div>
</div>
<div class="card-text">
Uploaded datasets are processed for analysis purposes only. We do not intentionally store, sell, or share user data.
</div>
</div>

<!-- Card 5 -->
<div class="glass-card animate-fade-in delay-3">
<div class="card-header">
<div class="card-icon">5</div>
<div class="card-title">Intellectual Property</div>
</div>
<div class="card-text">
All content, software, and functionality of the Auto EDA website are the intellectual property of the platform owner unless otherwise stated.
</div>
</div>

<!-- Card 6 -->
<div class="glass-card animate-fade-in delay-3">
<div class="card-header">
<div class="card-icon">6</div>
<div class="card-title">Limitation of Liability</div>
</div>
<div class="card-text">
Auto EDA is provided “as is” without warranties. We are not responsible for any decisions made based on the analysis results generated by the platform.
</div>
</div>

<!-- Card 7 -->
<div class="glass-card animate-fade-in delay-4">
<div class="card-header">
<div class="card-icon">7</div>
<div class="card-title">Service Availability</div>
</div>
<div class="card-text">
We may update, modify, or discontinue parts of the service at any time without prior notice.
</div>
</div>

<!-- Card 8 -->
<div class="glass-card animate-fade-in delay-4">
<div class="card-header">
<div class="card-icon">8</div>
<div class="card-title">Changes to Terms</div>
</div>
<div class="card-text">
These Terms of Service may be updated from time to time. Continued use of the platform after changes means you accept the updated terms.
</div>
</div>

<!-- Card 9 -->
<div class="glass-card animate-fade-in delay-5">
<div class="card-header">
<div class="card-icon">9</div>
<div class="card-title">Contact Information</div>
</div>
<div class="card-text">
If you have any questions about these Terms, you may contact us at:
<br><br>
<strong>Email:</strong> <a href="mailto:your-email@example.com" style="color: #2563eb; text-decoration: none;">your-email@example.com</a>
</div>
</div>

</div>

<!-- FOOTER -->
<div style="text-align: center; padding: 40px; color: #94a3b8; font-size: 14px;">
&copy; 2026 AutoEDA. All rights reserved.
</div>
""", unsafe_allow_html=True)