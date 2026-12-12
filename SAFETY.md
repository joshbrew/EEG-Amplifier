# P2 engineering review · U.S. home EEG concept

**Release status — electrical simulator only. No human connection.** These files address the amplifier end of a possible future wearable. No applied-part classification, isolation rating, medical compliance, ESD immunity, defibrillator protection or clinical performance has been established.

## Reference architecture

Use separate sense and reference terminals on the simulator. EN senses a voltage through its own pair of resistors. The host's GND and JP2.2 divider feed must stay away from both contacts. REFOUT is driven by a local op amp. Never join REFOUT nodes across boards or use them as external contacts.

**Treat a shared physical reference as a separate design decision.** Do not parallel the EN pads for a wearable. The shunt paths add, the reference load falls, and common-mode pickup becomes differential error. The preferred next design to evaluate is one dedicated, current-limited reference acquisition path, with sharing after acquisition in the host. That requires a compatible acquisition architecture, a defined bias return, and a fresh review of all simultaneous contact paths. These boards do not implement that architecture.

An inline simulator fixture may insert additional series components between the source and the two marked contacts. No power or midpoint connection is needed at that interface. A resistor added only in a common reference wire would unbalance the inputs and cannot address leakage through other parts of a system.

## Static stress example

Assume a hypothetical DC potential of 5.5 V across a complete branch, a return path, no bypass, and two 1 MΩ resistors each at 990 kΩ. This is a sensitivity example, independent of the nominal 5 V supply. Neither the supply nor the contact voltage is hardware-limited to 5.5 V by this board.

One intact path gives 5.5 V / 1.98 MΩ = **2.78 µA**. With one resistor shorted, 5.5 V / 990 kΩ = **5.56 µA**. For N parallel reference paths under that same artificial stress in the same direction, multiply the intact result by N. A single short in one path raises that factor to N + 1.

| EN branches | Nominal load at EN | All strings intact | One resistor shorted in one branch |
|---:|---:|---:|---:|
| 1 | 12 MΩ | 2.78 µA | 5.56 µA |
| 2 | 6 MΩ | 5.56 µA | 8.33 µA |
| 4 | 3 MΩ | 11.11 µA | 13.89 µA |
| 8 | 1.5 MΩ | 22.22 µA | 25.00 µA |
| 16 | 0.75 MΩ | 44.44 µA | 47.22 µA |

The load column assumes linear operation with a stiff midpoint, including the 10 MΩ return. The stress columns deliberately place the whole voltage across the series pair alone. They describe branch arithmetic, **not measured patient leakage, patient auxiliary current, a regulatory test condition or an allowable channel count**. No values apply to mains, high-energy pulses, a bridge over both resistors, or exposed powered hardware.

Run [reference.py](validation/reference.py) with Python 3 to vary the assumptions. For example, `python validation/reference.py --modules 8 --volts 5.5 --source-ohms 10000` prints the table and the ideal rejection from source loading alone. For N reference branches sharing one 10 kΩ source and a sense branch with its own 10 kΩ source, the two input factors are 10 MΩ / (12 MΩ + N × 10 kΩ) and 10 MΩ / (12 MΩ + 10 kΩ). At N = 16, the loading alone limits this idealized rejection to about 38 dB. Real performance also depends on impedance versus frequency, bias and leakage currents, source imbalance and resistor matching.

## Host interface and verification work

The low-voltage side of a future system includes the amplifier, ADC, battery, local regulator, all input circuitry and any reference or bias electronics. A battery reduces the need for an external power path. It provides no assurance against a fault elsewhere. Prefer a self-contained battery and wireless architecture with a physical arrangement that prevents simultaneous charging or wired servicing and contact access. Assess bypasses and single faults. If conductive external ports remain possible, specify and verify the required isolation across both supply and signals including shields, debug pads, accessories and shared equipment. No spare pin can implement that isolation.

| Review item | Evidence still needed |
|---|---|
| Local faults | Confirm each resistor's voltage, pulse, tolerance, humidity and failure data. Independently review opens, shorts, common-cause bridges, diode faults, rail reversals, back-power, loss of return and host overvoltage. Verify detection of unusable or saturated channels. |
| Whole system | Establish intended use, exact host, maximum number of contacts, applied-part classification, protection means and applicable limits. A qualified medical electrical safety lab must evaluate leakage and auxiliary currents in normal and relevant single-fault configurations, including all simultaneous leads and accessories. |
| Signal quality | On an electrical phantom, measure input impedance, offsets, gain, polarity, noise, common-mode rejection, overload recovery, lead disconnection and reconnection, ADC range and cable stability. Vary source impedances, temperature and supply state. Check for misleading signals during disturbances. |
| Enclosure and leads | Prevent contact with solder, copper, fasteners, host pins or cable shields. Verify connector misconnection resistance, strain relief, snap retention, moisture, cleaning, wear, heat, ingress, materials and contact duration. A solder mask or unverified coating cannot be counted as a patient protection barrier. |
| Immunity and hazards | Assess EMC, ESD, radio proximity and foreseeable home equipment interactions. Have a qualified lab determine transient, defibrillator-related and other applicable tests. The BAV199 network has no such rating as an assembly. |
| Home use | Assess foreseeable lay-user errors, charger substitution, damaged insulation, children, pets, storage, humidity and loss of essential performance. Document mitigations, verification and residual risk before any human-use decision. |

## U.S. review references

- [IEC 60601-1](https://webstore.iec.ch/en/publication/67497) provides general safety and essential performance requirements. [IEC 80601-2-26](https://webstore.iec.ch/en/publication/92074) covers electroencephalographs including home systems. Check the exclusions in [FDA recognition 17-23](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=47162).
- Review [IEC 60601-1-2 for EMC](https://webstore.iec.ch/en/publication/67554), [FDA recognition of IEC 60601-1-11](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/detail.cfm?standard__identification_no=41535) and [FDA home-use design guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/design-considerations-devices-intended-home-use).
- Evaluate the cable and connectors under [21 CFR Part 898](https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol8/xhtml/CFR-2024-title21-vol8-part898.html). Review biological risks of all contacting materials using [FDA guidance on ISO 10993-1](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-international-standard-iso-10993-1-biological-evaluation-medical-devices-part-1-evaluation-and). Use [ISO 14971](https://www.iso.org/standard/14971) to structure risk management.

These references guide a design review. Determine applicable editions, U.S. deviations and the regulatory pathway for the finished device with qualified specialists.

