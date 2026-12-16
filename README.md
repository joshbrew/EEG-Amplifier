# EEG amplifiers and active electrodes

Choose a board by its connector and the job it needs to do. Each layout includes matching Fusion Electronics / EAGLE schematic and PCB files.

| [Adjustable electrode](CAD/ActiveElectrodes/README.md) | [Active reference](CAD/ActiveElectrodes/Reference/) | [Four-channel carrier](CAD/ActiveElectrodes/Signals/) |
|---|---|---|
| [![OPA4325 signal head](CAD/ActiveElectrodes/Electrode/Top.png)](CAD/ActiveElectrodes/README.md) | [![OPA325 reference buffer](CAD/ActiveElectrodes/Reference/Top.png)](CAD/ActiveElectrodes/Reference/) | [![Channel and reference sockets](CAD/ActiveElectrodes/Signals/Bottom.png)](CAD/ActiveElectrodes/Signals/) |
| **Amplify one channel.** Set gain with three solder links. | **Buffer one reference.** Use one for all channels or one per pair. | **Connect four channels.** Routes each signal to an external ADC. |

## Choose a design

| Design | When to use it | Files |
|---|---|---|
| **Selectable EEG / EMG** | One OPA4325 head with two EEG gains and one wider-band EMG setting. | [Assembly and jumper guide](CAD/ActiveElectrodes/README.md) |
| **Fixed EEG or EMG** | Build smaller signal heads without selector links. Each population has its own BOM and matched CAD. | [EEG](CAD/ActiveElectrodes/FixedEEG/) · [EMG](CAD/ActiveElectrodes/FixedEMG/) |
| **Five-wire quad amplifiers** | Choose a snap, castellations, lead pads or through-hole parts. JP2 carries the negative signal input on pin 5. | [Five layouts and wiring](CAD/DifferentialAmps/FiveWire/README.md) |
| **Four-wire quad amplifiers** | Keep the negative input on a separate pad or header. JP2 supplies power and returns a single-ended signal. | [Five layouts](#board-selection) · [BOM](CAD/DifferentialAmps/BOM.csv) · [Placement](CAD/DifferentialAmps/Placement.csv) |

**Before assembly** — Match the folder, filename and connector. The four-wire and five-wire boards share filenames. Use the schematic, board and parts list from the same folder. Historical TL084 filenames in the quad families use **TLV9064IDR** in the reviewed designs.

[Connectivity results](CAD/Connectivity.csv) cover 15 board and schematic pairs. The [older circuit studies](CAD/DifferentialAmps/quadamp/) and [OPA202 layouts](CAD/GainAmps/) remain separate. **Do not build the two OPA202 through-hole layouts as drawn.** Their feedback connects to pin 3, the non-inverting input.

These are research prototypes for evaluation with a signal simulator. No board in this repository has been qualified for connection to a person.

## Four-wire quad amplifier

Quad B amplifies a differential simulator signal and provides a single-ended output centered at **2.5 V**. All five two-layer layouts use the same 5 V circuit. At 10 Hz, the ideal model predicts **981 V/V** of gain, so a 100 µV peak-to-peak input produces about 98 mV peak-to-peak at AOUT.

> **Bench simulator only. Do not connect to a person.** The input pads connect directly to the amplifier inputs. The boards lack qualified patient protection and isolation. See [TI’s EEG front-end evaluation guide](https://www.ti.com/lit/ug/slau443b/slau443b.pdf).

## Schematic

![Quad B schematic showing all four amplifier stages, supply bypass and connector pinouts](images/schematic.PNG)

**Differential input.** R9 and R10 provide DC return paths to REFOUT. R2 sets the first stage’s reference to the same midpoint. The front-end ratios satisfy (R3/R2) × (R4/R1) = 1, giving the nominal transfer function

**VOD = REFOUT + 5.02 × (AIN+ − AIN−)**

**Midpoint.** R5 and R6 divide the 5 V reference feed in half. C4 filters the divider, and amplifier C buffers the resulting 2.5 V midpoint.

**Output.** Amplifier D inverts the signal. C1 blocks DC and C2 limits high-frequency gain. A positive step at AIN+ initially drives AOUT downward. AOUT then returns to the midpoint as long as both input stages remain linear.

## Board selection

Open each schematic and its matching board together in Fusion Electronics or EAGLE. The links below open the source files. The [board images](#board-images) show routing and dimensions.

| Layout | Amplifier | Size (mm) | CAD files |
|---|---|---:|---|
| SOIC-14 · Headers | [TLV9064IDR](https://www.ti.com/product/TLV9064/part-details/TLV9064IDR) | 21.59 × 11.80 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_TL084.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_TL084.brd) |
| SOIC-14 · Snap | [TLV9064IDR](https://www.ti.com/product/TLV9064/part-details/TLV9064IDR) | 26.00 × 12.08 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_MountHole.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_MountHole.brd) |
| SOIC-14 · Snap and castellations | [TLV9064IDR](https://www.ti.com/product/TLV9064/part-details/TLV9064IDR) | 24.17 × 11.10 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_MountHole_Castellated.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_MountHole_Castellated.brd) |
| TSSOP-14 · Headers | [OPA4377AIPWR](https://www.ti.com/product/OPA4377/part-details/OPA4377AIPWR) | 19.30 × 13.60 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_OPA4377.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_OPA4377.brd) |
| PDIP-14 · Through-hole | [TLV2374IN](https://www.ti.com/product/TLV2374/part-details/TLV2374IN) | 29.97 × 22.50 | [Schematic](CAD/DifferentialAmps/EEGAmp_Thruhole.sch) · [Board](CAD/DifferentialAmps/EEGAmp_Thruhole.brd) |

**Use TLV9064IDR on all three SOIC boards**, including the files named `EEGAmp_SMT_TL084`. The [TL084](https://www.ti.com/product/TL084) and [TL084B](https://www.ti.com/product/TL084B) require at least 7 V. Use the embedded footprints and verify the package suffix and pin 1 before assembly.

## Connections

**Connect both JP2.1 and JP2.2 to the same regulated +5 V bench supply.** JP2.2 feeds the divider. Supplying 2.5 V there would put REFOUT at 1.25 V.

| Contact | Mark | Connection |
|---|---|---|
| JP2.1 | 5 | VDD, +5 V |
| JP2.2 | R | VREF, divider feed at +5 V |
| JP2.3 | G | Ground |
| JP2.4 | O | AOUT, centered at 2.5 V. Check ADC input range before connection |
| JP3.1 or JP1.1 | M | REFOUT, buffered midpoint. The snap variants expose a separate M contact |
| JP3.2 or JP1.2 | + | AIN+, or the H1 snap ring |
| JP3.3 or JP1.3 | − | AIN−, or the separate minus contact |

The SMD header boards use JP3. The through-hole board uses JP1. On the snap boards, H1 carries AIN+ and the two separate contacts carry AIN− and REFOUT. Each board drives its own REFOUT. Keep this output lightly loaded and never tie it to ground or to another board’s REFOUT.

## Component values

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

## Frequency response and noise

The nominal gain factor is 5.02 × 4.42 MΩ / 22 kΩ, or about 1,009 V/V. R7 and C1 set the high-pass pole at 0.723 Hz. R8 and C2 set the low-pass pole at 43.91 Hz. Both poles affect the gain at 10 Hz.

![Modeled differential gain and thermal noise from the resistors and two simulated source impedances](images/noisecalc.PNG)

The noise estimate covers resistor thermal noise over 1–40 Hz at 300 K. Amplifier noise, electrode effects, interference and ADC noise require separate measurements.

- **Mains interference.** The filter passes substantial 50 and 60 Hz energy. Check for saturation before digitization and select anti-alias filtering for the ADC sample rate.
- **DC offset.** C1 follows the first two amplifiers. Reserving 0.25 V at each supply rail gives an ideal VOD limit of about ±448 mV of differential DC. Check the first amplifier’s output and both input common-mode ranges separately.
- **Common-mode rejection.** Independent 0.1% resistor tolerances can shift the ratio product by about 0.4%, limiting worst-case rejection from resistor mismatch alone to roughly 62 dB. Test with both balanced and unbalanced source impedances.
- **Output headroom.** At 10 Hz, ±2.25 V of output swing corresponds to about ±2.29 mV peak differential input in the ideal model.

## Simulator checkout

1. Inspect the board for shorts and verify IC orientation. Leave the ADC disconnected. Apply current-limited 5 V power and verify +5 V at pin 4 and ground at pin 11.
2. Drive both inputs from a common 2.5 V simulator through equal 10 kΩ resistors. After settling, check for approximately 2.5 V at pins 1, 7, 8 and 14. Stop if an output oscillates or sits at a rail.
3. Apply a 100 µV peak-to-peak differential sine wave at 10 Hz. Expect about 0.50 mV peak-to-peak at pin 7 and 98 mV peak-to-peak with inverted polarity at pin 14.
4. Sweep 0.5, 1, 5, 10, 20, 40, 50, 60 and 100 Hz. Check overload recovery, supply current and stability with the intended cable and ADC load.
5. Drive both inputs with the same tone. Measure common-mode rejection, then repeat with unequal source impedances. Record the noise bandwidth, fixture grounding and measured gain with each noise result.

## Board images

These top views show the routed boards with ground pours hidden. Red traces run on the top layer and blue traces run on the bottom. The reference labels identify components for assembly. The physical boards carry a pin-one dot on the front and a connector key on the back.

### SOIC-14 · Headers

![SOIC-14 · Headers, TLV9064IDR, 21.59 × 11.80 mm](images/ampsmt.PNG)

### SOIC-14 · Snap

![SOIC-14 · Snap, TLV9064IDR, 26.00 × 12.08 mm](images/ampsmtmounthole.PNG)

### SOIC-14 · Snap and castellations

![SOIC-14 · Snap and castellations, TLV9064IDR, 24.17 × 11.10 mm](images/ampsmtmountholecast.PNG)

### TSSOP-14 · Headers

![TSSOP-14 · Headers, OPA4377AIPWR, 19.30 × 13.60 mm](images/ampsmtOPA4377.PNG)

### PDIP-14 · Through-hole

![PDIP-14 · Through-hole, TLV2374IN, 29.97 × 22.50 mm](images/ampthroughole.PNG)

## Mechanical fit and fabrication

**Snap connection.** H1 is a 4.1 mm plated hole with an 8 mm land on AIN+. Check bore diameter, skirt clearance and retention on a coupon. Keep grounded hardware clear of the ring. The standard snap board uses 1.2 mm plated holes for AIN− and REFOUT.

**Castellated connection.** Specify [plated half-hole processing](https://www.pcbway.com/helpcenter/drill_hole_or_via_issues/Requirement_about_castellated_holes.html) for the two 1.2 mm signal contacts and all four 1.02 mm JP2 contacts. H1 remains a complete hole. Verify the six half-holes against the host board before panelization.

**Fabrication checks.** The boards use traces at least 0.16 mm wide, 0.20 mm via drills and 0.50 mm via lands. The PDIP row pitch is 7.62 mm. Verify mating dimensions against the CAD, refill both GND pours, inspect return paths and run ERC and DRC in Fusion. Review the half-hole intersections and final Gerber, mask, paste, drill and assembly files with the fabricator.

All five designs passed local schematic-to-pad mapping, polarity, routed continuity and nominal spacing checks. Hardware performance and production fit still require validation.

## References

EAGLE drawings by Josh Brewster. [Active electrode design reference](EEG_Active_electrode_design.pdf) by Abishek Parikh. See [LICENSE](LICENSE).

Additional resources include the [differential amplifier parts list](https://docs.google.com/spreadsheets/d/1rzFOKtwm5F1gYTblCt51H4664hxHK5iFGmpR6K0Omsg/edit?usp=sharing) and [gain stage parts list](https://docs.google.com/spreadsheets/d/1fu1xdZPcOAWwaKk6sFUOHw02OROvW1wCZvjth2xU8xA/edit?usp=sharing). Use the [component values](#component-values) above for Quad B.

The [circuit studies](CAD/DifferentialAmps/quadamp/) and [single-amplifier layouts](CAD/GainAmps/) are separate designs. **Do not build the two through-hole OPA202 layouts as drawn.** Their feedback connects to the non-inverting input on pin 3. See [TI’s OPA202 pinout](https://www.ti.com/product/OPA202).
