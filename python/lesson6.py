import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from analyze import highpass, envelope, beat_times

fs, x = wavfile.read("../data/raw/2026-12-07_bluefaded_mic_control_apt2.wav")
y = highpass(x, fs)
times = beat_times(envelope(y, fs), fs)
env = envelope(y, fs, smooth_ms=0.5)

half = int(0.020 * fs)
total = np.zeros(2 * half)
ticks = times[1::2]

for time in ticks:
    middle = int(time * fs)
    total = total + env[middle - half : middle + half]

average = total / len(ticks)
ms = np.arange(-half, half) / fs * 1000

lift_angle = 49


quiet = int(0.005 * fs)
floor = average[:quiet].mean()
halfway = (average.max() + floor) / 2

first = np.argmax(average > floor * 1.05)
big = np.argmax(average > halfway)

gap = (big - first) / fs
print("Gap (ms):", gap * 1000)


amplitude = lift_angle / (2 * np.sin(np.pi * 3 * gap))
print("Amplitude (degrees):", amplitude)

plt.plot(ms, average)
plt.xlabel("Time from the big click (ms)")
plt.ylabel("Average signal")
plt.grid()
plt.show()