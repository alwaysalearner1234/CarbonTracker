import streamlit as st

st.title("🌱 GreenLife AI")

travel = st.number_input("Daily travel distance (km)", 0)

if st.button("Calculate"):
    co2 = travel * 0.12
    st.success(f"Estimated CO₂: {co2:.2f} kg/day")

    if travel > 20:
        st.info("Try public transport 2 days/week to reduce emissions.")