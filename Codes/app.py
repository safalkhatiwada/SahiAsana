import re
import time
import streamlit as st
import pandas as pd

# --- Page Config ---
st.set_page_config(page_title="SahiAsana 🧘", page_icon="🧘", layout="centered")

# --- Initialize Session State ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_email" not in st.session_state:
    st.session_state.user_email = ""
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "selected_pose" not in st.session_state:
    st.session_state.selected_pose = "Tree"
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "history" not in st.session_state:
    # Temporary in-memory database of past sessions
    st.session_state.history = []

# --- Helper ---
def is_valid_email(email: str) -> bool:
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email))

# --- View 1: Auth / Login Page ---
def auth_view():
    st.title("SahiAsana 🧘")
    st.subheader("Yoga Posture Detection & Correction")
    st.write("Sign in with your email to start tracking your practice.")

    with st.form("login_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        submitted = st.form_submit_button("Verify & Continue")

        if submitted:
            if not name.strip():
                st.error("Please enter your name.")
            elif not is_valid_email(email):
                st.error("Please enter a valid email address (e.g., name@example.com).")
            else:
                st.session_state.logged_in = True
                st.session_state.user_name = name.strip()
                st.session_state.user_email = email.strip()
                st.rerun()

# --- View 2: Main Dashboard ---
def dashboard_view():
    # Sidebar for navigation & logout
    with st.sidebar:
        st.write(f"Welcome, **{st.session_state.user_name}**")
        st.caption(st.session_state.user_email)
        page = st.radio("Menu", ["Practice", "History"])
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.start_time = None
            st.rerun()

    if page == "Practice":
        st.title("🧘 Practice Session")
        poses = ["Tree", "Mountain", "Cobra"]
        st.session_state.selected_pose = st.selectbox(
            "Choose a pose to practice",
            poses,
            index=poses.index(st.session_state.selected_pose),
        )

        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            if st.button("▶️ Start Timer", use_container_width=True):
                st.session_state.start_time = time.time()
                st.rerun()
        with col2:
            if st.button("⏹️ Stop & Save Session", use_container_width=True):
                if st.session_state.start_time is not None:
                    duration = round(time.time() - st.session_state.start_time, 1)
                    st.session_state.history.append({
                        "Date": time.strftime("%Y-%m-%d %H:%M"),
                        "Pose": st.session_state.selected_pose,
                        "Duration (sec)": duration,
                        "Status": "Completed",
                    })
                    st.session_state.start_time = None
                    st.success(f"Saved! You practiced {st.session_state.selected_pose} Pose for {duration} seconds.")
                else:
                    st.warning("Start the timer first.")

        # Live status indicator
        if st.session_state.start_time is not None:
            elapsed = round(time.time() - st.session_state.start_time, 1)
            st.info(f"⏱️ Practicing **{st.session_state.selected_pose} Pose**... (Started. Elapsed: {elapsed}s — click Stop & Save when done)")
            # Placeholder for your camera / pose detection model
            st.caption("Camera / Pose detection feed will go here.")

    elif page == "History":
        st.title("📊 Practice History")
        if st.session_state.history:
            df = pd.DataFrame(st.session_state.history)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No sessions recorded yet. Go to **Practice** to complete your first pose!")

# --- App Router ---
if not st.session_state.logged_in:

    auth_view()
else:
    dashboard_view()