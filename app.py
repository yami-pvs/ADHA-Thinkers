import streamlit as st
import json
import os

from core.motivation import calculate_level
from ui.animations import animation_css

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="SkillGap AI - Universal",
    layout="wide"
)

# ================= SESSION STATE =================
if "current_user" not in st.session_state:
    st.session_state.current_user = None

if "analyze_mode" not in st.session_state:
    st.session_state.analyze_mode = False

if "user_skills" not in st.session_state:
    st.session_state.user_skills = {}   # skill -> level

# ================= DATA HELPERS =================
DATA_PATH = "data/users.json"

def load_users():
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(DATA_PATH, "w") as f:
        json.dump(users, f, indent=4)

# ================= HEADER =================
st.markdown("""
<h1 style='text-align:center;'>🌍 SkillGap AI</h1>
<p style='text-align:center; font-size:18px;'>
Personalized Career Guidance for Everyone
</p>
<hr>
""", unsafe_allow_html=True)

# ================= SIDEBAR LOGIN =================
with st.sidebar:
    st.header("👤 User Login")

    name_input = st.text_input("Full Name")
    login = st.button("🔐 Login / Continue")

    if login:
        if name_input.strip() == "":
            st.error("Please enter your name")
        else:
            st.session_state.current_user = name_input
            st.success(f"Welcome back, {name_input} 👋")

if not st.session_state.current_user:
    st.info("👈 Please login from the sidebar to continue")
    st.stop()

name = st.session_state.current_user

# ================= MAIN =================
st.subheader("🎯 Skill Gap Analysis")

target_role = st.selectbox(
    "Select Target Role",
    ["Data Analyst", "ML Engineer"]
)

if st.button("🔍 Analyze Skill Gap"):
    st.session_state.analyze_mode = True

# ================= ANALYZE MODE =================
if st.session_state.analyze_mode:

    users = load_users()

    if name not in users:
        users[name] = {
            "completed_skills": {},
            "level": "Beginner",
            "streak": 1
        }

    # 🔒 SAFE LOAD
    saved_skills = users[name].get("completed_skills", {})
    if isinstance(saved_skills, list):
        saved_skills = {}

    st.session_state.user_skills = saved_skills

    # Load jobs
    with open("data/jobs.json") as f:
        jobs = json.load(f)

    required_skills = jobs["India"][target_role]

    # ================= SKILL ANALYSIS =================
    st.markdown("## 🎯 Skill Analysis")
    st.write("Select skills you know and your level")

    LEVEL_POINTS = {
        "Beginner": 1,
        "Intermediate": 2,
        "Advanced": 3
    }

    for skill in required_skills:
        col1, col2 = st.columns([2, 1])

        with col1:
            knows = st.checkbox(
                skill,
                value=(skill in st.session_state.user_skills),
                key=f"chk_{skill}"
            )

        with col2:
            level = st.selectbox(
                "Level",
                ["Beginner", "Intermediate", "Advanced"],
                index=1,
                key=f"lvl_{skill}",
                disabled=not knows
            )

        if knows:
            st.session_state.user_skills[skill] = level
        else:
            st.session_state.user_skills.pop(skill, None)

    # ================= CORE LOGIC =================
    missing_skills = [
        s for s in required_skills
        if s not in st.session_state.user_skills
    ]

    max_points = len(required_skills) * 3
    user_points = sum(
        LEVEL_POINTS[level]
        for level in st.session_state.user_skills.values()
    )

    readiness = int((user_points / max_points) * 100)

    # ================= DASHBOARD =================
    st.markdown("## 📊 Your Progress")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("🎯 Readiness", f"{readiness}%")

    with c2:
        st.metric("💪 Strengths", len(st.session_state.user_skills))

    with c3:
        st.metric("📌 Focus Areas", len(missing_skills))

    # ================= LEARNING PATH =================
    st.markdown("## 📚 Learning Path")

    with open("data/resources.json") as f:
        resources = json.load(f)

    recommendations = []

    for skill in missing_skills:
        skill_key = skill.lower()   # 🔥 FIX

        if skill_key in resources:
            for item in resources[skill_key]:
                recommendations.append({
                    "skill": skill,
                    "title": item,
                    "link": "#"
                })
    for rec in recommendations:
        st.markdown(f"""
    <div class="card">
      <h4>📘 {rec['skill']}</h4>
      <p><b>{rec['title']}</b></p>
    </div>
    """, unsafe_allow_html=True)


    st.markdown(animation_css(), unsafe_allow_html=True)

    if not missing_skills:
        st.success("🎉 You are job‑ready for this role!")
    elif not recommendations:
        st.warning("⚠️ No learning resources found for the missing skills yet.")
    else:
        for rec in recommendations:
            st.markdown(f"""
            <div class="card">
                <h4>📘 {rec['skill']}</h4>
                <p><b>{rec['title']}</b></p>
                <a href="{rec['link']}" target="_blank">▶ Learn</a>
            </div>
            """, unsafe_allow_html=True)

    # ================= SAVE PROGRESS =================
    users[name]["completed_skills"] = st.session_state.user_skills
    users[name]["level"] = calculate_level(readiness)

    save_users(users)
