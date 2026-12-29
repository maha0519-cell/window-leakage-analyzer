##**Window Leakage Analyzer**

🔗 **Live app:** [window-leakage-analyzer.streamlit.app] (https://window-leakage-analyzer-xxexitstjbtcq9htp2wjgs.streamlit.app/)

An interactive Python application built using Streamlit to explore window functions and spectral leakage in Discrete Fourier Transform (DFT) analysis.

The application demonstrates how different window functions affect frequency-domain representation, using both synthetic signals and real-world audio recordings.

**Project Objectives**

- Understand the behaviour of different window functions.
- Compare the frequency responses of different windows.
- Investigate how segment length affects frequency resolution.
- Analyse real-world audio signals alongside controlled synthetic (self-generated) signals.

**Features**

- Upload audio files in WAV format.
- Supports mono and stereo audio.
- Select the signal segment for analysis.
- Adjust the segment length.
- Apply and compare different window functions.
- Visualise time-domain and frequency-domain representations.
- Examine the effects of windowing on spectral leakage.
- View audio information such as sampling frequency, number of samples and duration.

**Window Functions**

The application explores the behaviour of commonly used window functions:

- Rectangular
- Hann
- Hamming
- Blackman

**Technologies Used**

- Python
- NumPy
- Matplotlib
- SciPy
- Streamlit

**Installation and Execution**

1. Clone or download this repository.
2. Install the required dependencies:  pip install numpy matplotlib scipy streamlit
3. Run the application:  streamlit run app.py
4. Open the local URL provided by Streamlit in your browser.

**Project Structure**

window-leakage-analyzer
    │
    ├── app.py 
    ├── README.md
    └── requirements.txt


**Learning Outcomes**

Through this project, I explored:

- Discrete Fourier Transform and frequency-domain analysis.
- Spectral leakage caused by finite-duration signal observation.
- The relationship between window functions and spectral characteristics.
- Main lobes, side lobes and frequency resolution.
- Practical signal analysis using Python.

### Screenshots

#### Selected audio segment
![Selected audio segment](assets/app-time-domain.png)

#### Window and spectrum comparison
![Window and spectrum comparison](assets/app-spectrum-comparison.png)

**References**

1. A. V. Oppenheim and R. W. Schafer, Discrete-Time Signal Processing, 3rd Edition.
2. J. G. Proakis and D. G. Manolakis, Digital Signal Processing: Principles, Algorithms, and Applications, 4th Edition.
3. National Instruments, Understanding FFTs and Windowing.
4. Keysight Technologies, Why Measuring in the Time Domain and Frequency Domain Is the Same, But Not.

**Author**

Mahapurni S

Btech - Electronics and Communication Engineering student 

Interested in embedded systems,digital electronics, signal processing and hardware development. 
