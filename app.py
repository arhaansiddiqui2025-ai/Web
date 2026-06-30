import streamlit as st
import json
import os

# ----------------------------
# DATA FILE
# ----------------------------
FILE = "data.json"

def load():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {"tasks": []}

def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

data = load()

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
# PREMIUM GLASS UI
# ----------------------------
st.markdown("""
<style>

.main {
    background: radial-gradient(circle at top, #0a0f1c, #000000);
    color: white;
}

.title {
    font-size: 46px;
    font-weight: 800;
    color: white;
    text-shadow: 0 0 20px rgba(0,255,255,0.15);
}

.subtitle {
    color: rgba(255,255,255,0.6);
    margin-bottom: 20px;
}

.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(18px);
    border-radius: 16px;
    padding: 16px;
    margin: 10px 0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
}

button {
    border-radius: 10px !important;
}

section[data-testid="stSidebar"] {
    background: #05070d;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.title("🌐 Arhaan Web Tool")

menu = st.sidebar.radio(
    "Menu",
    ["🏠 Dashboard", "📋 Tasks", "🧮 Calculator", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Mini Pro Glass Edition")

# ----------------------------
# DASHBOARD
# ----------------------------
if menu == "🏠 Dashboard":

    st.markdown('<div class="title">Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Compact SaaS-style control panel</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="card">
            📋 Total Tasks<br><h2>{len(st.session_state.tasks)}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            ⚡ Status<br><h2>Active</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            🚀 Mode<br><h2>Pro</h2>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# TASK MANAGER
# ----------------------------
elif menu == "📋 Tasks":

    st.markdown('<div class="title">Tasks</div>', unsafe_allow_html=True)

    task = st.text_input("Add task")

    if st.button("Add"):
        if task:
            st.session_state.tasks.append(task)
            save({"tasks": st.session_state.tasks})

    for i, t in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([6, 1])

        with col1:
            st.markdown(f"""
            <div class="card">✔ {t}</div>
            """, unsafe_allow_html=True)

        with col2:
            if st.button("❌", key=f"d{i}"):
                st.session_state.tasks.pop(i)
                save({"tasks": st.session_state.tasks})
                st.rerun()

# ----------------------------
# CALCULATOR
# ----------------------------
elif menu == "🧮 Calculator":

    st.markdown('<div class="title">Calculator</div>', unsafe_allow_html=True)

    a = st.number_input("A")
    b = st.number_input("B")

    op = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):

        if op == "Add":
            r = a + b
        elif op == "Subtract":
            r = a - b
        elif op == "Multiply":
            r = a * b
        else:
            r = a / b if b != 0 else "Error"

        st.markdown(f"""
        <div class="card">
            Result: <h2>{r}</h2>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# ABOUT
# ----------------------------
elif menu == "ℹ️ About":

    st.markdown('<div class="title">About</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        🌐 Arhaan Web Tool Mini Pro<br><br>
        ✔ Glass UI design<br>
        ✔ Dashboard + tools system<br>
        ✔ Local data storage<br>
        ✔ Lightweight and fast<br>
        ✔ Built for learning + portfolio
    </div>
    """, unsafe_allow_html=True)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("Developed by Arhaan")
