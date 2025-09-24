# -*- coding: utf-8 -*-
"""
Created on Wed Sep 24 18:01:28 2025

@author: Suman Vadla
"""

import streamlit as st
# =====================
# Calculation Function
# =====================
def calculate(P_bar, V_tank_ml, V_H2O2_ml, conc_initial, density, T_celsius, time_hours):
    R = 8.314
    molar_mass_H2O2 = 34.0147
    molar_mass_O2 = 32.00
    T = T_celsius + 273.15

    V_headspace_ml = V_tank_ml - V_H2O2_ml
    V_headspace_m3 = max(V_headspace_ml, 1e-9) * 1e-6
    P_Pa = P_bar * 1e5
    n_O2 = (P_Pa * V_headspace_m3) / (R * T)
    n_H2O2_decomposed = 2 * n_O2
    mass_H2O2_decomposed = n_H2O2_decomposed * molar_mass_H2O2

    mass_solution = V_H2O2_ml * density
    mass_H2O2_initial = (conc_initial / 100) * mass_solution
    n_H2O2_initial = mass_H2O2_initial / molar_mass_H2O2

    mass_H2O2_final = mass_H2O2_initial - mass_H2O2_decomposed
    conc_final = (mass_H2O2_final / mass_solution) * 100
    percent_loss = (mass_H2O2_decomposed / mass_H2O2_initial) * 100

    time_sec = time_hours * 3600
    rate_mol_per_sec = n_H2O2_decomposed / time_sec
    rate_g_per_sec = mass_H2O2_decomposed / time_sec
    percent_loss_per_hour = percent_loss / time_hours

    return {
        'O2_evolved_mol': n_O2,
        'O2_evolved_g': n_O2 * molar_mass_O2,
        'H2O2_decomposed_mol': n_H2O2_decomposed,
        'H2O2_decomposed_g': mass_H2O2_decomposed,
        'Initial_H2O2_g': mass_H2O2_initial,
        'Final_H2O2_g': mass_H2O2_final,
        'Initial_conc': conc_initial,
        'Final_conc': conc_final,
        'Percent_loss': percent_loss,
        'Rate_mol_s': rate_mol_per_sec,
        'Rate_g_s': rate_g_per_sec,
        'Percent_loss_per_hr': percent_loss_per_hour
    }

# =====================
# Streamlit Interface
# =====================
st.title('💧 H2O2 Decomposition Calculator')

st.sidebar.header('Input Parameters')
P_bar = st.sidebar.number_input('Final Pressure (bar)', value=1.0)
V_tank_ml = st.sidebar.number_input('Tank Volume (mL)', value=100.0)
V_H2O2_ml = st.sidebar.number_input('H2O2 Volume (mL)', value=50.0)
conc_initial = st.sidebar.number_input('Initial Concentration (%)', value=90.0)
density = st.sidebar.number_input('Density (g/mL)', value=1.2)
T_celsius = st.sidebar.number_input('Temperature (°C)', value=25.0)
time_hours = st.sidebar.number_input('Time (hours)', value=24.0)

if st.sidebar.button('Calculate'):
    results = calculate(P_bar, V_tank_ml, V_H2O2_ml, conc_initial, density, T_celsius, time_hours)
    
    st.subheader('📊 Results')
    st.write(f"O₂ evolved: {results['O2_evolved_mol']:.5f} mol ({results['O2_evolved_g']:.3f} g)")
    st.write(f"H₂O₂ decomposed: {results['H2O2_decomposed_mol']:.5f} mol ({results['H2O2_decomposed_g']:.3f} g)")
    st.write(f"Initial H₂O₂: {results['Initial_H2O2_g']:.2f} g")
    st.write(f"Final H₂O₂: {results['Final_H2O2_g']:.2f} g")
    st.write(f"Initial concentration: {results['Initial_conc']:.2f} % w/w")
    st.write(f"Final concentration: {results['Final_conc']:.2f} % w/w")
    st.write(f"Percentage loss: {results['Percent_loss']:.4f} %")

    st.subheader('⚡ Decomposition Rate')
    st.write(f"Rate: {results['Rate_mol_s']:.6e} mol/s")
    st.write(f"Rate: {results['Rate_g_s']:.6e} g/s")
    st.write(f"Loss rate: {results['Percent_loss_per_hr']:.6f} %/hr")
