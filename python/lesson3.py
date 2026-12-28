import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt

fs, x = wavfile.read("../data/raw/2026-12-07_bluefaded_stage2.wav")
t = np.arange(len(x)) / fs

sos = butter(4, 1000, btype="highpass", fs=fs, output="sos")
y = sosfiltfilt(sos, x)

window = int(0.002 * fs)
kernel = np.ones(window) / window

size = abs(y)
envelope = np.convolve(size, kernel, mode="same")

plt.plot(t[5*fs:7*fs], envelope[5*fs:7*fs])
plt.xlabel("Time (s)")
plt.ylabel("Signal")
plt.show()