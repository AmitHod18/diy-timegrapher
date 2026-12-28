import numpy as np
import matplotlib.pyplot as plt

from scipy.io import wavfile

fs, x = wavfile.read("../data/raw/2026-12-12_bluefaded_dcblock_try2.wav")

print("Sample rate:", fs)
print("Number of samples:", len(x))
print("First 5 samples:", x[:5])

recording_length = len(x) / fs

print("Recording length:", recording_length)
print("Loudest sample:", abs(x).max())

t = np.arange(len(x)) / fs

plt.plot(t[5*fs:7*fs], x[5*fs:7*fs])
plt.xlabel("Time (s)")
plt.ylabel("Signal")
plt.show()