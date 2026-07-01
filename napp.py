import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Geological Repository Suite", layout="wide")
st.title("Deep Geological Repository - Thermo-Mechanical Suite")

# Sidebar inputs
st.sidebar.header("Design Parameters")
r_in = st.sidebar.number_input("Inner Canister Radius (m)", value=0.5)
r_out = st.sidebar.number_input("Outer Liner Radius (m)", value=2.0)
f_ct = st.sidebar.number_input("Concrete Tensile Strength (MPa)", value=3.5)
e_mod = st.sidebar.number_input("Concrete Elastic Modulus (GPa)", value=30.0) * 1e9
k_therm = st.sidebar.number_input("Thermal Conductivity (W/m-K)", value=1.4)
q_peak = st.sidebar.number_input("Peak Core Decay Heat (W/m³)", value=1200.0)
sim_years = st.sidebar.number_input("Simulation Timeline (Years)", value=50)

if st.sidebar.button("RUN CIVIL SIMULATION"):
    # Simulated Multi-physics grid arrays (Replaces background local engine)
    r = np.linspace(r_in, r_out, 100)
    
    # Simple steady-state thermal gradient approximation for cloud presentation
    T = 20 + (q_peak * (r_in**2) / (2 * k_therm)) * np.log(r_out / r)
    
    # Calculate thermal induced stresses
    alpha = 1e-5 # thermal expansion
    T_avg = np.mean(T)
    S = (alpha * e_mod * (T_avg - T)) / 1e6 # Stress in MPa
    
    # Render Plots side-by-side
    col1, col2 = st.columns(2)
    
    with col1:
        fig1, ax1 = plt.subplots()
        ax1.plot(r, T, 'r-', lw=2.5)
        ax1.set_title("Thermal Wave Dispersal")
        ax1.set_xlabel("Radial Distance (m)")
        ax1.set_ylabel("Temperature (°C)")
        st.pyplot(fig1)
        
    with col2:
        fig2, ax2 = plt.subplots()
        ax2.plot(r, S, 'b-', lw=2.5)
        ax2.axhline(f_ct, color='black', linestyle='--', label='Yield Limit')
        ax2.set_title("Mechanical Stress Fields")
        ax2.set_xlabel("Radial Distance (m)")
        ax2.set_ylabel("Stress (MPa)")
        st.pyplot(fig2)
        
    # Validation status alert dashboard box
    if np.max(S) > f_ct:
        st.error(f"CRITICAL HAZARD: Induced Tensile Stress ({np.max(S):.2f} MPa) exceeds matrix capacity!")
    else:
        st.success("Structural Status Nominal. Material stresses are within yield bounds.")