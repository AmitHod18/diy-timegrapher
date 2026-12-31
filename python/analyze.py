"""Phase 1B: measure rate, beat error and amplitude from a recording.

This file is a skeleton: the functions are yours to write. Build them in
order and plot the output of each one before moving on. The method for
each step is in the build guide (Phase 1B).

Usage, once it works:
    python analyze.py ../data/raw/2026-12-05_lilac_dialup.wav
"""

import sys
from scipy.signal import butter, sosfiltfilt, find_peaks
import numpy as np
from scipy.io import wavfile

BPH = 21600              # Miyota 8215: beats per hour
T0 = 3600 / BPH          # ideal beat period in seconds (0.16667)
LIFT_ANGLE_DEG = 49    # TODO: look up the 8215's lift angle and confirm it


def highpass(x, fs, low_hz=1000):
    """Step 1: remove hum and handling noise.
    Check the spectrum first (scipy.signal.welch) and pick the corners."""
    sos = butter(4, low_hz, btype="highpass", fs=fs, output="sos")
    y = sosfiltfilt(sos, x)
    return y


def envelope(x, fs, smooth_ms=2):
    """Step 2: turn each burst into a smooth bump (magnitude of the
    analytic signal, then a short moving average)."""
    window = int(smooth_ms / 1000 * fs)
    kernel = np.ones(window) / window
    size = abs(x)
    envelope = np.convolve(size, kernel, mode="same")
    return envelope


def beat_times(env, fs):
    """Step 3: return one time (in seconds) per beat, using threshold
    onset rather than peak, with a ~120 ms minimum spacing."""
    min_gap = int(0.12 * fs)
    peaks, info = find_peaks(env, distance=min_gap)
    times = peaks / fs
    end = len(env) / fs
    return times[(times > 1) & (times < end - 1)]


def rate_s_per_day(times):
    """Step 4: fit a line through beat number vs time; the slope is the
    real period T. Return 86400 * (T0 - T) / T0."""
    beat = np.round((times - times[0]) * 6)
    T, start = np.polyfit(beat, times, 1)
    for i in range(5):
    	line = T * beat + start
    	error = times - line
    	keep = abs(error) < .005
    	T, start = np.polyfit(beat[keep], times[keep], 1)
    return (T0 - T) / T * 86400


def beat_error_ms(times):
    """Step 5: compare tick->tock and tock->tick intervals; return
    |a - b| / 2 in milliseconds."""
    beat = np.round((times - times[0]) * 6)
    gaps = np.diff(times)
    good = (gaps > 0.162) & (gaps < 0.172)
    even = beat[:-1] % 2 == 0
    a = gaps[good & even].mean()
    b = gaps[good & ~even].mean()
    return abs(a-b) / 2 * 1000


def amplitude_deg(x, fs, times):
    """Step 6: average many beats, find where the first click and the
    big click start, and turn the gap into degrees."""
    env = envelope(highpass(x, fs), fs, smooth_ms=0.5)
    half = int(0.020 * fs)
    results = []
    for ticks in (times[::2], times[1::2]):
        total = np.zeros(2 * half)
        for time in ticks:
            middle = int(time * fs)
            total = total + env[middle - half : middle + half]
        average = total / len(ticks)

        quiet = int(0.005 * fs)
        floor = average[:quiet].mean()
        halfway = (average.max() + floor) / 2

        first = np.argmax(average > floor * 1.05)
        big = np.argmax(average > halfway)

        gap = (big - first) / fs
        amplitude = LIFT_ANGLE_DEG / (2 * np.sin(np.pi * 3 * gap))
        results.append(amplitude)
    return np.mean(results)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    fs, x = wavfile.read(sys.argv[1])
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x[:, 0]

    env = envelope(highpass(x, fs), fs)
    times = beat_times(env, fs)
    print(f"Beats found:  {len(times)}")
    print(f"Rate:         {rate_s_per_day(times):+.1f} s/day")
    print(f"Beat error:   {beat_error_ms(times):.2f} ms")
    print(f"Amplitude:    {amplitude_deg(x, fs, times):.0f} deg")


if __name__ == "__main__":
    main()
