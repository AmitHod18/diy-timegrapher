# Hardware

- [`preamp.md`](preamp.md): the breadboard preamp's circuit, part values and formulas (Phase 2A)
- `kicad/`: preamp schematic (Phase 2A), then the full carrier PCB (Phase 2D)
- `cad/`: watch clamp and enclosure models (Phase 2D), exported as STEP and STL

## Bill of materials

Prices are Amazon listing prices before tax (a few were recorded from the listing shortly after purchase).

### Phase 1: sensor and recording

| Part | Details | Supplier | Price | Ordered |
|---|---|---|---|---|
| Piezo discs | TIMESETL 27 mm, pre-wired with 13" leads, pack of 15 | Amazon | $7.99 | 2026-12-03 |
| 3.5 mm screw-terminal plugs | Kework TS (mono) male, solderless, pack of 5 | Amazon | $9.99 | 2026-12-03 |
| USB sound card | Cubilux CB5 (mic and line inputs) | Amazon | $31.49 | 2026-12-03 |
| Electronics component kit | BOJACK 37 values, 480 pcs: breadboard, jumper wires, resistors, potentiometers, power supply module | Amazon | $15.99 | 2026-12-03 |
| **Phase 1 subtotal** | | | **$65.46** | |

### Phase 2A: preamp

| Part | Details | Supplier | Price | Ordered |
|---|---|---|---|---|
| Op-amp | Microchip MCP6002-I/P, dual, rail-to-rail, 1 MHz, DIP-8, pack of 10 | Amazon | $14.59 | 2026-12-04 |
| Ceramic capacitor kit | BOJACK 15 values, 10 pF to 100 nF (includes 330 pF and 100 nF) | Amazon | $12.99 | 2026-12-04 |
| Electrolytic capacitors | Rubycon 10 µF 50 V, 5x11 mm, pack of 15 | Amazon | $5.99 | 2026-12-04 |
| Resistor kit | ALLECIN 50 values, 0 Ω to 10 MΩ, 1/4 W, 5% carbon film (includes 10 MΩ) | Amazon | $8.99 | 2026-12-04 |
| **Phase 2A subtotal** | | | **$42.56** | |

**Total so far: $108.02** (before tax)

**Why the MCP6002 instead of the planned MCP6022:** DigiKey shipping for the MCP6022 was $15 and
5 days; the MCP6002 shipped next-day from Amazon. Its 1 MHz gain-bandwidth is enough for the watch
signal (a few kHz) if the gain is split about 8x per stage. Same pinout, so an MCP6022 can be swapped
in later for lower noise.
