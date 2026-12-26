import streamlit as st

st.title("SahiAsana 🧘")
st.write("Yoga posture detection and correction")

name = st.text_input("What is your name?")
pose = st.selectbox("Choose a pose", ["Tree", "Mountain", "Cobra"])

if st.button("Start"):
    st.success(f"Hello {name}, let's practise {pose} Pose!")