# Noise by signal band

[Amplifiers](../README.md) · [Results for every configuration](Results.csv) · [Model](model.py) · [Filter coefficients](Profiles.json) · [Cross-check](verify.py)

These are **theoretical differential input-referred RMS values**, expressed in microvolts. They describe a stationary simulator signal with one active electrode, one powered reference, channel 0 of the carrier and the external BLE 6 Node ADC. The input is the difference between the two contact voltages. The nominal temperature is 300 K.

![Four filtered noise spectra](BandNoise.png)

## How to read the results

* **Board resistors** includes thermal noise in the head, reference, carrier and external ADC input resistors. The 10 kΩ source runs separate the two external resistors into their own column.
* **Analog RMS** includes all modeled resistors and the voltage and current noise of the signal-path amplifiers. The name describes the noise sources. The same converter and software filters weight these contributions.
* **ADC estimate** approximates the converter’s own noise after software filtering. The converter’s actual spectral distribution is unknown.
* **Combined RMS** combines the analog and converter contributions in quadrature. The CSV retains extra digits for checking calculations. They do not express measurement precision.

For the 30–50 Hz recording profile at setting 101 with ideal sources, the board resistors contribute 318 nV RMS, the head amplifiers 73 nV, the reference amplifier 60 nV, the carrier amplifiers 5 nV and the converter 8 nV. The quadrature total is **332 nV RMS**. Adding 10 kΩ in series with each simulator output raises the total to **344 nV RMS**. The chart uses the 10 kΩ case.

Increasing the gain from 101 to 001 reduces the input-referred ADC contribution. The input resistors still dominate and higher gain reduces transient headroom.

[EEG bands](Bands.csv) use the [band integration script](bands.py) to integrate the same spectrum between ideal band edges, with no transition bands. The script uses the gain at the listed calibration frequency for each band. The [recording profiles](Results.csv) include the transition regions of the saved digital filters. Both calculations include the converter estimate.

## Circuit and assumptions

1. The solver reads the [head, reference and carrier CAD](../CAD/ActiveElectrodes/). It uses the as-built resistor and capacitor values and accounts for the copper connections altered by the L, M and H links. Only the channel under test is loaded. The diagnostic lead is open. The supplies are quiet AC grounds. Clamp leakage, cable capacitance and input loading by other channels are omitted.
2. The reference input and signal contact each include two 68 kΩ resistors. The head’s negative input receives the buffered reference through two 470 Ω resistors. The analysis includes the 47 MΩ returns, the reference output’s 100 Ω resistor, the shared midpoint paths, gain and feedback components, and the carrier’s 15 kΩ / 10 kΩ divider and 10 nF filter.
3. The external Node contributes 1 kΩ per ADC leg and a 10 nF differential capacitor after the carrier’s two 47 Ω output resistors. The converter is an [ADS131M04](https://www.ti.com/lit/ds/symlink/ads131m04.pdf) operating at gain 1 with an 8.192 MHz clock, settled filters and no global chopping. EEG uses 1,000 samples/s at OSR 4096. EMG uses 4,000 samples/s at OSR 1024.
4. The 10 kΩ cases model pure resistances. The zero-ohm runs exclude contact impedance. Neither case predicts skin, motion or electrode-interface noise. The model excludes interference, excess resistor noise, component tolerances, dielectric effects, supply and clock coupling, clipping, nonlinear recovery and aliasing of noise above output Nyquist. No line-frequency notch is applied.

## Spectral calculation

The calculation uses one-sided power spectra. Each resistor contributes an independent current noise power density of **4 k T / R**. Ideal closed-loop amplifiers include independent voltage and current noise sources. The solver preserves all paths from a given source before squaring the response, including paths through the midpoint. It adds independent powers.

The voltage-noise approximation uses **√(w² + a²/f)** in nV/√Hz, with f expressed numerically in Hz. The coefficients are engineering fits to typical data. A production part can differ substantially at low frequency.

| Device | w | a | Input current noise per input | Basis |
|---|---:|---:|---:|---|
| OPA4387 and OPA387 | 8.5 | 0 | 70 fA/√Hz | [TI OPAx387, section 6.7](https://www.ti.com/lit/ds/symlink/opa4387.pdf#page=7). Typical voltage density at 1, 10, 100 and 1,000 Hz. Current noise is specified at 1 kHz. |
| TLV9064 and TLV9061 | 10 | 395 | 23 fA/√Hz | [TI TLV906x](https://www.ti.com/lit/ds/symlink/tlv9064.pdf), approximation to the typical 1 kHz and 10 kHz values. The low-frequency extrapolation is uncertain. |

The model assumes flat current-noise density. The software filter is a single causal pass through the second-order sections in Profiles.json. It integrates over the sampled baseband, including transition regions. A forward-backward filter or different coefficients change the result.

For analog noise the amplitude weighting includes the ADS131M04 decimator from section 8 of the [TI data sheet](https://www.ti.com/lit/ds/symlink/ads131m04.pdf). With normalized sinc, its magnitude is **sinc(f/4000)² × sinc(f/fs) / sinc(f/4096000)³**. The output PSD for the ADC itself is approximated as flat over 0 to fs/2 using Table 7-1 at gain 1, **3.38 µV RMS** at 1 kSPS and **5.35 µV RMS** at 4 kSPS. These are already decimated values, so the ADC term receives only the software filter.

For each source the model integrates the filtered output power density, takes the square root, and divides by the complete differential gain magnitude at the profile’s test frequency. The test tones are 10 Hz for 1–45 Hz, 40 Hz for both 30–50 Hz and 0.5–100 Hz, and 150 Hz for EMG.

## Reproduce and validate

Use Python 3.11 or newer with NumPy 2 and SciPy. Matplotlib is needed only to refresh the chart. From the Noise folder run

```sh
python model.py
python verify.py
python bands.py
python plot.py
```

The independent check compares the numerical circuit solver with the closed-form signal gain and Johnson-noise transfer functions at 200 frequencies per configuration. It repeats the zero-source calculations on a denser frequency grid. For hardware validation measure the gain of a small differential test tone, terminate both inputs with known source resistances and measure noise using the same bandwidth and filter settings. Report the test fixture, sample rate, settling time and record duration with the result.

## Bench checks

Use an isolated passive simulator only. Check input offsets, overload recovery, idle current and output stability with the intended cable lengths and with each reference bank loaded. Compare shorted and matched 10 kΩ sources. Capture spectra with the radio off and active, and inspect for switching spurs or aliases. The model assumes constant input current noise down to the lowest frequencies and omits zero-drift switching artifacts. For a sensitivity check, doubling the assumed 70 fA/√Hz to 140 fA/√Hz raises the 30–50 Hz estimate with 10 kΩ inputs to about 364 nV RMS. Verify the margin experimentally before making a performance claim.
