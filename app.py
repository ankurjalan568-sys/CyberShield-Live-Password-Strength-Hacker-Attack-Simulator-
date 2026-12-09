import streamlit as st
import plotly.graph_objects as go
import re

st.set_page_config(page_title="CyberShield Simulator", page_icon="🛡️", layout="wide")

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0d1117 0%, #161b22 100%);
        color: #58a6ff;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🛡️ CyberShield: Password Strength & Hacker Attack Simulator")
st.write("Test how long a supercomputer would take to crack your password using brute-force attacks.")

password = st.text_input("🔐 Enter a test password to analyze:", value="India@2026", type="default")

# Analyze character pool
pool_size = 0
if re.search(r"[a-z]", password): pool_size += 26
if re.search(r"[A-Z]", password): pool_size += 26
if re.search(r"[0-9]", password): pool_size += 10
if re.search(r"[^a-zA-Z0-9]", password): pool_size += 32

length = len(password)
combinations = pool_size ** length if length > 0 else 0
guesses_per_sec = 100_000_000_000  # 100 Billion guesses/sec (Supercomputer)
seconds_to_crack = combinations / guesses_per_sec if combinations > 0 else 0

# Format Time
if seconds_to_crack < 1:
    crack_time = "Instantly (< 1 sec) 💀"
    score = 10
    bar_color = "#FF4B4B"
elif seconds_to_crack < 3600:
    crack_time = f"{int(seconds_to_crack / 60)} Minutes ⚠️"
    score = 35
    bar_color = "#FFA500"
elif seconds_to_crack < 86400 * 365:
    crack_time = f"{int(seconds_to_crack / 86400)} Days 🟡"
    score = 65
    bar_color = "#F4D03F"
else:
    years = int(seconds_to_crack / (86400 * 365))
    crack_time = f"{years:,}+ Years 🛡️" if years < 1_000_000 else "Millions of Years 🔒"
    score = 98
    bar_color = "#2ECC71"

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Security Analysis")
    st.metric("Estimated Time to Crack", crack_time)
    st.metric("Password Length", f"{length} Characters")
    st.metric("Total Possible Combinations", f"{combinations:.2e}")
    
    st.subheader("✅ Security Checklist")
    st.write("✔️ Uppercase Letters (A-Z)" if re.search(r"[A-Z]", password) else "❌ Add Uppercase Letters (A-Z)")
    st.write("✔️ Lowercase Letters (a-z)" if re.search(r"[a-z]", password) else "❌ Add Lowercase Letters (a-z)")
    st.write("✔️ Numbers (0-9)" if re.search(r"[0-9]", password) else "❌ Add Numbers (0-9)")
    st.write("✔️ Special Symbols (@, #, $)" if re.search(r"[^a-zA-Z0-9]", password) else "❌ Add Special Symbols (@, #, $)")

with col2:
    st.subheader("🎯 Cyber Strength Gauge")
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={'text': "Security Score (out of 100)", 'font': {'color': 'white'}},
        number={'font': {'color': 'white'}},
        gauge={
            'axis': {'range': list((0, 100)), 'tickcolor': "white"},
            'bar': {'color': bar_color},
            'bgcolor': "rgba(255,255,255,0.1)",
            'steps': [
                {'range': list((0, 40)), 'color': "rgba(255, 75, 75, 0.2)"},
                {'range': list((40, 75)), 'color': "rgba(244, 208, 63, 0.2)"},
                {'range': list((75, 100)), 'color': "rgba(46, 204, 113, 0.2)"}
            ]
        }
    ))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font=dict(color="white"), height=380)
    st.plotly_chart(fig, use_container_width=True)
