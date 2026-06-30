import streamlit as st
import time

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Arhaan Web Hub",
    page_icon="🌐",
    layout="centered"
)

# ----------------------------
# CUSTOM STYLE
# ----------------------------
st.markdown("""
    <style>
        .title {
            text-align: center;
            font-size: 40px;
            font-weight: bold;
            color: #00ffe1;
        }
        .subtitle {
            text-align: center;
            color: #94a3b8;
        }
        .box {
            background: rgba(255,255,255,0.05);
            padding: 20px;
            border-radius: 15px;
            margin-top: 15px;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown('<div class="title">🌐 Arhaan Web Hub</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Simple Multi-Tool Website (No AI, No extra modules)</div>', unsafe_allow_html=True)

st.markdown("---")

# ----------------------------
# MENU
# ----------------------------
menu = st.selectbox(
    "Choose a section",
    ["🏠 Home", "🧮 Calculator", "📋 To-Do List", "ℹ️ About"]
)

# ----------------------------
# HOME PAGE
# ----------------------------
if menu == "🏠 Home":
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Welcome 👋")
    st.write("This is a simple Streamlit website with multiple tools.")
    st.write("No AI, no external libraries — only Streamlit core features.")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# CALCULATOR PAGE
# ----------------------------
elif menu == "🧮 Calculator":
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Basic Calculator")

    num1 = st.number_input("Enter first number")
    num2 = st.number_input("Enter second number")

    operation = st.selectbox("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):
        if operation == "Add":
            result = num1 + num2
        elif operation == "Subtract":
            result = num1 - num2
        elif operation == "Multiply":
            result = num1 * num2
        else:
            result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

        st.success(f"Result: {result}")

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# TO-DO LIST PAGE
# ----------------------------
elif menu == "📋 To-Do List":
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Your Tasks")

    if "tasks" not in st.session_state:
        st.session_state.tasks = []

    task = st.text_input("Add a new task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)
            st.success("Task added!")

    if st.session_state.tasks:
        for i, t in enumerate(st.session_state.tasks):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"{i+1}. {t}")
            with col2:
                if st.button(f"❌ Remove {i}", key=i):
                    st.session_state.tasks.pop(i)
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# ABOUT PAGE
# ----------------------------
elif menu == "ℹ️ About":
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("About This App")
    st.write("✔ Built using Streamlit")
    st.write("✔ No AI features")
    st.write("✔ No external modules required beyond Streamlit")
    st.write("✔ Simple interactive tools website")
    st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("⚡ Developed by Arhaan")
