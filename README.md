# Two-Stage End-to-End BJT Amplifier with Real-Time Raspberry Pi Simulation

A complete hardware-and-software project that designs, builds, and simulates a **two-stage Common Emitter – Common Collector (CE–CC) BJT amplifier**, paired with a **real-time web-based oscilloscope and frequency-response simulator** running on a **Raspberry Pi 5**.

---

## Overview

### The Problem: Output Loading in Single-Stage CE Amplifiers
A Common Emitter (CE) stage provides high voltage gain, but it has a high output impedance. Connecting a low-impedance external load (such as a speaker or a data acquisition input) directly to a CE stage causes **output loading**, collapsing the amplified signal.

### The Solution: CE–CC Cascade
Adding a **Common Collector (CC / Emitter Follower)** stage at the output solves this:
- **Stage 1 (CE):** Provides high voltage gain ($A_{v1}$) with $180^\circ$ phase inversion.
- **Stage 2 (CC):** Presents a very high input impedance to Stage 1 (preventing loading) and a low output impedance to the external load, acting as a unity-gain ($A_{v2} \approx 1$) buffer.

---

## Repository Structure

- [`app.py`](app.py) — Python/Flask web application serving the real-time amplifier simulator (live oscilloscope, Bode magnitude & phase plots, and interactive signal controls).
- [`hardware images/`](hardware%20images/) — Assembly photos (`p1.jpg`, `p2.jpg`) and the full [Hardware Bill of Materials (BOM)](hardware%20images/README.md).

---

## Key Design Parameters

- **Transistors:** `Q1`, `Q2` — `BC547` (NPN BJT)
- **Supply Voltage:** `+12 V DC`
- **Stage 1 Q-Point:** $I_C = 1.286\text{ mA}$, $V_{CE} = 6.46\text{ V}$
- **Midband Voltage Gain:** $A_{v,\text{total}} \approx -172$ ($44.7\text{ dB}$ unloaded; $\approx 120$ / $41.6\text{ dB}$ in frequency response)
- **Bandwidth:** $f_L \approx 100\text{ Hz}$ to $f_H \approx 100\text{ kHz}$ ($\text{BW} \approx 99.9\text{ kHz}$)

---

## Software Simulator

Built with **Python, Flask, HTML, CSS, JavaScript, and Canvas** on a **Raspberry Pi 5**:
- **Inputs:** Sine, square, and triangle waveforms with adjustable frequency, amplitude, midband gain, cutoff frequencies, and clipping limit.
- **Outputs:** Animated input/output waveforms, gain, dB gain, phase, $V_{pp}$, and Bode magnitude & phase plots based on:
  $$H(j\omega) = -G \cdot \left[\frac{j\omega}{j\omega + \omega_L}\right] \cdot \left[\frac{\omega_H}{j\omega + \omega_H}\right]$$

### Running Locally
```bash
python app.py
```

---

## Credits

See [`credits/`](credits/README.md):

- **Saumyavishwas Pawar** — Circuit Design
- **Tamanna Kumari** — Circuit Design
- **Tanishi Joshi** — Circuit Design
- **Himanshu Biswal** — Frontend Design
- **Omm Swarup** — Team Lead and Integration
