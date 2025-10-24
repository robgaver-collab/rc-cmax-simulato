
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Constants
hbar = 1.0545718e-34  # Planck's constant [J·s]
c = 299792458  # Speed of light [m/s]
ln2 = np.log(2)

def bekenstein_bound(E, R):
    return (2 * np.pi * E * R) / (hbar * c * ln2)

def rc_square_wave_sim(Cmax, steps=1000):
    t = np.linspace(0, 1, steps)
    V = np.zeros_like(t)
    for i in range(len(t)):
        if t[i] < 0.5:
            V[i] = 1 - np.exp(-10 * t[i])
        else:
            V[i] = np.exp(-10 * (t[i] - 0.5))
    return t, V * Cmax

# Streamlit UI
st.title("RC–CMAX Load Curve Simulator")
st.write("Simulate a square wave charge-discharge cycle based on system mass and radius.")

mass = st.number_input("Mass (kg)", value=1e30)
radius = st.number_input("Radius (meters)", value=1e13)

if st.button("Run Simulation"):
    energy = mass * c**2
    Cmax = bekenstein_bound(energy, radius)

    t, V = rc_square_wave_sim(Cmax)

    fig, ax = plt.subplots()
    ax.plot(t, V, label="RC Load Curve")
    ax.set_xlabel("Normalized Time")
    ax.set_ylabel("Discharge (arbitrary units)")
    ax.set_title("Simulated RC Square Wave Response")
    ax.legend()
    st.pyplot(fig)
    st.write(f"Computed Cmax: {Cmax:.3e} bits")
