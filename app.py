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
# APPLE STYLE DARK GLASS UI
# ----------------------------
st.markdown("""
<style>

/* Background */
.main {
    background: radial-gradient(circle at top, #111827, #000000);
}

/* Title */
.title {
    font-size: 44px;
    font-weight: 700;
    color: #f5f5f7;
    letter-spacing: -1px;
}

/* Subtitle */
.subtitle {
    color: rgba(255,255,255,0.6);
    font-size: 16px;
    margin-bottom: 25px;
}

/* Glass Card */
.card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.1);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    transition: 0.25s ease;
}

/* Hover */
.card:hover {
    transform: scale(1.02);
    border: 1px solid rgba(0,255,255,0.2);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0a0a0a;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Buttons */
.stButton > button {
    background: rgba(255,255,255,0.08);
    color: white;
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.15);
    padding: 8px 14px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: rgba(0,255,255,0.15);
    border: 1px solid rgba(0,255,255,0.3);
}

/* Inputs */
input, textarea {
    background-color: rgba(255,255,255,0.05) !important;
    color: white !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# SESSION STATE
# ----------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.title("🌐 Arhaan Web Tool")
menu = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "🧮 Calculator", "📋 Tasks", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.caption("🍎 Apple Glass UI Edition")

# ----------------------------
# HOME
# ----------------------------
if menu == "🏠 Home":

    st.markdown('<div class="title">Arhaan Web Tool</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">A premium Apple-style glass dashboard</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            🧠 Smart Layout<br>
            <span style="color:rgba(255,255,255,0.6)">Clean dashboard structure</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            ⚡ Fast UI<br>
            <span style="color:rgba(255,255,255,0.6)">Smooth Streamlit experience</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            🍎 Apple Glass Design<br>
            <span style="color:rgba(255,255,255,0.6)">Modern premium look</span>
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
            res = a + b
        elif op == "Subtract":
            res = a - b
        elif op == "Multiply":
            res = a * b
        else:
            res = a / b if b != 0 else "Error"

        st.markdown(f"""
        <div class="card">
            Result: <b>{res}</b>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# TASKS
# ----------------------------
elif menu == "📋 Tasks":

    st.markdown('<div class="title">Task Manager</div>', unsafe_allow_html=True)

    task = st.text_input("Add new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)

    for i, t in enumerate(st.session_state.tasks):
        st.markdown(f"""
        <div class="card">
            ✔ {t}
        </div>
        """, unsafe_allow_html=True)

        if st.button("Remove", key=i):
            st.session_state.tasks.pop(i)
            st.rerun()

# ----------------------------
# ABOUT
# ----------------------------
elif menu == "ℹ️ About":

    st.markdown('<div class="title">About</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        🌐 <b>Arhaan Web Tool</b><br><br>
        🍎 Apple Glass UI Design<br>
        ⚡ Built with Streamlit only<br>
        🧠 Simple + Clean + Fast<br>
        🚀 Designed for portfolio use
    </div>
    """, unsafe_allow_html=True)
