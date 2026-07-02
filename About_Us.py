import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="About Us - AutoEDA",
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

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
    100% { transform: translateY(0px); }
}

.animate-fade-in {
    animation: fadeIn 0.8s ease-out forwards;
    opacity: 0;
}

.delay-1 { animation-delay: 0.2s; }
.delay-2 { animation-delay: 0.4s; }
.delay-3 { animation-delay: 0.6s; }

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
    padding: 100px 20px;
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
    margin: 0 auto 40px;
    line-height: 1.6;
}

/* Glass Cards (Light Mode) */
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
}

.glass-card:hover {
    transform: translateY(-5px);
    background: rgba(255, 255, 255, 0.8);
    border-color: rgba(37, 99, 235, 0.2); /* Blue tint */
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
}

.card-icon {
    font-size: 32px;
    margin-bottom: 20px;
    display: inline-block;
    padding: 12px;
    background: rgba(255, 255, 255, 0.8);
    border-radius: 12px;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    border: 1px solid rgba(0,0,0,0.05);
}

.card-title {
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 15px;
    color: #1e293b;
}

.card-text {
    color: #64748b;
    line-height: 1.7;
    font-size: 16px;
}

/* Workflow Steps (Light Mode) */
.step-wrapper {
    display: flex;
    justify-content: center;
    gap: 30px;
    flex-wrap: wrap;
    margin-top: 40px;
}

.step-item {
    background: rgba(255, 255, 255, 0.6);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid rgba(0,0,0,0.05);
    text-align: center;
    flex: 1;
    min-width: 200px;
    max-width: 250px;
    position: relative;
    transition: 0.3s;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.step-item:hover {
    background: white;
    transform: translateY(-5px);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.step-number {
    position: absolute;
    top: -15px;
    left: 50%;
    transform: translateX(-50%);
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    width: 30px;
    height: 30px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 14px;
    color: white;
    box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
}

/* Team Grid (Light Mode) */
.team-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 30px;
    margin-top: 50px;
}

.team-member {
    background: rgba(255, 255, 255, 0.6);
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    border: 1px solid rgba(0,0,0,0.05);
    transition: 0.3s;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.team-member:hover {
    background: white;
    transform: translateY(-5px);
    border-color: rgba(147, 51, 234, 0.3);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

.member-avatar {
    width: 100px;
    height: 100px;
    margin: 0 auto 20px;
    border-radius: 50%;
    background: linear-gradient(135deg, #bae6fd, #e9d5ff);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 40px;
    font-weight: 700;
    color: #4f46e5;
    box-shadow: 0 10px 25px rgba(37, 99, 235, 0.1);
}

.member-name {
    font-size: 18px;
    font-weight: 700;
    color: #1e293b;
}

.member-role {
    color: #64748b;
    font-size: 14px;
    margin-top: 5px;
    letter-spacing: 1px;
    text-transform: uppercase;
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
.center-text { text-align: center; }
.mt-50 { margin-top: 50px; }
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
<div class="accent-text mb-20">The Future of Data Analysis</div>
<div class="hero-title">Insights at the Speed of Thought</div>
<div class="hero-subtitle">
We combine cutting-edge AI with intuitive design to transform how you interact with data. 
Say goodbye to manual cleaning and hello to instant clarity.
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- MISSION & VALUE ----------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
<div class="glass-card animate-fade-in delay-1">
<div class="card-icon">🚀</div>
<div class="card-title">Our Mission</div>
<div class="card-text">
Data processing shouldn't be a bottleneck. Our mission is to liberate data scientists and analysts from the drudgery of cleaning and formatting, empowering them to focus on what truly matters: extracting value and driving innovation.
</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="glass-card animate-fade-in delay-1">
<div class="card-icon">⚡</div>
<div class="card-title">The Power of AutoEDA</div>
<div class="card-text">
Designed for speed and simplicity. Upload your dataset and watch as our engine automatically identifies types, detects outliers, cleans missing values, and visualizes relationships—all in seconds.
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- HOW IT WORKS ----------------
st.markdown("""
<div class="mt-50 animate-fade-in delay-2">
<div class="center-text">
<div class="accent-text">Workflow</div>
<h2 style="font-size: 36px; font-weight: 700; margin-top: 10px; margin-bottom: 30px; color:#1e293b;">How It Works</h2>
</div>

<div class="step-wrapper">
<div class="step-item">
<div class="step-number">1</div>
<div style="font-size: 30px; margin-bottom: 10px;">📤</div>
<h4 style="color:#1e293b; margin-bottom:10px;">Upload</h4>
<p style="color:#64748b; font-size:14px;">Drag & drop your CSV file to get started instantly.</p>
</div>

<div class="step-item">
<div class="step-number">2</div>
<div style="font-size: 30px; margin-bottom: 10px;">🧠</div>
<h4 style="color:#1e293b; margin-bottom:10px;">Process</h4>
<p style="color:#64748b; font-size:14px;">Our AI scans, cleans, and structures your data automatically.</p>
</div>

<div class="step-item">
<div class="step-number">3</div>
<div style="font-size: 30px; margin-bottom: 10px;">📊</div>
<h4 style="color:#1e293b; margin-bottom:10px;">Visualize</h4>
<p style="color:#64748b; font-size:14px;">Explore interactive charts and discover hidden patterns.</p>
</div>

<div class="step-item">
<div class="step-number">4</div>
<div style="font-size: 30px; margin-bottom: 10px;">💡</div>
<h4 style="color:#1e293b; margin-bottom:10px;">Decide</h4>
<p style="color:#64748b; font-size:14px;">Export your insights and make data-driven decisions.</p>
</div>
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- TEAM ----------------
st.markdown("""
<div class="hero-section animate-fade-in delay-3" style="padding-bottom: 50px;">
<div class="accent-text">The Minds Behind It</div>
<h2 style="font-size: 36px; font-weight: 700; margin-top: 10px; color:#1e293b;">Meet The Team</h2>
<p style="color:#64748b; margin-top:10px;">Built with passion by data enthusiasts.</p>

<div class="team-grid">
<!-- Somya -->
<div class="team-member">
<div class="member-avatar">S</div>
<div class="member-name">Somya Mirg</div>
<div class="member-role">Team Member</div>
</div>

<!-- Preet -->
<div class="team-member">
<div class="member-avatar">P</div>
<div class="member-name">Preet Patel</div>
<div class="member-role">Team Member</div>
</div>

<!-- Saloni (Updated Name) -->
<div class="team-member">
<div class="member-avatar">S</div>
<div class="member-name">Saloni Rathore</div>
<div class="member-role">Team Member</div>
</div>

<!-- Kunal -->
<div class="team-member">
<div class="member-avatar">K</div>
<div class="member-name">Kunal Kaim</div>
<div class="member-role">Team Member</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- TARGET AUDIENCE BADGES ----------------
st.markdown("""
<div class="animate-fade-in delay-3 center-text" style="padding: 40px; border-top: 1px solid rgba(0,0,0,0.05); margin-top: 50px;">
<div class="accent-text mb-20">TRUSTED BY</div>
<div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap;">
<span style="background: white; padding: 10px 20px; border-radius: 30px; color: #475569; border: 1px solid rgba(0,0,0,0.05); box-shadow: 0 2px 4px rgba(0,0,0,0.03);">🎓 Students</span>
<span style="background: white; padding: 10px 20px; border-radius: 30px; color: #475569; border: 1px solid rgba(0,0,0,0.05); box-shadow: 0 2px 4px rgba(0,0,0,0.03);">💼 Analysts</span>
<span style="background: white; padding: 10px 20px; border-radius: 30px; color: #475569; border: 1px solid rgba(0,0,0,0.05); box-shadow: 0 2px 4px rgba(0,0,0,0.03);">🏢 Startups</span>
<span style="background: white; padding: 10px 20px; border-radius: 30px; color: #475569; border: 1px solid rgba(0,0,0,0.05); box-shadow: 0 2px 4px rgba(0,0,0,0.03);">🔬 Researchers</span>
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- CONTACT ----------------
st.markdown("""
<div style="text-align: center; padding: 40px; margin-top: 20px; color: #94a3b8; font-size: 14px;">
<div style="margin-bottom: 10px;">Questions? Email us at <a href="mailto:support@autoeda.com" style="color: #2563eb; text-decoration: none;">support@autoeda.com</a></div>
&copy; 2026 AutoEDA. All rights reserved.
</div>
""", unsafe_allow_html=True)