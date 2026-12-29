
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from scipy.io import wavfile

st.set_page_config(page_title="Window Leakage Analyzer", layout="wide")
st.title("Window leakage analyzer")

st.sidebar.header("Signal Controls")

N = st.sidebar.selectbox(
    "Segment length N (samples)",
    [64, 128, 256, 512, 1024]
)

uploaded_file = st.file_uploader("Upload an audio file", type=["wav"])

WIN = {
    "Rectangular": np.ones,
    "Hann": np.hanning,
    "Hamming": np.hamming,
    "Blackman": np.blackman
}
def update_from_slider():
    st.session_state.start_sample_input = (
        st.session_state.start_sample_slider
    )


def update_from_input():
    st.session_state.start_sample_slider = (
        st.session_state.start_sample_input
    )

    
if uploaded_file is not None:

    fs, audio = wavfile.read(uploaded_file)

    # Handle stereo audio
    if audio.ndim == 2:
        audio = audio.mean(axis=1)

    # Convert integer samples to floating-point values
    if np.issubdtype(audio.dtype, np.integer):
        info = np.iinfo(audio.dtype)

        if info.min == 0:
            midpoint = (info.max + 1) / 2
            audio = (audio.astype(np.float32) - midpoint) / midpoint
        else:
            scale = max(abs(info.min), info.max)
            audio = audio.astype(np.float32) / scale
    else:
        audio = audio.astype(np.float32)

        if np.max(np.abs(audio)) > 1:
            audio = audio / np.max(np.abs(audio))

    if len(audio) < N:
        st.warning("The audio file is shorter than the selected segment length.")
    else:

        max_start = len(audio) - N

        st.sidebar.subheader("Segment Selection")

         # Initialize starting sample controls
        if "start_sample_slider" not in st.session_state:
            st.session_state.start_sample_slider = 0

        if "start_sample_input" not in st.session_state:
            st.session_state.start_sample_input = 0

        # Keep values within the valid audio segment range
        st.session_state.start_sample_slider = min(st.session_state.start_sample_slider, max_start)

        st.session_state.start_sample_input = min(st.session_state.start_sample_input, max_start)

        # Slider control
        st.sidebar.slider(
            "Starting sample",
            min_value=0,
            max_value=max_start,
            step=1,
            key="start_sample_slider",
            on_change=update_from_slider
        )

        # Manual number input
        st.sidebar.number_input(
            "Enter starting sample",
            min_value=0,
            max_value=max_start,
            step=1,
            key="start_sample_input",
            on_change=update_from_input
        )

        start_sample = st.session_state.start_sample_slider
        segment = audio[start_sample:start_sample + N]

        # Time-domain waveform
        time_ms = np.arange(N) / fs * 1000

        st.subheader("Selected Audio Segment (Time Domain)")

        fig_time, ax_time = plt.subplots(figsize=(10, 3))

        ax_time.plot(time_ms, segment, linewidth=1.2)

        ax_time.set_xlabel("Time within segment (ms)")
        ax_time.set_ylabel("Amplitude")
        ax_time.set_title("Audio Waveform")
        ax_time.grid(True, alpha=0.3)

        st.pyplot(fig_time, use_container_width=True)


        # Signal information
        st.subheader("Signal Information")

        col1, col2, col3 = st.columns(3)

        col1.metric("Sampling Rate", f"{fs} Hz")
        col2.metric("Total Samples", len(audio))
        col3.metric("Duration", f"{len(audio)/fs:.2f} s")

        with st.expander("More audio details"):
            st.write("Starting sample:", start_sample)
            st.write("Segment length:", len(segment))
            st.write(
                "Normalized range:",
                float(audio.min()), "to", float(audio.max())
            )
            st.write("Audio shape:", audio.shape)
            st.write("Data type:", audio.dtype)

        # Window selection
        st.sidebar.divider()
        st.sidebar.header("Window Selection")

        names = st.sidebar.multiselect(
            "Choose window functions",
            list(WIN),
            default=["Rectangular", "Hann", "Hamming"]
        )

        freq_range = st.sidebar.slider(
            "Frequency range (Hz)",
            min_value=0,
            max_value=int(fs / 2),
            value=(0, int(fs / 2)),
            step=50
        )

        M = 8192
        f_hz = np.arange(M // 2 + 1) * fs / M

        def spec_db(sig, w):
            X = np.abs(np.fft.rfft(sig * w, M))
            return 20 * np.log10(X / (X.max() + 1e-12) + 1e-12)

        def measure(w):
            db = spec_db(np.ones(N), w)
            i = 1

            while db[i + 1] < db[i]:
                i += 1

            return 2 * i * N / M, db[i:].max()

        # Plot spectra
        if names:
            fig, ax = plt.subplots(figsize=(10, 5))

            for name in names:
                ax.plot(
                    f_hz,
                    spec_db(segment, WIN[name](N)),
                    label=name,
                    linewidth=1.5
                )

            ax.set_xlim(freq_range)
            ax.set_ylim(-100, 5)
            ax.set_xlabel("Frequency (Hz)")
            ax.set_ylabel("dB")
            ax.grid(True, alpha=0.3)
            ax.legend(loc="upper right")

            st.pyplot(fig, use_container_width=True)

            st.caption(
                f"Segment length: {N} samples | "
                f"Frequency-bin spacing: {fs/N:.2f} Hz"
            )

            # Window metrics
            rows = []

            for name in names:
                width, sl = measure(WIN[name](N))

                rows.append({
                    "Window": name,
                    "Main-lobe width (bins)": round(width, 2),
                    "Highest side lobe (dB)": round(sl, 1)
                })

            st.subheader("Window Performance")
            st.table(rows)

        else:
            st.info("Select at least one window function.")
