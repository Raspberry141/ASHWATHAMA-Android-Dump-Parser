import streamlit as st
import os

st.title("🔥 ASHWATHAMA - Android Dump Parser")

if st.button("List Installed Packages (ADB)"):
    result = os.popen("adb shell pm list packages -f").read()
    st.text_area("Installed Packages", result, height=500)