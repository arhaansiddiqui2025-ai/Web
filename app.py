import streamlit as st
import json
import os

# ----------------------------
# FILE STORAGE
# ----------------------------
DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"tasks": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

data = load_data()

if "tasks" not in st.session_state:
    st.session_state.tasks = data["tasks"]

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Arhaan Web Tool",
    page_icon="🌐",
    layout="wide"
)

# ----------------------------
# GLOBAL UI STYLE
# ----------------------------
st.markdown("""
<style>

.main {
    background: radial-gradient(circle at top, #070b14, #000000);
}

/* Title */
.title {
    font-size: 52px;
    font-weight: 800;
    color: #ffffff;
    text-shadow: 0 0 25px rgba(0,255,255,0.12);
}

.subtitle {
    color: rgba(255,255,255,0.6);
}

/* Glass cards */
.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(24px);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.6);
    transition: 0.2s;
}

.card:hover {
    transform: translateY(-6px);
    border: 1px solid rgba(0,255,255,0.25);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #05070d, #0a0f1c);
}

/* Buttons */
.stButton > button {
    background: rgba(255,255,255,0.06);
    color: white;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.12);
}

.stButton > button:hover {
    background: rgba(0,255,255,0.15);
    border: 1px solid rgba(0,255,255,0.3);
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# SIDEBAR NAVIGATION
# ----------------------------
st.sidebar.title("🌐 Arhaan Web Tool")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Dashboard", "📋 Tasks", "📊 Analytics", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Final SaaS Product Version")

# ----------------------------
# DASHBOARD
# ----------------------------
if page == "🏠 Dashboard":

    st.markdown('<div class="title">Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Final SaaS-style control panel</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="card">
            📋 Total Tasks<br>
            <h2>{len(st.session_state.tasks)}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            ⚡ System Status<br>
            <h2>Active</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            🚀 Performance<br>
            <h2>Optimized</h2>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# TASK MANAGER
# ----------------------------
elif page == "📋 Tasks":

    st.markdown('<div class="title">Task Manager</div>', unsafe_allow_html=True)

    task = st.text_input("Add new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)
            save_data({"tasks": st.session_state.tasks})

    for i, t in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([5, 1])

        with col1:
            st.markdown(f"""
            <div class="card">✔ {t}</div>
            """, unsafe_allow_html=True)

        with col2:
            if st.button("Delete", key=i):
                st.session_state.tasks.pop(i)
                save_data({"tasks": st.session_state.tasks})
                st.rerun()

# ----------------------------
# ANALYTICS
# ----------------------------
elif page == "📊 Analytics":

    st.markdown('<div class="title">Analytics</div>', unsafe_allow_html=True)

    total = len(st.session_state.tasks)
    completed = max(0, total - 1)

    st.markdown(f"""
    <div class="card">
        📊 Task Overview<br><br>
        Total Tasks: <b>{total}</b><br>
        Active Tasks: <b>{total}</b><br>
        Completed (demo): <b>{completed}</b>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------
# ABOUT
# ----------------------------
elif page == "ℹ️ About":

    st.markdown('<div class="title">About</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        🌐 <b>Arhaan Web Tool v8 (Final Product)</b><br><br>
        ✔ Multi-page SaaS structure<br>
        ✔ Persistent storage system<br>
        ✔ Dashboard + Analytics system<br>
        ✔ Ultra modern glass UI<br>
        ✔ Production-ready layout design
    </div>
    """)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("Developed by Arhaan")
