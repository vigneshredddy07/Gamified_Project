import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Workforce Engagement Platform", layout="wide")

# ---------------- CSS ---------------- #

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141E30, #243B55);
    color: white;
    animation: fadeIn 1.5s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.glass-card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(15px);
    border-radius: 20px;
    padding: 25px;
    border: 1px solid rgba(255,255,255,0.2);
    transition: 0.4s;
}

.glass-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 15px 30px rgba(0,0,0,0.4);
}

.title-glow {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
    color: #00f2ff;
}

.float {
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
    100% { transform: translateY(0px); }
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ---------------- #

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "role" not in st.session_state:
    st.session_state.role = None

users = {
    "employee": {"password": "1234", "role": "Employee"},
    "manager": {"password": "admin123", "role": "Manager"}
}

# ---------------- LOGIN ---------------- #

if not st.session_state.logged_in:

    st.title("🔐 Login - Workforce Engagement Platform")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.role = users[username]["role"]
            st.rerun()
        else:
            st.error("Invalid Credentials")

    st.stop()

# ---------------- LOGOUT ---------------- #

st.sidebar.write(f"Logged in as: {st.session_state.role}")
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ---------------- TITLE ---------------- #

st.markdown("<div class='title-glow'>AI-Driven Workforce Engagement & Performance Intelligence System</div>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

st.subheader("📌 Executive Summary")
st.write("Gamified KPI dashboard with predictive analytics and AI-driven insights.")

# ---------------- LOAD DATA ---------------- #

df = pd.read_csv("employee_data.csv")

df["Score"] = (
    (df["Sales Achieved"] / df["Sales Target"]) * 35 +
    (df["Customer Rating"] / 5) * 20 +
    (df["Attendance %"] / 100) * 15 +
    (df["Tasks Completed"] / df["Tasks Completed"].max()) * 10 +
    (df["Projects Completed"] / df["Projects Completed"].max()) * 10 -
    (df["Late Days"] * 2)
)

df["Rank"] = df["Score"].rank(ascending=False)

employee = st.sidebar.selectbox("Select Employee", df["Employee"])
emp = df[df["Employee"] == employee].iloc[0]

# ---------------- KPI CARDS ---------------- #

st.subheader(f"📊 Performance Dashboard - {employee}")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"<div class='glass-card'><h4>Sales Achieved</h4><h2>{emp['Sales Achieved']}</h2></div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='glass-card'><h4>Customer Rating ⭐</h4><h2>{emp['Customer Rating']}</h2></div>", unsafe_allow_html=True)
with col3:
    st.markdown(f"<div class='glass-card'><h4>Attendance %</h4><h2>{emp['Attendance %']}</h2></div>", unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown(f"<div class='glass-card'><h4>Tasks Completed</h4><h2>{emp['Tasks Completed']}</h2></div>", unsafe_allow_html=True)
with col5:
    st.markdown(f"<div class='glass-card'><h4>Projects Completed</h4><h2>{emp['Projects Completed']}</h2></div>", unsafe_allow_html=True)
with col6:
    st.markdown(f"<div class='glass-card'><h4>Incentive ₹</h4><h2>{emp['Incentive ₹']}</h2></div>", unsafe_allow_html=True)

# ---------------- ANIMATED SCORE ---------------- #

score = emp["Score"]
rank = int(emp["Rank"])
progress_value = min(int(score), 100)

st.subheader("🏅 Performance Score")

circle_html = f"""
<div class="float" style="display:flex;justify-content:center;">
<svg width="220" height="220">
<circle cx="110" cy="110" r="90" stroke="#2c5364" stroke-width="15" fill="none"/>
<circle cx="110" cy="110" r="90" stroke="#00f2ff" stroke-width="15"
fill="none" stroke-dasharray="565" stroke-dashoffset="565"
stroke-linecap="round" transform="rotate(-90 110 110)">
<animate attributeName="stroke-dashoffset"
from="565"
to="{565 - (565 * progress_value / 100)}"
dur="1.5s"
fill="freeze"/>
</circle>
<text x="110" y="120" text-anchor="middle" fill="white"
font-size="30" font-weight="bold">{progress_value}%</text>
</svg>
</div>
"""
st.markdown(circle_html, unsafe_allow_html=True)
st.write(f"Rank: {rank}")

# ---------------- SALES GRAPH ---------------- #

st.subheader("📈 Sales Overview")
fig1, ax1 = plt.subplots()
ax1.bar(["Target", "Achieved", "Last Month"],
        [emp["Sales Target"], emp["Sales Achieved"], emp["Last Month Sales"]])
st.pyplot(fig1)

# ---------------- PREDICTION ---------------- #

st.subheader("🔮 Performance Prediction (Next Month)")
predicted_sales = emp["Sales Achieved"] * 1.05
st.write(f"Estimated Next Month Sales: {predicted_sales:.0f}")

# ---------------- KPI PIE ---------------- #

st.subheader("📊 KPI Weight Contribution")
weights = {"Sales":35,"Rating":20,"Attendance":15,"Tasks/Projects":20,"Discipline":10}
fig2, ax2 = plt.subplots()
ax2.pie(weights.values(), labels=weights.keys(), autopct='%1.1f%%')
st.pyplot(fig2)

# ---------------- AI ANALYSIS ---------------- #

st.subheader("🤖 AI Performance Analysis")
analysis = f"""
{employee} achieved {emp['Sales Achieved']} out of {emp['Sales Target']} target.
Rating: {emp['Customer Rating']} | Attendance: {emp['Attendance %']}%.
Overall Score: {score:.2f} | Rank: {rank}.
"""
st.info(analysis)

# ---------------- LEADERBOARD ---------------- #

st.subheader("🏆 Leaderboard")
leaderboard = df.sort_values(by="Score", ascending=False)[
    ["Employee", "Department", "Score"]
]
st.dataframe(leaderboard)

# ---------------- MANAGER SECTION ---------------- #

if st.session_state.role == "Manager":

    st.subheader("🏢 Department Performance Comparison")
    dept_avg = df.groupby("Department")["Score"].mean()
    fig3, ax3 = plt.subplots()
    ax3.bar(dept_avg.index, dept_avg.values)
    st.pyplot(fig3)

    st.subheader("📈 Management Insights")
    avg_score = df["Score"].mean()
    top_performer = df.sort_values("Score", ascending=False).iloc[0]["Employee"]
    st.write(f"Average Organization Score: {avg_score:.2f}")
    st.write(f"Top Performer: {top_performer}")

    st.subheader("📥 Download Report")
    st.download_button(
        label="Download Leaderboard CSV",
        data=leaderboard.to_csv(index=False),
        file_name="leaderboard_report.csv",
        mime="text/csv"
    )