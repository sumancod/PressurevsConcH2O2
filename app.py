# -*- coding: utf-8 -*-
"""
Created on Wed Sep 24 14:07:29 2025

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
st.write(f"Loss rate: {results['Percent_loss_per_hr']:.6f} %/hr")