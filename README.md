# Active EEG and EMG electrodes

The **OPA4325 active electrode** amplifies one signal against a buffered reference. Three solder links set the analog gain and bandwidth. The same four-channel carrier accepts the adjustable electrode and the smaller fixed-gain versions.

| [Signal input and amplifier](CAD/ActiveElectrodes/Electrode/Electrode.sch) | [Gain and filter links](CAD/ActiveElectrodes/Electrode/Selectors.csv) |
|:---:|:---:|
| ![OPA4325 electrode, sense contact at left and five-pin JST SH connector at right](CAD/ActiveElectrodes/Electrode/Top.png) | ![Reverse of the same electrode showing L, M and H solder links](CAD/ActiveElectrodes/Electrode/Bottom.png) |
| **20.50 × 11.95 mm** · Right-angle JST SH | **101** is the default EEG setting |

[Assembly and wiring guide](CAD/ActiveElectrodes/README.md) · [Schematic](CAD/ActiveElectrodes/Electrode/Electrode.sch) · [PCB](CAD/ActiveElectrodes/Electrode/Electrode.brd) · [BOM](CAD/ActiveElectrodes/Electrode/BOM.csv) · [Placement](CAD/ActiveElectrodes/Electrode/Placement.csv)

## Choose the gain

Read the links in **L, M, H** order. A **1** means connected and a **0** means open. The carrier scales the head output by 0.4 before the ADC. The values below are nominal gain magnitudes before digital filtering.

| Mode | Links | Head gain | Gain at ADC input | Use |
|---|:---:|---:|---:|---|
| **EEG** | 101 | 229× | 91× | Start here for more headroom during motion or large input transients. |
| **High-gain EEG** | 001 | 1,006× | 402× | Use for smaller signals after checking for clipping at the head and ADC. |
| **EMG** | 010 | 75× | 30× | Capture faster muscle signals with lower gain and wider bandwidth. |

The EEG settings support **1–45 Hz**, **30–50 Hz** and **0.5–100 Hz** analysis on the same hardware. The EMG profile targets **20–450 Hz**. Those bands are selected in software. See the [analog corner frequencies](CAD/ActiveElectrodes/Electrode/Analog.csv) and [jumper settings](CAD/ActiveElectrodes/Electrode/Settings.csv).

## Input circuit

On the adjustable electrode, **R11 and R12 are 68 kΩ each**. Together they place 136 kΩ in series with the sensing contact. The 47 MΩ bias path sets the DC return. For an ideal low-impedance source, the resistor divider passes about **99.7%** of the input voltage to the first amplifier. Source impedance and input capacitance affect the actual response.

The buffered reference enters the signal head through **R13 and R14 at 470 Ω each**. The separate OPA325 reference board has its own pair of 68 kΩ input resistors. The divider calculation describes signal amplitude only. Resistor noise, amplifier noise and interference must be evaluated separately.

## Connect up to four channels

| [OPA325 reference buffer](CAD/ActiveElectrodes/Reference/) | [Four-channel carrier](CAD/ActiveElectrodes/Signals/) |
|:---:|:---:|
| ![Reference buffer with right-angle JST SH connector](CAD/ActiveElectrodes/Reference/Top.png) | ![Carrier with four signal sockets and two reference sockets](CAD/ActiveElectrodes/Signals/Bottom.png) |
| One buffer per reference | Four signal inputs and two reference banks |

* **One shared reference** — Connect the signal heads to J11–J14 and one reference to J17. Leave J9 intact and J18 empty.
* **Two references** — Disconnect power, cut J9 and verify that the two banks are isolated. J17 serves channels 0–1 and J18 serves channels 2–3. Disconnect the second buffer before rejoining J9.
* **Controller** — J6 connects to the BLE 6 Node. The controller provides the ADC. The carrier also requires a floating 5 V fixture supply at J5.

## Fixed-gain options

The two fixed heads share a compact layout. Choose the BOM before assembly.

| Assembly | C1 | C2 | R8 | Files |
|---|---:|---:|---:|---|
| **Fixed EEG** | 47 µF | 150 pF | 4.42 MΩ | [Schematic](CAD/ActiveElectrodes/FixedEEG/FixedEEG.sch) · [Board](CAD/ActiveElectrodes/FixedEEG/FixedEEG.brd) · [BOM](CAD/ActiveElectrodes/FixedEEG/BOM.csv) |
| **Fixed EMG** | 1 µF | 330 pF | 330 kΩ | [Schematic](CAD/ActiveElectrodes/FixedEMG/FixedEMG.sch) · [Board](CAD/ActiveElectrodes/FixedEMG/FixedEMG.brd) · [BOM](CAD/ActiveElectrodes/FixedEMG/BOM.csv) |

## Earlier designs

The [four-wire quad amplifiers](CAD/DifferentialAmps/) and [five-wire quad amplifiers](CAD/DifferentialAmps/FiveWire/) have separate assembly guides, schematics and board images. Use the gain and noise figures for the exact circuit you build. Match the connector and folder before ordering parts.

The [circuit studies](CAD/DifferentialAmps/quadamp/) and [OPA202 layouts](CAD/GainAmps/) are retained for reference. **Do not build the two through-hole OPA202 designs as drawn.** Their feedback connects to the non-inverting input.

## Verification

[Connectivity checks](CAD/Connectivity.csv) cover 15 schematic and board pairs. Evaluate these prototypes with an electrode simulator. No human-use safety qualification or measured noise floor is claimed.

EAGLE drawings by Josh Brewster. [Active electrode design reference](EEG_Active_electrode_design.pdf) by Abishek Parikh. [License](LICENSE).
