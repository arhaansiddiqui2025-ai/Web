import streamlit as st

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Arhaan Web Tool",
    page_icon="🌐",
    layout="wide"
)

# ----------------------------
# PREMIUM DARK GLASS SYSTEM UI
# ----------------------------
st.markdown("""
<style>

/* Deep dark background */
.main {
    background: radial-gradient(circle at top, #0a0f1c, #000000);
}

/* Main title */
.title {
    font-size: 54px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    text-shadow: 0px 0px 25px rgba(0,255,255,0.15);
}

/* Subtitle */
.subtitle {
    color: rgba(255,255,255,0.65);
    font-size: 16px;
    margin-bottom: 25px;
}

/* Glass card (premium frosted effect) */
.card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border-radius: 22px;
    padding: 24px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.7);
    transition: all 0.25s ease;
}

/* Hover lift effect */
.card:hover {
    transform: translateY(-7px) scale(1.02);
    border: 1px solid rgba(0,255,255,0.25);
    box-shadow: 0 25px 80px rgba(0,255,255,0.12);
}

/* Sidebar premium dark panel */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #05070d, #0a0f1c);
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Buttons */
.stButton > button {
    background: rgba(255,255,255,0.07);
    color: white;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.12);
    padding: 10px 16px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: rgba(0,255,255,0.18);
    border: 1px solid rgba(0,255,255,0.35);
    transform: scale(1.05);
}

/* Inputs */
input, textarea {
    background-color: rgba(255,255,255,0.04) !important;
    color: white !important;
    border-radius: 14px !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
}

/* Divider */
hr {
    border: none;
    height: 1px;
    background: rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# SESSION STATE
# ----------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ----------------------------
# SIDEBAR NAV
# ----------------------------
st.sidebar.title("🌐 Arhaan Web Tool")

menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Dashboard", "🧮 Calculator", "📋 Task Manager", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Premium Glass UI System")

# ----------------------------
# DASHBOARD
# ----------------------------
if menu == "🏠 Dashboard":

    st.markdown('<div class="title">Arhaan Web Tool</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">A premium modern dashboard experience</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            ⚡ High Performance<br>
            <span style="color:rgba(255,255,255,0.6)">Optimized UI rendering system</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            🎨 Clean Interface<br>
            <span style="color:rgba(255,255,255,0.6)">Minimal and modern layout system</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            🚀 Smart Layout<br>
            <span style="color:rgba(255,255,255,0.6)">Structured dashboard workflow</span>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# CALCULATOR
# ----------------------------
elif menu == "🧮 Calculator":

    st.markdown('<div class="title">Calculator</div>', unsafe_allow_html=True)

    a = st.number_input("First value")
    b = st.number_input("Second value")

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
            Result: <b style="color:#00ffe1">{r}</b>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# TASK MANAGER
# ----------------------------
elif menu == "📋 Task Manager":

    st.markdown('<div class="title">Task Manager</div>', unsafe_allow_html=True)

    task = st.text_input("Add new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)

    for i, t in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([5, 1])

        with col1:
            st.markdown(f"""
            <div class="card">
                ✔ {t}
            </div>
            """, unsafe_allow_html=True)

        with col2:
            if st.button("❌", key=f"del{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

# ----------------------------
# ABOUT
# ----------------------------
elif menu == "ℹ️ About":

    st.markdown('<div class="title">About</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        🌐 <b>Arhaan Web Tool v7</b><br><br>
        ✔ Premium glass-style UI system<br>
        ✔ High-end dashboard layout<br>
        ✔ Smooth interactive components<br>
        ✔ Lightweight Streamlit architecture<br>
        ✔ Designed for production-level feel
    </div>
    """)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("Developed by Arhaan")
