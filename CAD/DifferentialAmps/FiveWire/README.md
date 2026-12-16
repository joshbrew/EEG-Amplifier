# Five-wire quad amplifiers

These five layouts take a differential input and provide a single-ended output centered on the buffered midpoint. Choose a mechanical layout below. The snap and lead versions use the same input circuit.

[Parts by layout](BOM.csv) · [Placement coordinates](Placement.csv) · [Four-wire family](../../../README.md)

## JP2 wiring

| Pin | Signal | Connection |
|---|---|---|
| 1 | VDD | Regulated 5 V fixture supply |
| 2 | VREF | Same 5 V supply for the midpoint divider |
| 3 | GND | Fixture return |
| 4 | AOUT | Amplified output to the measuring instrument |
| 5 | SIG_N | Negative signal input, also present at EN |

Apply the positive simulator lead to EP or H1. Use either EN or JP2 pin 5 for the negative lead. The two points share a net. REFOUT is the internal buffered midpoint. Driving pin 2 with 2.5 V would halve the intended midpoint.

Each input passes through two 1 MΩ series resistors to a BAV199 clamp and a 10 MΩ bias return. The input network attenuates the signal. The four-wire gain plot does not include these resistors. C1 and R7 set the nominal 0.72 Hz high-pass corner. R8 and C2 set the nominal 43.9 Hz feedback pole.

The through-hole layout also uses surface-mount clamp diodes. Check the package column before ordering. For the castellated snap layout, quote the edge contacts as plated half-holes. Inspect the snap and the edge contacts on samples before production.

**Simulator use only.** These 5 V layouts are separate from the [JST SH carrier system](../../ActiveElectrodes/README.md). The input networks do not establish patient isolation or medical qualification.

## Layouts


### SOIC-14 · Leads

[Schematic](EEGAmp_SMT_TL084.sch) · [Board](EEGAmp_SMT_TL084.brd)

![SOIC-14 · Leads routing](images/ampsmt.PNG)

### SOIC-14 · Snap

[Schematic](EEGAmp_SMT_MountHole.sch) · [Board](EEGAmp_SMT_MountHole.brd)

![SOIC-14 · Snap routing](images/ampsmtmounthole.PNG)

### SOIC-14 · Castellated snap

[Schematic](EEGAmp_SMT_MountHole_Castellated.sch) · [Board](EEGAmp_SMT_MountHole_Castellated.brd)

![SOIC-14 · Castellated snap routing](images/ampsmtmountholecast.PNG)

### TSSOP-14 · Leads

[Schematic](EEGAmp_SMT_OPA4377.sch) · [Board](EEGAmp_SMT_OPA4377.brd)

![TSSOP-14 · Leads routing](images/ampsmtOPA4377.PNG)

### PDIP-14 · Through-hole

[Schematic](EEGAmp_Thruhole.sch) · [Board](EEGAmp_Thruhole.brd)

![PDIP-14 · Through-hole routing](images/ampthroughole.PNG)
