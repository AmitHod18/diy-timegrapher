"""Record a watch through the piezo + USB sound card (Phase 1A).

Examples:
    python record.py --list-devices
    python record.py --device 2 --seconds 60 --out ../data/raw/2026-12-05_lilac_dialup.wav

A mono (TS) plug in the sound card's stereo jack puts the signal on the
left channel, so by default this keeps channel 0 only.
"""

import argparse
import os

import numpy as np
import sounddevice as sd
from scipy.io import wavfile


def main():
    p = argparse.ArgumentParser(description="Record watch ticks to a WAV file.")
    p.add_argument("--list-devices", action="store_true", help="show audio devices and exit")
    p.add_argument("--device", type=int, default=None, help="input device number (see --list-devices)")
    p.add_argument("--seconds", type=float, default=60.0, help="recording length in seconds")
    p.add_argument("--rate", type=int, default=48000, help="sample rate in Hz")
    p.add_argument("--channels", type=int, default=2, help="channels to open on the device")
    p.add_argument("--keep", type=int, default=0, help="which channel to save (0 = left)")
    p.add_argument("--out", default="recording.wav", help="output WAV path")
    args = p.parse_args()

    if args.list_devices:
        print(sd.query_devices())
        return

    print(f"Recording {args.seconds:.0f} s at {args.rate} Hz... keep the table still.")
    x = sd.rec(
        int(args.seconds * args.rate),
        samplerate=args.rate,
        channels=args.channels,
        dtype="float32",
        device=args.device,
    )
    sd.wait()

    mono = x[:, args.keep]
    # Ignore the first second (input settling surge) and the DC offset
    # when judging the level, so the number reflects the actual ticks.
    settled = mono[int(1.0 * args.rate):]
    peak = float(np.max(np.abs(settled - np.mean(settled))))
    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)  # create data/raw etc. if missing
    wavfile.write(args.out, args.rate, mono)
    print(f"Saved {args.out}  (peak level {peak:.3f})")
    if peak < 0.01:
        print("Very quiet signal: raise the input gain or press the piezo harder against the case.")
    elif peak > 0.99:
        print("Signal is clipping: lower the input gain.")


if __name__ == "__main__":
    main()
