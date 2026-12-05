"""Phase 1B: measure rate, beat error and amplitude from a recording.

This file is a skeleton: the functions are yours to write. Build them in
order and plot the output of each one before moving on. The method for
each step is in the build guide (Phase 1B).

Usage, once it works:
    python analyze.py ../data/raw/2026-12-05_lilac_dialup.wav
"""

import sys

import numpy as np
from scipy.io import wavfile

BPH = 21600              # Miyota 8215: beats per hour
T0 = 3600 / BPH          # ideal beat period in seconds (0.16667)
LIFT_ANGLE_DEG = None    # TODO: look up the 8215's lift angle and confirm it


def bandpass(x, fs, low_hz=1000, high_hz=10000):
    """Step 1: remove hum and handling noise.
    Check the spectrum first (scipy.signal.welch) and pick the corners."""
    raise NotImplementedError


def envelope(x, fs, smooth_ms=0.5):
    """Step 2: turn each burst into a smooth bump (magnitude of the
    analytic signal, then a short moving average)."""
    raise NotImplementedError


def beat_times(env, fs):
    """Step 3: return one time (in seconds) per beat, using threshold
    onset rather than peak, with a ~120 ms minimum spacing."""
    raise NotImplementedError


def rate_s_per_day(times):
    """Step 4: fit a line through beat number vs time; the slope is the
    real period T. Return 86400 * (T0 - T) / T0."""
    raise NotImplementedError


def beat_error_ms(times):
    """Step 5: compare tick->tock and tock->tick intervals; return
    |a - b| / 2 in milliseconds."""
    raise NotImplementedError


def amplitude_deg(x, fs, times):
    """Step 6 (hardest): find the first and last click inside each beat,
    average the gap, and apply the amplitude formula with LIFT_ANGLE_DEG."""
    raise NotImplementedError


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    fs, x = wavfile.read(sys.argv[1])
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x[:, 0]

    env = envelope(bandpass(x, fs), fs)
    times = beat_times(env, fs)
    print(f"Beats found:  {len(times)}")
    print(f"Rate:         {rate_s_per_day(times):+.1f} s/day")
    print(f"Beat error:   {beat_error_ms(times):.2f} ms")
    print(f"Amplitude:    {amplitude_deg(x, fs, times):.0f} deg")


if __name__ == "__main__":
    main()
