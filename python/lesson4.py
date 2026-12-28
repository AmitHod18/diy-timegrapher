import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, find_peaks

fs, x = wavfile.read("../data/raw/2026-12-07_bluefaded_stage2.wav")
t = np.arange(len(x)) / fs

sos = butter(4, 1000, btype="highpass", fs=fs, output="sos")
y = sosfiltfilt(sos, x)

window = int(0.002 * fs)
kernel = np.ones(window) / window

size = abs(y)
envelope = np.convolve(size, kernel, mode="same")

min_gap = int(0.12 * fs)
peaks, info = find_peaks(envelope, distance=min_gap)
times = peaks / fs

section = times[(times > 1) & (times < 59)]
print("Beats found:", len(section))

gaps = np.diff(section)
print("Smallest gap:", gaps.min())
print("Largest gap:", gaps.max())

good = gaps[(gaps > 0.162) & (gaps < 0.172)]
print("Good gaps:", len(good), "out of", len(gaps))

plt.plot(t[5*fs:7*fs], envelope[5*fs:7*fs])
plt.xlabel("Time (s)")
plt.ylabel("Signal")
plt.show()