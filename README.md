<p align="center"><img src="assets/hod-logo.png" alt="Hod Horology Lab logo" width="220"></p>

# DIY Timegrapher

*A Hod Horology Lab project*

A GPS-disciplined timegrapher I'm designing and building to measure and regulate the mechanical watches I assemble (Miyota 8215 movements). **[See the 13 watches I've built →](watches/)**

It listens to a watch through a piezo sensor and reports:

- **Rate**: seconds gained or lost per day
- **Beat error**: how uneven the tick and tock are, in ms
- **Amplitude**: how far the balance wheel swings, in degrees

**Status:** Phase 1A complete. Phase 2A preamp (two MCP6002 stages, about 61x) built and recording clean ticks on the breadboard. Next: Phase 1B analysis code (started December 2026)

## Signal chain

```
piezo sensor -> analog preamp -> audio codec -> microcontroller DSP -> display
                                                     ^
                                    GPS pulse-per-second (clock correction)
```

## Roadmap

- [x] **Phase 1A**: record clean ticks with a piezo and USB sound card (done Dec 6, 2026)
- [ ] **Phase 1B**: Python analysis (rate, beat error, amplitude), validated against a commercial timegrapher
- [x] **Phase 2A**: two-stage analog preamp (MCP6002, about 61x), working on the breadboard (done Dec 7, 2026; see [`hardware/preamp.md`](hardware/preamp.md))
- [ ] **Phase 2B**: real-time processing on a Teensy 4.1
- [ ] **Phase 2C**: GPS-disciplined timing
- [ ] **Phase 2D**: OLED display, custom PCB, 3D-printed clamp
- [ ] **Regulation**: before and after data across my watch collection
- [ ] **Phase 3 (stretch)**: beat detection on an FPGA in Verilog

## Repository layout

| Folder | Contents |
|---|---|
| `python/` | Recording and analysis scripts (Phase 1) |
| `firmware/` | Teensy code (Phase 2) |
| `hardware/preamp.md` | Preamp circuit, part values and the formulas behind them |
| `hardware/kicad/` | Preamp and PCB schematics and layouts |
| `hardware/cad/` | Watch clamp and enclosure models |
| `data/` | Recordings and the measurement log |
| `notebook/` | Dated engineering notebook entries |
| `watches/` | Gallery and build notes for the watches I've built |

## Getting started (Phase 1)

```bash
cd python
pip install -r requirements.txt
python record.py --list-devices          # find your sound card's number
python record.py --device 2 --seconds 60 --out ../data/raw/2026-12-05_lilac_dialup.wav
python plot_recording.py ../data/raw/2026-12-05_lilac_dialup.wav
```

## Hardware (Phase 1)

- 27 mm piezo disc mounted on a pad, brass face up
- 3.5 mm TS screw-terminal plug (red to +, black to -)
- Cubilux CB5 USB sound card (Phase 1: mic input; with the Phase 2A preamp: line input, device 22 on Windows. The signal arrives on the left channel)

## How I used AI

I used Claude (an AI assistant) throughout this project as a tutor and helper: planning, troubleshooting, explaining concepts, starter code, some of the measurements and analysis, and drafting and editing the notebook entries. I built the hardware, made the recordings, and wrote the Goal and What I Learned sections myself. Some entries say more about where it helped.

## License

MIT, see `LICENSE`.
