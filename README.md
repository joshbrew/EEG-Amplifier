# Active EEG and EMG electrodes

[Board gallery](images/README.md) · [Libraries](CAD/libraries/README.md) · [Schematics and parts](CAD/ActiveElectrodes/README.md) · [Noise analysis](Noise/README.md) · [Original reference PDF](EEG_Active_electrode_design.pdf)

The **OPA4387 active electrode** amplifies one signal against a buffered reference. Three solder links set the analog gain and bandwidth. The same four-channel carrier accepts the adjustable electrode and the smaller fixed-gain versions.

| [Signal input and amplifier](CAD/ActiveElectrodes/Electrode/Electrode.sch) | [Gain and filter links](CAD/ActiveElectrodes/Electrode/Selectors.csv) |
|:---:|:---:|
| ![OPA4387 electrode, sense contact at left and five-pin JST SH connector at right](CAD/ActiveElectrodes/Electrode/Top.png) | ![Reverse of the same electrode showing L, M and H solder links](CAD/ActiveElectrodes/Electrode/Bottom.png) |
| **20.50 × 11.95 mm** · Right-angle JST SH | **101** is the default EEG setting |

[Assembly and wiring guide](CAD/ActiveElectrodes/README.md) · [Schematic](CAD/ActiveElectrodes/Electrode/Electrode.sch) · [PCB](CAD/ActiveElectrodes/Electrode/Electrode.brd) · [BOM](CAD/ActiveElectrodes/Electrode/BOM.csv) · [Placement](CAD/ActiveElectrodes/Electrode/Placement.csv)

**Assembly** — Fit [OPA4387PWR](https://www.ti.com/product/OPA4387/part-details/OPA4387PWR) at U1 on each signal head and [OPA387DBVR](https://www.ti.com/product/OPA387/part-details/OPA387DBVR) at U1 on the reference. The carrier uses its own TLV9064 and TLV9061 buffers.

## Choose the gain

Read the links in **L, M, H** order. A **1** means connected and a **0** means open. The carrier scales the head output by 0.4 before the ADC. The values below are nominal gain magnitudes before digital filtering.

| Mode | Links | Head gain | Gain at ADC input | Use |
|---|:---:|---:|---:|---|
| **EEG** | 101 | 229× | 91× | Start here for more headroom during motion or large input transients. |
| **High-gain EEG** | 001 | 1,006× | 402× | Use for smaller signals after checking for clipping at the head and ADC. |
| **EMG** | 010 | 75× | 30× | Capture faster muscle signals with lower gain and wider bandwidth. |

The EEG settings support **1–45 Hz**, **30–50 Hz** and **0.5–100 Hz** analysis on the same hardware. The EMG profile targets **20–450 Hz**. Those bands are selected in software. See the [analog corner frequencies](CAD/ActiveElectrodes/Electrode/Analog.csv) and [jumper settings](CAD/ActiveElectrodes/Electrode/Settings.csv).

## Theoretical input noise

The estimates include the signal head, active reference, four-channel carrier and ADS131M04 at gain 1. Each column gives **nV RMS** referred to the voltage difference between the two contacts at 300 K. The 10 kΩ column includes the thermal noise of a 10 kΩ simulator resistor at each input.

### Recording profiles

| Profile | Links | Frequency | 0 Ω per input | 10 kΩ per input |
|---|:---:|---:|---:|---:|
| General EEG | 101 | 1–45 Hz | 473 | **489** |
| Low gamma | 101 | 30–50 Hz | 332 | **344** |
| Broadband EEG | 101 | 0.5–100 Hz | 707 | **733** |
| EMG | 010 | 20–450 Hz | 1,466 | **1,518** |

![Filtered noise for the four recording profiles with 10 kΩ at each input](Noise/BandNoise.png)

### EEG analysis bands

The table below uses ideal frequency boundaries at setting 101. A real filter also passes some noise outside those boundaries. With 10 kΩ sources, the 30–50 Hz result is **327 nV** with ideal boundaries and **344 nV** with the saved gamma filter. Gamma ranges overlap and should be interpreted separately.

| Band | Frequency | 0 Ω per input | 10 kΩ per input |
|---|---:|---:|---:|
| Delta | 0.5–4 Hz | 132 | **137** |
| Theta | 4–8 Hz | 141 | **146** |
| Alpha | 8–13 Hz | 158 | **164** |
| Beta | 13–30 Hz | 291 | **301** |
| Low gamma | 30–50 Hz | 316 | **327** |
| Upper gamma | 50–100 Hz | 499 | **516** |
| Gamma subset | 30–80 Hz | 491 | **509** |
| Gamma | 30–100 Hz | 573 | **594** |

These estimates describe device and resistor noise under controlled conditions. Electrode contact effects, muscle activity, motion and interference can raise measured noise. The model extrapolates the amplifier’s typical 1 kHz current noise into the EEG band. The predicted values are not guaranteed detection thresholds.

[Model and assumptions](Noise/README.md) · [All 22 filtered cases](Noise/Results.csv) · [EEG bands](Noise/Bands.csv) · [Filter coefficients](Noise/Profiles.json)

## Input circuit

On the adjustable electrode, **R11 and R12 are 68 kΩ each**. Together they place 136 kΩ in series with the sensing contact. The 47 MΩ bias path sets the DC return. For an ideal low-impedance source, the resistor divider passes about **99.7%** of the input voltage to the first amplifier. Source impedance and input capacitance affect the actual response.

The buffered reference enters the signal head through **R13 and R14 at 470 Ω each**. The separate OPA387 reference board has its own pair of 68 kΩ input resistors. The divider calculation describes signal amplitude only. Resistor noise, amplifier noise and interference must be evaluated separately.

## Connect up to four channels

| [OPA387 reference buffer](CAD/ActiveElectrodes/Reference/) | [Four-channel carrier](CAD/ActiveElectrodes/Signals/) |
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

## Verification

[Connectivity checks](CAD/Connectivity.csv) cover the selectable signal electrode, fixed EEG and EMG builds, active reference and four-channel carrier. The fixed builds share a layout. The reference and carrier are common to all three signal-head configurations.

Evaluate the assemblies with a passive electrode simulator. Hardware noise and human-use safety have not been validated.

EAGLE drawings by Josh Brewster. Original [active electrode design reference](EEG_Active_electrode_design.pdf) by Abishek Parikh. [License](LICENSE).
