import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ---------- Page Setup ----------
st.set_page_config(
    page_title="מדור תאלמ\"ג זרוע היבשה",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Custom CSS for Dark Theme ----------
st.markdown(
    """
    <style>
    body {
        background-color: #1B1B1B;
        color: #EAEAEA;
    }
    .stApp {
        background-color: #1B1B1B;
    }
    h1 {
        color: #76D7C4;
        text-align: center;
        font-family: Arial Black;
    }
    h3 {
        color: #F7DC6F;
        text-align: center;
    }
    .sidebar .sidebar-content {
        background-color: #2C3E50;
        color: #EAEAEA;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Title ----------
st.markdown("<h1>מדור תאלמ\"ג זרוע היבשה</h1>", unsafe_allow_html=True)
st.markdown("<h3>FSPL Signal Attenuation Calculator</h3>", unsafe_allow_html=True)

# ---------- User Input ----------
st.sidebar.header("Input Parameters")
freq_mhz = st.sidebar.number_input("Frequency [MHz]", value=1000.0, min_value=1.0, step=10.0)
p_tx_dbm = st.sidebar.number_input("Power at 1 meter [dBm]", value=0.0, step=1.0)

# ---------- FSPL Formula ----------
def fspl_loss(distance_m, freq_mhz):
    return 20*np.log10(distance_m) + 20*np.log10(freq_mhz) + 32.44

# ---------- Calculation ----------
if st.sidebar.button("Calculate"):
    d = np.linspace(2, 10000, 10000)  # distances up to 10 km
    loss = fspl_loss(d, freq_mhz)
    p_rx = p_tx_dbm - (loss - fspl_loss(1, freq_mhz))  # normalize to 1 m

    # Find distance where power drops below -110 dBm
    idx_limit = np.argmax(p_rx <= -110)
    d_max = d[idx_limit] if idx_limit > 0 else d[-1]

    # Cut graph until threshold
    d_plot = d[d <= d_max]
    p_plot = p_rx[d <= d_max]

    # ---------- Plot ----------
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(d_plot, p_plot, color="#27AE60", linewidth=2, label="Received Power")
    ax.axhline(-110, color="#E74C3C", linestyle="--", label="-110 dBm Threshold")
    ax.set_xlabel("Distance [meters]", fontsize=12, color="white")
    ax.set_ylabel("Power [dBm]", fontsize=12, color="white")
    ax.set_title("FSPL Signal Attenuation", fontsize=14, fontweight="bold", color="#F7DC6F")
    ax.legend(facecolor="#1B1B1B", edgecolor="white")
    ax.grid(True, color="gray", linestyle=":")
    st.pyplot(fig)

    # ---------- Result ----------
    st.success(f"Signal drops below -110 dBm at approximately {d_max:.1f} meters.")
