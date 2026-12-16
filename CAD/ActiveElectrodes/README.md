# Active EEG and EMG electrodes

One **OPA4387 signal head** amplifies the difference between its input and a buffered reference. The **OPA387 reference** can serve four heads together or two heads in a split pair. The carrier sends four analog outputs to the BLE 6 Node through J6. The ADC and controller are external to this repository.

| Signal head | Selector links |
|---|---|
| ![Electrode component side](Electrode/Top.png) | ![L M H links on the reverse](Electrode/Bottom.png) |

## Choose a signal head

| Assembly | Schematic and layout | Assembly files |
|---|---|---|
| **Selectable** · 20.50 × 11.95 mm | [Schematic](Electrode/Electrode.sch) · [Board](Electrode/Electrode.brd) | [BOM](Electrode/BOM.csv) · [Placement](Electrode/Placement.csv) · [Selector map](Electrode/Selectors.csv) |
| **Fixed EEG** · high gain | [Schematic](FixedEEG/FixedEEG.sch) · [Board](FixedEEG/FixedEEG.brd) | [BOM](FixedEEG/BOM.csv) · [Placement](FixedEEG/Placement.csv) · [Assembly](FixedEEG/Top.png) |
| **Fixed EMG** · wider bandwidth | [Schematic](FixedEMG/FixedEMG.sch) · [Board](FixedEMG/FixedEMG.brd) | [BOM](FixedEMG/BOM.csv) · [Placement](FixedEMG/Placement.csv) · [Assembly](FixedEMG/Top.png) |
| **Reference buffer** | [Schematic](Reference/Reference.sch) · [Board](Reference/Reference.brd) | [BOM](Reference/BOM.csv) · [Placement](Reference/Placement.csv) · [Pins](Reference/Pinout.csv) |
| **Four-channel carrier** | [Schematic](Signals/Signals.sch) · [Board](Signals/Signals.brd) | [BOM](Signals/BOM.csv) · [Placement](Signals/Placement.csv) · [Pins](Signals/Pinout.csv) |

Fit **OPA4387PWR** on the three signal head options. Pin 1 is output A, pin 4 is the positive supply and pin 11 is ground. Fit **OPA387DBVR** on the underside of the reference board. Pin 1 is the output, pin 2 is ground and pin 5 is the positive supply. See [TI pin diagrams, pages 3–4](https://www.ti.com/lit/ds/symlink/opa4387.pdf#page=3). Keep the 100 nF supply bypass at C3 on the signal head and C1 on the reference. The carrier has a separate BOM.

Each folder also includes its EAGLE component library. Match each assembly to its own files. PCB features such as the input land and cuttable copper links require no purchased part.

## Set the gain

**Start with 101.** Read the three digits in L, M, H order. A 1 means that copper or solder connects the pads. A 0 means an open gap. Change links with all power removed and check continuity before powering the fixture.

| Use | L · SJ1 | M · SJ2 | H · SJ3 | Head gain | Gain at ADC input | Nominal analog corners |
|---|---|---|---|---:|---:|---|
| **EEG · 101** | Closed | Open | Closed | 229× | 91× | 0.154 and 240 Hz |
| **EEG · 001** | Open | Open | Closed | 1,006× | 402× | 0.154 and 240 Hz |
| **EMG · 010** | Open | Closed | Open | 75× | 30× | 7.39 and 1,460 Hz |

From the factory state, open L for high gain. For EMG, open L and H and bridge M. Never close L and M together. To return to 101, open M first and bridge L and H. SJ1 and SJ3 each appear on a single net in the as-routed schematic because the factory copper is intact.

L places 1.30 MΩ and 510 pF across the feedback network. M adds 357 kΩ and 180 pF. Opening H inserts 1 µF in series with C1. Leave R8 and C2 fitted. These [calculated gain magnitudes](Electrode/Analog.csv) include a 0.4 carrier divider in the ADC column. The last gain stage inverts. Actual capacitor bias, electrode impedance, tolerances and overload limit the usable response.

**Digital bands** — 1–45 Hz, 30–50 Hz and 0.5–100 Hz use the same EEG hardware. The proposed EMG band is 20–450 Hz. Filtering happens after sampling. The solder links set the analog response. No firmware is included.

The fixed boards omit the three links. Fixed EEG uses 47 µF, 150 pF and 4.42 MΩ at C1, C2 and R8. Fixed EMG uses 1 µF, 330 pF and 330 kΩ. These are separate assembly options on the same fixed layout.

## Wire the carrier

| Carrier cable side | Reference buffer |
|---|---|
| ![Four signal inputs and two reference sockets](Signals/Bottom.png) | ![Reference electrode with right-angle connector](Reference/Top.png) |

Use straight-through five-position JST SH cables. The heads use **SM05B-SRSS-TB** right-angle connectors. The carrier uses **BM05B-SRSS-TB** vertical connectors. Verify pin numbers on both ends before applying power.

| Pin | Signal head JP2 | Reference head J1 |
|---|---|---|
| 1 | VHEAD supply | VHEAD supply |
| 2 | Divider feed from VHEAD | Divider feed from VHEAD |
| 3 | Ground | Ground |
| 4 | Amplified channel output | Buffered reference output |
| 5 | Buffered reference input | Diagnostic stimulus through 1 MΩ. Leave open during acquisition. |

* **Channels 0–3** use J11–J14. Headers J1–J4 duplicate those inputs. Use only one connection per channel.
* **Shared reference** uses one buffer on J17 with J9 intact. Leave J18 empty.
* **Split references** use J17 for channels 0–1 and J18 for 2–3. With power removed, cut J9 and check that J17 pin 4 is isolated from J18 pin 4 before adding the second buffer. Disconnect the second buffer before rejoining J9.
* **Three-pin reference headers** J7 and J8 use a different pin order from the five-pin sockets. Follow the [carrier pin list](Signals/Pinout.csv).
* **Fixture supply** enters J5 as floating regulated 5 V. The carrier provides approximately 4.4 V at VHEAD. J6 also requires the Node accessory supply. The carrier EEPROM identifies the carrier. Record the head type and link positions separately.

## Noise estimates

[Input-referred noise by band](../../Noise/README.md) · [Fixed and selectable head results](../../Noise/Results.csv)

## Verification

Use a passive electrode simulator. With power off, verify every cable and check the J9 state. Confirm the two supply feeds and midpoint before injecting a small differential signal. Measure head output on pin 4 and then the corresponding ADC input. Check gain, polarity, common-mode pickup, overload recovery and noise for each selected bandwidth.

These assemblies have no demonstrated medical safety or isolation rating. Do not connect them to a person.

[Return to the amplifier index](../../README.md)
