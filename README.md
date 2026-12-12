# Quad P2 · Compact differential EEG input prototypes

**Bench simulator only. Do not connect these boards to a person.** P2 is an engineering study of current limiting and input protection for an active electrode. It has no isolation barrier or medical rating. The amplifier, signal reference, power supply and output share a circuit.

Each of the five boards takes a differential input from two simulator contacts. Each contact passes through **two separate 1 MΩ resistors** before it reaches a diode, bias resistor or amplifier input. The reference contact is a sensing input. The amplifier's buffered midpoint stays inside the circuit.

[Shared reference and system safety](SAFETY.md) · [Parts list](BOM.csv) · [CAD check results](validation/layout-checks.csv) · [Reference model](validation/reference.py)

## Board selection

Use the schematic and board from the same row. This is a separate design set. The files retain the original names for compatibility with the repository layout. Use P2 as a matched set. The board outlines and contact locations differ from P1 and Quad B. Recheck carrier fit and snap placement before reusing a fixture.

| Layout | Amplifier | Size in mm | Fusion Electronics / EAGLE |
|---|---|---:|---|
| SOIC · Lead pads | [TLV9064IDR](https://www.ti.com/product/TLV9064) | 22.32 × 11.30 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_TL084.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_TL084.brd) |
| SOIC · Snap | TLV9064IDR | 30.30 × 11.30 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_MountHole.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_MountHole.brd) |
| SOIC · Snap and castellations | TLV9064IDR | 28.85 × 11.30 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_MountHole_Castellated.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_MountHole_Castellated.brd) |
| TSSOP · Lead pads | [OPA4377AIPWR](https://www.ti.com/product/OPA4377) | 22.67 × 10.70 | [Schematic](CAD/DifferentialAmps/EEGAmp_SMT_OPA4377.sch) · [Board](CAD/DifferentialAmps/EEGAmp_SMT_OPA4377.brd) |
| PDIP · Axial resistors and SMD diodes | [TLV2374IN](https://www.ti.com/product/TLV2374) | 39.57 × 20.40 | [Schematic](CAD/DifferentialAmps/EEGAmp_Thruhole.sch) · [Board](CAD/DifferentialAmps/EEGAmp_Thruhole.brd) |

The legacy TL084 filename refers to the SOIC footprint family. Fit **TLV9064IDR**. The PDIP board uses through-hole passives and amplifier with two SOT23 diode packages. A stand-alone fixture can use the SOIC lead-pad version to avoid snap tooling and half-hole processing.

## Mechanical and assembly notes

The TSSOP board uses the least rectangular area at 242.6 mm². The SOIC lead board is 0.35 mm shorter. The smallest snap version uses castellations. A standard plated-hole snap board adds 1.45 mm of length.

Both PCB faces need clearance. On SMD boards the amplifier and current limiters face up. D1, D2, R5–R10 and C1–C4 are on the back. The PDIP layout puts D1 and D2 on the back between the amplifier pin rows. Allow for underside components, stencil and assembly access, lead trimming and an insulating enclosure. Price two-sided assembly before ordering. The illustrations show the bottom looking directly at the underside.

The snap center is 4.75 mm from the left and 6.25 mm from the lower edge in the top view. On the castellated version EN sits 7.10 mm from the left on the lower edge. The four JP2 half-holes are on the right edge at 2.54 mm pitch. Use an appropriate carrier cutout or supported mounting arrangement to avoid underside component interference. Verify dimensions in the CAD before making a carrier.

## Common schematic

![P2 electrical diagram including the current limiting resistors, rail steering diodes, four amplifier stages and connector assignments](images/schematic.PNG)

### Simulator and host connections

| Contact | Function | Connection |
|---|---|---|
| EP or H1 · + | SIG_P | Simulator sense input through R11 and R12 |
| EN · − | SIG_N | Simulator reference input through R13 and R14 |
| JP2.1 · 5 | VDD | Regulated +5 V bench supply |
| JP2.2 · R | VREF | Same +5 V supply for the divider |
| JP2.3 · G | GND | Host circuit return |
| JP2.4 · O | AOUT | Analog output centered at 2.5 V nominal |

**The R marking means divider power.** Never use it as the electrode reference. Keep JP2 internal to the fixture. EP and EN are individual 1 mm drilled solder pads on 5.08 mm centers on the SMD lead versions and 8 mm centers on the PDIP version. Snap versions use H1 in place of EP. H1 has a 4.1 mm bore and an 8 mm land. EN remains a separate 1 mm contact. Cover all circuitry and hardware except the intended simulator contacts.

External input conditioning for a simulator belongs in series with EP/H1 and EN. There are no taps around the limiting resistors. External power and data isolation belongs at the host boundary and must cover every conductive path. See [the system review](SAFETY.md) before selecting an interface or sharing a reference.

### Input network

- R11–R14 each use 1 MΩ. Keep the four parts physically separate. Match the two paths and verify resistance after environmental stress. Use the 1206 patterns on the SMD boards or 7.62 mm pitch axial patterns on the PDIP board. Final manufacturer part numbers and pulse ratings remain open.
- D1 and D2 use [Nexperia BAV199](https://assets.nexperia.com/documents/data-sheet/BAV199.pdf). Pin 1 connects to GND, pin 2 to VDD and pin 3 to the corresponding amplifier input. The white dot marks pin 1. The diodes can steer excess input current into the rails. Their forward drop may allow internal amplifier clamps to conduct first. Verify powered and unpowered behavior, reverse leakage, rail injection and overload recovery.
- R9 and R10 return the two inputs to the internal midpoint through 10 MΩ each. With negligible source impedance the input attenuation is 10/12. The nominal linear response is VOD = REFOUT + 5.02 × (AIN+ − AIN−). The final amplifier inverts and AC couples this signal. C1 comes after the input amplifiers, so DC offsets can still saturate those stages.
- The ground polygons start on the amplifier side of the limiters. Neither a ground plane nor a bypass capacitor spans the raw contacts and the amplifier. Keep the underside of the contact and resistor region free of conductive mounting hardware, carrier copper and contamination.

### Assembly and model

The [parts list](BOM.csv) covers every fitted location and PCB contact. It is a design BOM, pending sourcing and qualification. In the SMD core R1–R10 and C2–C4 use 0402, with a 0603 footprint for C1. For the PDIP core check the 5.08 mm pitch axial parts and 2.54 mm radial capacitor pitch. Check the nonpolar 10 µF capacitor's effective capacitance, leakage, vibration sensitivity and fit. Check bottom component orientation against the land pattern and verify bypass performance with the actual host and cable.

![Modeled differential gain and resistor noise](images/noisecalc.PNG)

At 10 Hz the ideal gain magnitude is **817.35 V/V**. A 100 µV peak-to-peak differential stimulus centered on 2.5 V produces about 81.7 mV peak-to-peak at AOUT. The nominal poles are 0.723 Hz and 43.91 Hz. The response at 60 Hz is still about 496 V/V. Check headroom, mains pickup and ADC anti-alias filtering in the full signal chain.

The model used the netlist of each board with ideal amplifiers, stiff rails and nonconducting diodes. The noise calculation uses two 10 kΩ sources, integrates resistor thermal noise from 1 to 40 Hz at 300 K, then divides output RMS by the nominal 10 Hz gain. The **1.62 µV RMS** estimate excludes real amplifier and diode noise, contact effects, interference and ADC noise. Measure the actual noise floor with a simulator.

## Routing views

Each image shows the corresponding side’s routed traces and components with ground fills hidden. Reference overlays are assembly aids. The silkscreen uses a smaller selection of labels. The schematic above is a common circuit drawing checked against all five netlists. Open the source files for the editable sheets.

### SOIC · Lead pads
![SOIC lead layout](images/ampsmt.PNG)

### SOIC · Snap
![SOIC snap layout](images/ampsmtmounthole.PNG)

### SOIC · Snap and castellations
![SOIC castellated snap layout](images/ampsmtmountholecast.PNG)

### TSSOP · Lead pads
![TSSOP layout](images/ampsmtOPA4377.PNG)

### PDIP · Axial and SMD
![PDIP layout](images/ampthroughole.PNG)

## CAD review

The five P2 layouts preserve all P1 pin-to-net assignments, package names and nominal values. The [local checks](validation/layout-checks.csv) compared schematic pin assignments to all 62 pads per board, checked connected copper on 18 nets without relying on fills, and checked input topology and nominal different-net spacing. The raw-to-core column measures unfilled copper from SIG_P or SIG_N to the nearest net other than the four raw and intermediate nets. The SMD clearance by this measure is 7.30 mm. The PDIP layout folds the axial chains into two corners and measures 9.59 mm, down from P1’s 16.34 mm. This geometric measurement gives no credit for medical insulation, creepage or component ratings.

Before making bench coupons, run native Fusion ERC and DRC, refill both polygons, verify the land patterns, inspect mechanical tolerances and review mask, paste, drill and copper exports. The smallest trace is 0.16 mm. Vias use 0.20 mm drills and 0.50 mm lands. For the castellated layout confirm [PCBWay half-hole processing](https://www.pcbway.com/helpcenter/drill_hole_or_via_issues/Requirement_about_castellated_holes.html) for EN and the four JP2 contacts. The intentional edge intersections need review. Check the snap skirt and strain relief on a mechanical coupon.

Based on the EEG amplifier drawings by Josh Brewster and the active electrode design reference by Abishek Parikh. P2 is a modified bench design. See [LICENSE](LICENSE).

