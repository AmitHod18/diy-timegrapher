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
            10 MΩ                        pin 6 (−) ---+--- 1 kΩ --- VREF
              |                                       |
 piezo black -+--- VREF                               +--- 6.8 kΩ || 330 pF --- pin 7 (out)
                                                                                   |
 pin 2 (−) ---+--- 1 kΩ --- VREF                                                 10 µF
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
| 15 | VREF-A: piezo black, 10 MΩ, 1 kΩ, jumper across the gap | VREF: two 100 kΩ, 10 µF, 1 kΩ, jumper across the gap |

## Part values and the formula behind each

| Part | Value | What it does | Formula | Result |
|---|---|---|---|---|
| Gain resistors (each stage) | 6.8 kΩ (Rf), 1 kΩ (Rg) | Set the gain | G = 1 + Rf/Rg | 7.8× per stage; 7.8² ≈ 61× total (about 36 dB) |
| VREF divider | 2 × 100 kΩ | Makes the mid-supply reference, so the signal can swing up and down | VREF = 3.3 V × 100k / (100k + 100k) | 1.65 V |
| VREF capacitor | 10 µF | Holds VREF steady (filters supply noise) | f = 1 / (2π × 50 kΩ × 10 µF), with 50 kΩ = the two 100 kΩ in parallel | 0.32 Hz: anything faster is smoothed out |
| Feedback capacitor (each stage) | 330 pF | Rolls off very high frequencies and keeps each stage stable | f = 1 / (2π × Rf × C) | about 71 kHz, above the 24 kHz the sound card records |
| Input resistor | 10 MΩ | Holds pin 3 at VREF; with the piezo it sets the lowest frequency that passes | f = 1 / (2π × R × C_piezo), τ = R × C_piezo | about 0.8 Hz and τ ≈ 0.2 s, assuming a typical 20 nF disc (not measured) |
| Supply bypass | 100 nF | Filters supply noise right at the chip | | |
| Output capacitor | 10 µF | Blocks the 1.65 V DC so only the signal reaches the sound card | | |

## Calculated vs. simulated vs. measured

Simulated values are from NI Multisim 14.1 with the MCP6002 model, a 1 mV, 5 kHz test signal and the piezo modeled as a 20 nF capacitor (notebook Entry #6). They were read off the graph, so they're approximate.

| Quantity | Calculated | Simulated | Measured | How it compares |
|---|---|---|---|---|
| Stage 1 gain | 7.8× | about 7.5× | Not measured on its own | Simulation agrees |
| Stage 2 gain | 7.8× | about 8× (±7.5 mV in, ±60 mV out) | Tick peak 0.00028 (stage 1) → 0.0028 (stages 1 + 2), about 10× (Entry #4) | Same order. The two recordings were made separately with the watch repositioned, so the measurement is a rough check, not a controlled measurement |
| Total gain | 7.8² ≈ 61× (35.7 dB) | about 60× | Not measured directly | Simulation agrees. Measuring it would need the piezo's voltage at the input, or a known test signal |
| VREF | 1.65 V | **about 1.32 V** | Not measured (no multimeter yet) | **Disagrees.** The op-amp's offset, multiplied by stage 1's gain, pushes about 6 µA through the 1 kΩ resistors and out of VREF's 50 kΩ source. See "Possible improvements" |
| Input time constant τ | 10 MΩ × 20 nF ≈ 0.2 s | Not simulated | After each hard tap, the output stayed quiet for about 0.3 s (Entry #4) | Consistent. A hard tap drives the chip to its limit, so the quiet time is τ plus the time to recover from clipping, and C_piezo is an estimate |
| Input cutoff with 2.2 kΩ instead of 10 MΩ | 1 / (2π × 2.2 kΩ × 20 nF) ≈ 3.6 kHz, inside the tick range, so ticks should shrink | Not simulated | Tick peak 2.3× smaller than with 10 MΩ (Entry #4) | Agrees with the prediction |
| Feedback filter cutoff | about 71 kHz | Not simulated (AC sweep needs a DC solution, which didn't converge) | Can't be seen | Above the 24 kHz the sound card records |
| Input cutoff with 10 MΩ | about 0.8 Hz | Not simulated | Not measured | Far below the 300 Hz the analysis filters out |

The derivations behind the calculated values are in notebook Entry #5.

**Bandwidth check:** the MCP6002's gain-bandwidth product is 1 MHz, so each stage at 7.8× reaches about 1 MHz / 7.8 ≈ 128 kHz, well above the audio range.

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

- **Put a capacitor in series with each 1 kΩ** (for example 10 µF, corner about 16 Hz). Right now the 1 kΩ resistors connect straight to VREF, so the chip's small DC offset is multiplied by the gain, and a little DC current flows into VREF. The simulation shows how much this matters: VREF sagged from 1.65 V to about 1.32 V (Entry #6). With a series capacitor, each stage has a DC gain of 1 and the same 7.8× for the signal.
- **Hardware band-pass filtering** to keep only the frequencies where ticks live (the build guide's full Phase 2A goal).
- **A quieter op-amp** such as the MCP6022, though the stage 2 capacitor test shows the chip isn't the main noise source.
