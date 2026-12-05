"""Plot a recording to check for clean ticks (Phase 1A "done when" check).

Usage:
    python plot_recording.py ../data/raw/2026-12-05_lilac_dialup.wav

Top panel: the first 2 seconds. A Miyota 8215 should show 12 bursts,
about 167 ms apart. Bottom panel: a zoom on one burst, where you should
see two or three separate clicks (unlock, impulse, drop).
"""

import sys

import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt

SKIP_S = 1.0         # seconds to drop at the start
HIGHPASS_HZ = 300    # cut hum and rumble below this frequency


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    fs, x = wavfile.read(sys.argv[1])
    x = x.astype(np.float64)
    if x.ndim > 1:
        x = x[:, 0]

    # Skip the first second: the input settles after recording starts,
    # and that surge would hide everything else on the plot.
    x = x[int(SKIP_S * fs):]
    # Remove the DC offset and low-frequency rumble so faint ticks show up.
    x = x - np.mean(x)
    sos = butter(4, HIGHPASS_HZ, btype="highpass", fs=fs, output="sos")
    x = sosfiltfilt(sos, x)
    print(f"Peak after cleanup: {np.max(np.abs(x)):.4f}   noise level (median): {np.median(np.abs(x)):.5f}")
    t = np.arange(len(x)) / fs

    first = t < 2.0
    loudest = int(np.argmax(np.abs(x[first])))
    half = int(0.015 * fs)  # 15 ms either side of the loudest point
    lo, hi = max(0, loudest - half), loudest + half

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 6))
    a1.plot(t[first], x[first], linewidth=0.5)
    a1.set_title("2 seconds after settling (filtered): expect about 12 bursts")
    a1.set_xlabel("time (s)")
    a2.plot((t[lo:hi] - t[loudest]) * 1000, x[lo:hi], linewidth=0.7)
    a2.set_title("Zoom on one burst: look for 2 to 3 separate clicks")
    a2.set_xlabel("time from burst peak (ms)")
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
