# Preamp (Phase 2A): circuit and part values

A two-stage, non-inverting amplifier built from one MCP6002 (two op-amps in one chip) on a single 3.3 V supply. It turns the piezo's tiny, high-impedance signal into a line-level signal. Built and tested on a breadboard on Dec 6–7, 2026 (notebook Entries #3 and #4). The step-by-step derivations of each value are in notebook Entry #5.

## Circuit

![Two-stage preamp schematic](images/preamp_schematic.png)

([SVG version](images/preamp_schematic.svg). Part labels match the Multisim file in [`sim/preamp_two_stage_clean.ms14`](sim/preamp_two_stage_clean.ms14).)

Plain-text version, with the breadboard pins:

```
                 3.3 V
                   |
                 100k            VREF = 1.65 V
                   |
   VREF  ----------+---------- 10 µF to GND
                   |
                 100k
                   |
                  GND

 STAGE 1 (op-amp A)                      STAGE 2 (op-amp B)

 piezo red ---+--- pin 3 (+)             stage 1 out --- pin 5 (+)
              |                          
            10 MΩ                        pin 6 (−) ---+--- 1 kΩ --- 10 µF --- VREF
              |                                       |
 piezo black -+--- VREF                               +--- 6.8 kΩ || 330 pF --- pin 7 (out)
                                                                                   |
 pin 2 (−) ---+--- 1 kΩ --- 10 µF --- VREF                                         10 µF
              |                                                                    |
              +--- 6.8 kΩ || 330 pF --- pin 1 (out) ---> stage 2           plug tip (line in)
                                                                     plug sleeve = GND

 Power: pin 8 = 3.3 V, pin 4 = GND, 100 nF from pin 8 to pin 4 at the chip.
```

`||` means the two parts are side by side (in parallel).

## Breadboard layout

The chip sits across the center gap in rows 9–12, notch toward the power module.

| Row | Stage 1 side (pins 1–4) | Stage 2 side (pins 5–8) |
|---|---|---|
| 9 | pin 1: stage 1 output, 6.8 kΩ, 330 pF, jumper to row 12 on the other side | pin 8: jumper to +3.3 V |
| 10 | pin 2: 6.8 kΩ, 330 pF, 1 kΩ | pin 7: stage 2 output, 6.8 kΩ, 330 pF, output 10 µF (+) |
| 11 | pin 3: piezo red, 10 MΩ | pin 6: 6.8 kΩ, 330 pF, 1 kΩ |
| 12 | pin 4: jumper to GND, 100 nF to +3.3 V | pin 5: jumper from stage 1 output |
| 13 | | output 10 µF (−), plug tip |
| 14 | 1 kΩ (from row 10), DC-block 10 µF (+) | 1 kΩ (from row 11), DC-block 10 µF (+) |
| 15 | VREF-A: piezo black, 10 MΩ, DC-block 10 µF (−), jumper across the gap | VREF: two 100 kΩ, 10 µF, DC-block 10 µF (−), jumper across the gap |

The two DC-block capacitors (C6 and C7 in the schematic) were added on Dec 12, 2026 (notebook Entry #8; simulated first in Entry #7).

## Part values and the formula behind each

| Part | Value | What it does | Formula | Result |
|---|---|---|---|---|
| Gain resistors (each stage) | 6.8 kΩ (Rf), 1 kΩ (Rg) | Set the gain | G = 1 + Rf/Rg | 7.8× per stage; 7.8² ≈ 61× total (about 36 dB) |
| VREF divider | 2 × 100 kΩ | Makes the mid-supply reference, so the signal can swing up and down | VREF = 3.3 V × 100k / (100k + 100k) | 1.65 V |
| VREF capacitor | 10 µF | Holds VREF steady (filters supply noise) | f = 1 / (2π × 50 kΩ × 10 µF), with 50 kΩ = the two 100 kΩ in parallel | 0.32 Hz: anything faster is smoothed out |
| Feedback capacitor (each stage) | 330 pF | Rolls off very high frequencies and keeps each stage stable | f = 1 / (2π × Rf × C) | about 71 kHz, above the 24 kHz the sound card records |
| Input resistor | 10 MΩ | Holds pin 3 at VREF; with the piezo it sets the lowest frequency that passes | f = 1 / (2π × R × C_piezo), τ = R × C_piezo | about 0.8 Hz and τ ≈ 0.2 s, assuming a typical 20 nF disc (not measured) |
| DC-block capacitors (each stage) | 10 µF in series with each 1 kΩ | Stop DC current through the 1 kΩ, so the op-amp's offset isn't amplified and VREF stays at 1.65 V. Each stage's DC gain becomes 1 | f = 1 / (2π × 1 kΩ × 10 µF) | about 16 Hz per stage, far below the ticks |
| Supply bypass | 100 nF | Filters supply noise right at the chip | | |
| Output capacitor | 10 µF | Blocks the 1.65 V DC so only the signal reaches the sound card | | |

## Calculated vs. simulated vs. measured

Simulated values are from NI Multisim 14.1 with the MCP6002 model, a 1 mV, 5 kHz test signal and the piezo modeled as a 20 nF capacitor. Entry #6 simulated the original circuit (values read off the graph, so approximate); Entry #7 added the DC-block capacitors and read exact values with cursors.

| Quantity | Calculated | Simulated | Measured | How it compares |
|---|---|---|---|---|
| Stage 1 gain | 7.8× | about 7.5× | Not measured on its own | Simulation agrees |
| Stage 2 gain | 7.8× | about 8× (±7.5 mV in, ±60 mV out) | Tick peak 0.00028 (stage 1) → 0.0028 (stages 1 + 2), about 10× (Entry #4) | Same order. The two recordings were made separately with the watch repositioned, so the measurement is a rough check, not a controlled measurement |
| Total gain | 7.8² ≈ 61× (35.7 dB) | about 60× | Not measured directly | Simulation agrees. Measuring it would need the piezo's voltage at the input, or a known test signal |
| VREF | 1.65 V | Without DC-block caps: about 1.32 V. With them: **1.6459 V** (transient), 1.65000 V (DC operating point) | **1.657–1.663 V** (with DC-block caps, Entry #9) | **Agrees.** Half of the measured 3.306 V supply is 1.653 V; the few-mV difference is resistor tolerance and meter accuracy. Without the caps, the op-amp's offset times stage 1's gain would push about 6 µA out of VREF's 50 kΩ source (Entry #6); the caps block that current (Entries #7 and #8) |
| Supply | 3.3 V | 3.3 V | **3.306 V** (Entry #9) | Agrees |
| Op-amp outputs at rest | VREF plus each op-amp's offset (DC gain 1 with the caps) | out1 = 1.64929 V, 0.71 mV below VREF (DC operating point) | Pin 1: **1.670 V**, pin 7: **1.667 V** (Entry #9) | Agrees: both within about 10 mV of VREF, inside the MCP6002's offset and the meter's accuracy |
| Midband gain (1 kHz) | 35.7 dB (61×) | 35.67 dB (about 60.8×), AC sweep | Ticks ÷ noise unchanged after adding the caps (8.1 before and after, Entry #8) | Agrees |
| Bandwidth (−3 dB) | about 20–30 Hz to about 45 kHz | **24.3 Hz to 29.7 kHz** | Can't be seen | The high end is lower than the 330 pF alone predicts, because the op-amp's own speed limit (about 128 kHz per stage) adds to it. Still above the 24 kHz the sound card records |
| Input time constant τ | 10 MΩ × 20 nF ≈ 0.2 s | Not simulated | After each hard tap, the output stayed quiet for about 0.3 s (Entry #4) | Consistent. A hard tap drives the chip to its limit, so the quiet time is τ plus the time to recover from clipping, and C_piezo is an estimate |
| Input cutoff with 2.2 kΩ instead of 10 MΩ | 1 / (2π × 2.2 kΩ × 20 nF) ≈ 3.6 kHz, inside the tick range, so ticks should shrink | Not simulated | Tick peak 2.3× smaller than with 10 MΩ (Entry #4) | Agrees with the prediction |
| Input cutoff with 10 MΩ | about 0.8 Hz | Not simulated | Not measured | Far below the 300 Hz the analysis filters out |

The derivations behind the calculated values are in notebook Entry #5.

**Bandwidth check:** the MCP6002's gain-bandwidth product is 1 MHz, so each stage at 7.8× reaches about 1 MHz / 7.8 ≈ 128 kHz. Combined with the 71 kHz feedback filters across two stages, the simulated −3 dB point is 29.7 kHz, still above the audio range the sound card records.

## Measured results (blue faded dial, Dec 7)

| Setup | Tick peak | Median noise | Ticks ÷ noise |
|---|---|---|---|
| Mic jack, no preamp | 0.00029 | 0.000020 | 14.7 |
| Stage 1 | 0.00028 | 0.000029 | 9.7 |
| Stages 1 + 2 | 0.0028 | 0.00035 | 8.0 |
| Stage 2, capacitor in place of the piezo (chip + sound card floor) | | 0.000053 | |

The chip's own noise is well below the signal; most of the remaining noise comes in through the piezo.

## Lessons from the build

- **Input wiring matters most.** The piezo input is very high impedance, so a weak contact acts like an open circuit. Square header pins didn't grip this breadboard's clips; round solid wire did.
- **Check the power LED before every recording.** A power bank that switches itself off at low current cost an evening of confusing results.
- **Line in, not mic.** The preamp output is line level and goes into the Cubilux line input (device 22 on Windows).

## Possible improvements

- **Done (Dec 12): a 10 µF capacitor in series with each 1 kΩ.** The simulation showed VREF sagging to about 1.32 V without them (Entry #6); with them it's 1.65 V (Entry #7). Added to the breadboard in Entry #8 and confirmed with a multimeter in Entry #9: VREF measures 1.66 V.

- **Hardware band-pass filtering** to keep only the frequencies where ticks live (the build guide's full Phase 2A goal).
- **A quieter op-amp** such as the MCP6022, though the stage 2 capacitor test shows the chip isn't the main noise source.
