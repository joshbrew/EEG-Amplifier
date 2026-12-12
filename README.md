# EEG differential amplifier · Quad B

Five two-layer boards share one 5 V differential amplifier circuit. Each folder entry below has a matching EAGLE / Fusion Electronics schematic and board. The filenames are retained for existing repository links.

> **Bench simulator only. Do not connect to a person.** The input pads connect directly to amplifier inputs. REFOUT is an active, low-impedance output. This revision lacks a qualified patient protection and isolation system. A battery does not qualify the assembly for body contact. See the electrical evaluation limits in [TI’s EEG front-end guide](https://www.ti.com/lit/ug/slau443b/slau443b.pdf).

## Pick a layout

| Layout in CAD/DifferentialAmps | Fit for 5 V | Width × height | Signal connection |
|---|---|---:|---|
| [EEGAmp_SMT_TL084](CAD/DifferentialAmps/EEGAmp_SMT_TL084.brd) | [TLV9064IDR](https://www.ti.com/product/TLV9064/part-details/TLV9064IDR), SOIC-14 | 21.59 × 11.80 mm | JP3 |
| [EEGAmp_SMT_MountHole](CAD/DifferentialAmps/EEGAmp_SMT_MountHole.brd) | TLV9064IDR, SOIC-14 | 26.00 × 12.08 mm | Full snap and two plated holes |
| [EEGAmp_SMT_MountHole_Castellated](CAD/DifferentialAmps/EEGAmp_SMT_MountHole_Castellated.brd) | TLV9064IDR, SOIC-14 | 24.17 × 11.10 mm | Full snap and six plated half-holes |
| [EEGAmp_SMT_OPA4377](CAD/DifferentialAmps/EEGAmp_SMT_OPA4377.brd) | [OPA4377AIPWR](https://www.ti.com/product/OPA4377/part-details/OPA4377AIPWR), TSSOP-14 | 19.30 × 13.60 mm | JP3 |
| [EEGAmp_Thruhole](CAD/DifferentialAmps/EEGAmp_Thruhole.brd) | [TLV2374IN](https://www.ti.com/product/TLV2374/part-details/TLV2374IN), PDIP-14 | 29.97 × 22.50 mm | JP1 |

The original [TL084](https://www.ti.com/product/TL084) and [TL084B](https://www.ti.com/product/TL084B) have a 7 V minimum total supply. Use the part in the table even where the filename still says TL084. Confirm the package suffix and pin-one mark before fitting a substitute. The through-hole board uses a 7.62 mm DIP row pitch. Quad B uses embedded local footprints. Do not overwrite them with legacy library versions.

## Connections

**JP2 pin 2 needs +5 V for this build.** R5 and R6 divide it by two before the buffer. Driving pin 2 from 2.5 V would set the midpoint to 1.25 V. Feed pins 1 and 2 from the same regulated 5 V bench source at the fixture. Keep the supply quiet.

| Contact | Mark | Connection |
|---|---|---|
| JP2.1 | 5 | VDD, +5 V |
| JP2.2 | R | VREF, divider feed at +5 V |
| JP2.3 | G | Ground |
| JP2.4 | O | AOUT, centered at 2.5 V. Check ADC input range before connection |
| JP3.1 or JP1.1 | M | REFOUT, buffered midpoint. The snap variants expose a separate M contact |
| JP3.2 or JP1.2 | + | AIN+, or the H1 snap ring |
| JP3.3 or JP1.3 | − | AIN−, or the separate minus contact |

Each module generates its own midpoint. Never parallel REFOUT drivers or connect M directly to ground. Treat REFOUT as a local test node. Keep its load light. The three signal contacts and JP2 have different functions even though both have a reference connection.

## What changed

The original first amplifier returned R2 to ground. With both inputs at 2.5 V, its ideal output was 5 V and the second stage requested 0 V. Both stages were at a supply limit before allowing for mismatch or offset. Quad B returns R2 to the buffered midpoint. Two 10 MΩ resistors give the inputs DC return paths. C4 now filters the divider instead of coupling the two inverting nodes. **Do not fit the new BOM on old copper.**

![Shared Quad B schematic](images/schematic.PNG)

The two resistor ratios are reciprocal. For a matched build, R3/R2 × R4/R1 = 1. The second stage gives VOD = REFOUT + 5.02 × (AIN+ − AIN−). The final stage inverts this difference, rejects DC through C1 and rolls off high frequencies through C2. A positive change at AIN+ initially drives AOUT downward. The output returns to the midpoint after a DC step if the earlier stages remain linear.

| References | Nominal | Selection |
|---|---:|---|
| R1, R3 | 1.00 kΩ | Match the four front-end resistors to 0.1% or better and check ratio tracking |
| R2, R4 | 4.02 kΩ | Same matching requirement |
| R5, R6 | 10 kΩ | Matched 0.1% divider |
| R7 | 22 kΩ | 1% |
| R8 | 4.42 MΩ | 1%. Keep the summing node clean and dry |
| R9, R10 | 10 MΩ | Matched input bias returns, 1% or better |
| C1 | 10 µF | Nonpolar, low leakage. Check effective capacitance and microphonics |
| C2 | 820 pF | C0G/NP0, 5% or better |
| C3 | 100 nF | X7R supply bypass. Add bulk decoupling at the fixture |
| C4 | 1 µF | X5R or X7R. Check effective capacitance at 2.5 V |

SMD resistors and C2–C4 are 0402. C1 is 0603. Use at least 10 V rated capacitors where practical. The through-hole board takes compact axial resistors on a 5.08 mm pitch and radial capacitors on a 2.54 mm pitch. Check the 5 × 2.5 mm capacitor body envelope, including the nonpolar C1, and the lead diameters against the actual parts before ordering.

## Calculated response and limitations

The gain factor before the two RC roll-offs is 5.02 × 4.42 MΩ / 22 kΩ, about 1,009. The nominal individual poles are 0.723 Hz and 43.91 Hz. The combined response is about 981 V/V at 10 Hz. An ideal 100 µV peak-to-peak differential signal at 10 Hz therefore produces about 98 mV peak-to-peak. The chart uses an ideal op-amp model. It excludes amplifier voltage and current noise, flicker noise, input offsets, cable motion, real electrodes, conversion noise and pickup.

![Modeled response and resistor noise](images/noisecalc.PNG)

- The filter still passes substantial 50 and 60 Hz interference. Prevent saturation before digitization. Add any necessary anti-alias filtering at the ADC and evaluate digital mains rejection separately.
- The AC coupling follows the first two amplifiers. It cannot fix earlier saturation. With 0.25 V reserved at each rail, VOD alone permits about ±448 mV differential DC around the intended midpoint. Also check the first output, input common mode and actual output swing under load. This is a calculation, not a guaranteed device limit.
- With independent 0.1% resistor limits, the front-end ratio product can depart from unity by about 0.4%. This alone can limit worst-case common-mode rejection to roughly 62 dB. Source impedance imbalance and frequency response can reduce it further. Measure the assembled board.
- At 10 Hz, allowing ±2.25 V at the output gives about ±2.29 mV peak differential input before clipping in the ideal model. Use a lower gain if artifacts exceed this level.

## Simulator checkout

1. Inspect polarity and the footprint, check for shorts, then use a current-limited 5 V supply. Keep the ADC and any body contact disconnected. Verify pin 4 at +5 V and pin 11 at ground.
2. Drive both inputs from a common 2.5 V simulator through equal 10 kΩ resistors. Wait several seconds. Check pins 1, 7, 8 and 14 near 2.5 V. Stop if an output sits at a rail or oscillates.
3. Apply the differential tone above. Check gain and polarity at pins 7 and 14. Sweep 0.5, 1, 5, 10, 20, 40, 50, 60 and 100 Hz. Check startup, overload recovery, supply current and stability with the intended cable and ADC load.
4. Repeat with equal inputs and a common-mode tone, then add controlled source imbalance. Measure input-referred noise with equal simulated source impedances. Record gain, noise bandwidth, temperature, source resistance and fixture grounding.

## Board views and fabrication

The following top views are generated from routed CAD data. Ground pours are hidden for visibility. The component labels are assembly annotations. The physical board carries the pin-one dot and reverse-side connector key. Red denotes top copper and blue denotes bottom copper.

### SOIC with headers
![SOIC header board](images/ampsmt.PNG)

### SOIC with snap
![SOIC snap board](images/ampsmtmounthole.PNG)

### SOIC with snap and castellations
![Castellated board](images/ampsmtmountholecast.PNG)

### TSSOP with headers
![TSSOP board](images/ampsmtOPA4377.PNG)

### Through-hole
![Through-hole board](images/ampthroughole.PNG)

The outlines changed. Check mating parts and enclosure fit from the current CAD. Both H1 connections are complete 4.1 mm plated snap holes with an 8 mm land on AIN+. Confirm finished bore, retention and the metal skirt diameter on a coupon. Use no grounded metal fastener there. The standard snap layout has 1.2 mm AIN− and M holes. The castellated layout bisects those two holes and the four 1.02 mm JP2 holes. Request [plated half-hole processing](https://www.pcbway.com/helpcenter/drill_hole_or_via_issues/Requirement_about_castellated_holes.html) explicitly. Only those six lands intentionally cross the profile. Check the host land pattern before panelization.

All five pairs passed local checks for schematic-to-pad mapping, input and supply polarity, routed continuity independent of the ground pours, and nominal copper spacing. The boards use 0.16 mm or wider routes, 0.20 mm via drills and 0.50 mm via lands. Refill both GND pours in Fusion and inspect the return paths. Run native ERC/DRC, review the six deliberate half-hole intersections separately, and inspect the final Gerber, paste, mask, drill and assembly data with the fabricator. These files have no measured performance or production qualification.

## Other material

The [original design reference](EEG_Active_electrode_design.pdf) is by Abishek Parikh. Original EAGLE drawings by Josh Brewster. The original design links for [differential amplifiers](https://docs.google.com/spreadsheets/d/1rzFOKtwm5F1gYTblCt51H4664hxHK5iFGmpR6K0Omsg/edit?usp=sharing) and [gain stages](https://docs.google.com/spreadsheets/d/1fu1xdZPcOAWwaKk6sFUOHw02OROvW1wCZvjth2xU8xA/edit?usp=sharing) are historical. Use the Quad B table above for these five boards.

The [older circuit studies](CAD/DifferentialAmps/quadamp/) and [single-amplifier layouts](CAD/GainAmps/) remain archived as supplied. They are outside the Quad B update. **Do not build the two older through-hole OPA202 layouts as drawn.** Their feedback returns to pin 3, the non-inverting input. Review [TI’s OPA202 pinout](https://www.ti.com/product/OPA202) first.

See [LICENSE](LICENSE).
