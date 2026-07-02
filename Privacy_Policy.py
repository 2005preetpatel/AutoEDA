import streamlit as st

st.set_page_config(
    page_title="Privacy Policy - AutoEDA",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* ---------------- IMPORTS ---------------- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

/* ---------------- RESET ---------------- */
[data-testid="stSidebar"] { display: none; }
section.main > div { padding-top: 0rem !important; }
[data-testid="stImage"] { mix-blend-mode: multiply; }
.block-container { padding-top: 0rem !important; }
header { visibility: hidden; }

/* ---------------- BACKGROUND & THEME (Light Mode) ---------------- */
html, body, .stApp {
    background-color: #f8fafc; /* Light base */
    background-image: 
        radial-gradient(at 0% 0%, hsla(253,16%,95%,1) 0, transparent 50%), 
        radial-gradient(at 50% 0%, hsla(225,39%,95%,1) 0, transparent 50%), 
        radial-gradient(at 100% 0%, hsla(339,49%,95%,1) 0, transparent 50%);
    background-size: 100% 100%;
    background-attachment: fixed;
    font-family: 'Inter', sans-serif;
    color: #1e293b;
}

/* ---------------- CONTAINER with Glassmorphism ---------------- */
.doc-container {
    max-width: 850px;
    margin: 60px auto 100px auto;
    
    /* Light Glass Styles */
    background: rgba(255, 255, 255, 0.7); 
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.5);
    
    padding: 80px 100px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.05);
    border-radius: 24px;
    position: relative;
    border-top: 1px solid rgba(0,0,0,0.05); 
}

/* ---------------- TYPOGRAPHY ---------------- */
.doc-title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 10px;
    text-align: center;
    color: #111827; /* Dark title */
}

.doc-meta {
    text-align: center;
    color: #64748b;
    font-size: 14px;
    font-style: italic;
    margin-bottom: 60px;
    padding-bottom: 30px;
    border-bottom: 1px solid rgba(0,0,0,0.1);
}

.section-title {
    font-size: 18px;
    font-weight: 700;
    color: #334155; /* Dark grey for headers */
    margin-top: 40px;
    margin-bottom: 15px;
    text-transform: uppercase;
    letter-spacing: 1px;
    display: flex;
    align-items: center;
}

.section-number {
    display: inline-block;
    width: 28px;
    height: 28px;
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 50%;
    text-align: center;
    line-height: 28px;
    font-size: 13px;
    font-weight: 700;
    margin-right: 15px;
    box-shadow: 0 4px 10px rgba(37, 99, 235, 0.2);
}

p.content-text {
    font-size: 16px;
    line-height: 1.8;
    color: #475569; /* Dark readable text */
    margin-bottom: 20px;
    font-weight: 300;
}

ul {
    margin-bottom: 25px;
    padding-left: 20px;
}

li {
    margin-bottom: 10px;
    color: #475569;
    font-size: 15px;
    line-height: 1.7;
}

strong {
    font-weight: 700;
    color: #0f172a; /* Black for emphasis */
}

a {
    color: #2563eb;
    text-decoration: none;
    font-weight: 600;
    transition: 0.2s;
}

a:hover {
    color: #1d4ed8;
    text-decoration: underline;
}

.brand {
    font-size: 24px;
    font-weight: 800;
    background: linear-gradient(135deg, #2563eb, #9333ea);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.5px;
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

# ---------------- CONTENT ----------------
st.markdown("""
<div class="doc-container">

<div class="doc-title">Privacy Policy</div>
<div class="doc-meta">Last Updated: February 10, 2026</div>

<p class="content-text">
At AutoEDA, we value your privacy. This policy outlines how we handle your data, ensuring transparency and security throughout your experience on our platform. By using our services, you agree to the collection and use of information in accordance with this policy.
</p>

<!-- 1. Data Collected -->
<div class="section-title"><span class="section-number">1</span>Data We Collect</div>
<p class="content-text">
We collect minimal data to provide our services efficiently.
</p>
<ul>
<li><strong>Uploaded Datasets:</strong> The CSV files you voluntarily upload for analysis.</li>
<li><strong>Usage Data:</strong> Anonymous metrics on how the site is accessed (e.g., browser type, session duration).</li>
<li><strong>Device Information:</strong> Basic diagnostic info about the device used to access the platform.</li>
</ul>

<!-- 2. How Data is Used -->
<div class="section-title"><span class="section-number">2</span>How We Use Your Data</div>
<p class="content-text">
The data collected is used strictly for the following purposes:
</p>
<ul>
<li><strong>Analysis:</strong> Processing your datasets to generate statistical insights and visualizations.</li>
<li><strong>Improvement:</strong> Enhancing the performance, stability, and features of AutoEDA.</li>
<li><strong>Security:</strong> Monitoring for potential threats or abuse of the platform.</li>
</ul>

<!-- 3. Storage & Retention -->
<div class="section-title"><span class="section-number">3</span>Data Storage & Retention</div>
<div style="background:#f0f9ff; border-left:4px solid #0ea5e9; padding:20px; margin-bottom:25px; border-radius:4px;">
<p class="content-text" style="margin:0; font-size:15px; color:#0369a1;">
<strong>Important:</strong> We operate with a strict temporary processing model. Your uploaded datasets are processed <strong>in-memory (RAM)</strong> only.
</p>
</div>
<p class="content-text">
We do <strong>not</strong> permanently store, archive, or save your uploaded files on our servers. Once your session ends (you close the tab or refresh), your data is automatically and permanently flushed from our volatile memory.
</p>

<!-- 4. Third-Party Services -->
<div class="section-title"><span class="section-number">4</span>Third-Party Services</div>
<p class="content-text">
We may use trusted third-party services to facilitate our Service:
</p>
<ul>
<li><strong>Hosting:</strong> Cloud infrastructure providers (e.g., Streamlit Cloud, AWS) to run the application.</li>
<li><strong>Analytics:</strong> Anonymous usage tracking tools to improve user experience.</li>
</ul>
<p class="content-text">
We do not sell, trade, or rent your personal data to advertisers.
</p>

<!-- 5. Data Protection -->
<div class="section-title"><span class="section-number">5</span>Data Protection</div>
<p class="content-text">
We implement industry-standard security measures to protect your data during transmission and processing, including HTTPS encryption. However, no method of transmission over the internet is 100% secure, so absolute security cannot be guaranteed.
</p>

<!-- 6. User Rights -->
<div class="section-title"><span class="section-number">6</span>Your Rights</div>
<p class="content-text">
You have the right to request information about the data we have collected, request deletion of any personal data, and contact us with concerns.
</p>

<!-- 7. Contact -->
<div class="section-title"><span class="section-number">7</span>Contact Us</div>
<p class="content-text">
If you have any questions about this Privacy Policy, please reach out to us:
<br>
<a href="mailto:privacy@autoeda.com">privacy@autoeda.com</a>
</p>

<div style="margin-top:80px; text-align:center; color:#94a3b8; font-size:12px; font-family:'Inter',sans-serif;">
© 2026 AutoEDA Inc. All rights reserved.
</div>

</div>
""", unsafe_allow_html=True)