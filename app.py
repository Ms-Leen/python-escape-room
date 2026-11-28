
import streamlit as st

st.set_page_config(
    page_title="Python Escape Room",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 PYTHON ESCAPE ROOM")

st.subheader("The Lost Code")
st.write(
    "Welcome, Agent! Your mission is to escape "
    "the digital laboratory by solving Python puzzles."
)

st.markdown("---")

st.header("🕵️ Agent Registration")

student_name = st.text_input(
    "Enter your name:"
)

if st.button("START MISSION"):
    if student_name.strip():
        st.session_state.student_name = student_name
        st.session_state.started = True
        st.success(
            f"Welcome, Agent {student_name}!"
        )
    else:
        st.warning("Please enter your name first.")

if st.session_state.get("started", False):
    st.markdown("---")
    st.header("Choose your first mission")
    st.info("🔒 Variable Vault is waiting for you!")
