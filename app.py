import streamlit as st
import pandas as pd
import numpy as np
import time

st.set_page_config(page_title="F1 Pdium Predictor", page_icon="🏁")

st.title("🏁 F1 race Winner Predictor")
st.markdown("Select a circuit and grid position to calculate the probability of a race win.")

col1, col2 = st.columns(2)
with col1:
    circuit = st.selectbox("Circuit", ["Monza", "Monaco", "Silverstone", "Spa", "Suzuka"])
with col2:
    grid_pos = st.number_input("Starting Grid Position", min_value=1, max_value=20, value=1)


def calculate_win_probability(track, position):
    base_prob = 100 * np.exp(-0.4 * (position - 1))

    track_difficulty = {
        "Monaco": 1.5,
        "Suzuka": 1.1,
        "Silverstone": 0.9,
        "Spa": 0.8,
        "Monza": 0.7
    }

    multiplier = track_difficulty.get(track, 1.0)

    if position == 1:
        final_prob = base_prob / (multiplier * 0.8)
    else:
        final_prob = base_prob / multiplier
    
    return min(99.9, max(0.1, final_prob))

st.divider() 

if st.button("Predict Race Outcome"):
    with st.spinner("Running inference engine..."):
        time.sleep(1.5)

        prob = calculate_win_probability(circuit, grid_pos)

        st.subheader("🏆 Prediction Results")

        if prob > 50:
            st.success(f"**{prob:.1f}%** probability of winning from P{grid_pos} at {circuit}.")
            st.balloons()
        elif prob > 15:
            st.warning(f"**{prob:.1f}%** probability of winning from P{grid_pos} at {circuit}.")
        else:
            st.error(f"**{prob:.1f}%** probability of winning from P{grid_pos} at {circuit}.")