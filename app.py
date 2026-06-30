import streamlit as st
import time

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Arhaan Web Hub v2",
    page_icon="🌐",
    layout="wide"
)

# ----------------------------
# STYLE (DASHBOARD LOOK)
# ----------------------------
st.markdown("""
    <style>
        .main {
            background-color: #0b1220;
        }
        .title {
            font-size: 36px;
            font-weight: bold;
            color: #00ffe1;
        }
        .card {
            background: rgba(255,255,255,0.05);
            padding: 15px;
            border-radius: 12px;
            margin-bottom: 10px;
        }
        .small {
            color: #94a3b8;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------------
# SIDEBAR MENU
# ----------------------------
st.sidebar.title("🌐 Arhaan Web Hub v2")
menu = st.sidebar.radio(
    "Navigate",
    ["🏠 Dashboard", "🧮 Calculator", "📋 To-Do", "📝 Notes", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.caption("⚡ Built with Streamlit")

# ----------------------------
# SESSION STATES
# ----------------------------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "notes" not in st.session_state:
    st.session_state.notes = ""

# ----------------------------
# DASHBOARD
# ----------------------------
if menu == "🏠 Dashboard":
    st.markdown('<div class="title">🌐 Dashboard</div>', unsafe_allow_html=True)
    st.write("Welcome to your upgraded web hub 🚀")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="card">📋 Tasks<br><span class="small">Manage your to-do list</span></div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">🧮 Calculator<br><span class="small">Basic math tool</span></div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="card">📝 Notes<br><span class="small">Write and save notes</span></div>', unsafe_allow_html=True)

# ----------------------------
# CALCULATOR
# ----------------------------
elif menu == "🧮 Calculator":
    st.title("🧮 Calculator")

    num1 = st.number_input("First number")
    num2 = st.number_input("Second number")

    op = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):
        if op == "Add":
            result = num1 + num2
        elif op == "Subtract":
            result = num1 - num2
        elif op == "Multiply":
            result = num1 * num2
        else:
            result = num1 / num2 if num2 != 0 else "Error"

        st.success(f"Result: {result}")

# ----------------------------
# TO-DO LIST
# ----------------------------
elif menu == "📋 To-Do":
    st.title("📋 To-Do List")

    task = st.text_input("Enter new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)

    st.subheader("Your Tasks")

    for i, t in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.write(f"{i+1}. {t}")
        with col2:
            if st.button("❌", key=f"del{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()

# ----------------------------
# NOTES APP
# ----------------------------
elif menu == "📝 Notes":
    st.title("📝 Notes App")

    text = st.text_area("Write your notes here", height=200)

    if st.button("Save Notes"):
        st.session_state.notes = text
        st.success("Notes saved!")

    st.subheader("Saved Notes")
    st.write(st.session_state.notes if st.session_state.notes else "No notes yet.")

# ----------------------------
# ABOUT
# ----------------------------
elif menu == "ℹ️ About":
    st.title("ℹ️ About")

    st.write("""
    🌐 Arhaan Web Hub v2  
    - Multi-tool web dashboard  
    - Built using Streamlit only  
    - No AI or external modules  
    - Beginner-friendly but professional structure  
    """)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("⚡ Developed by Arhaan")
