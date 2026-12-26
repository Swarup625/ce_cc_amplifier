# Hardware Components — Two-Stage CE–CC BJT Amplifier

**Project:** Designing and Building a Two-Stage End-to-End BJT Amplifier with a Real-Time Raspberry Pi Simulation  
**Team Members:** Tammna Kumari, Saumya Pawar, Tanishi Joshi, Om Swarup, Himanshu Biswal

## Assembly Photos
- `p1.jpg`
- `p2.jpg`

---

## Bill of Materials (BOM)

### Active Components (Transistors)
| Component | Part / Value | Stage / Role |
| :--- | :--- | :--- |
| `Q1` | **BC547** (NPN BJT) | Stage 1: Common Emitter (CE) voltage amplifier |
| `Q2` | **BC547** (NPN BJT) | Stage 2: Common Collector (CC / Emitter Follower) impedance buffer |

### Resistors
| Component | Value | Stage / Role |
| :--- | :--- | :--- |
| `Rs` | **150 Ω** | Input source resistance |
| `R1` | **47 kΩ** | Stage 1 voltage-divider biasing |
| `R2` (`RG`) | **10 kΩ** | Stage 1 voltage-divider biasing |
| `RC1` | **3.3 kΩ** | Stage 1 collector resistor (sets voltage gain) |
| `RE1` | **1 kΩ** | Stage 1 emitter resistor (DC thermal stability / negative feedback) |
| `R3` | **10 kΩ** | Stage 2 biasing resistor |
| `R4` | **100 kΩ** | Stage 2 biasing resistor |
| `RE2` | **1.2 kΩ** | Stage 2 emitter resistor |
| `RL` | **47 kΩ** | Output load resistor |

### Capacitors
| Component | Value | Stage / Role |
| :--- | :--- | :--- |
| `Cin` | **100 nF** | Input coupling capacitor (blocks DC, passes AC) |
| `CE1` | **10 µF** | Stage 1 emitter bypass capacitor (bypasses `RE1` for AC to maximize gain) |
| `CC` | **10 µF** | Inter-stage coupling capacitor (isolates Stage 1 & Stage 2 DC bias) |
| `Cout` | **10 µF** | Output coupling capacitor (blocks DC, passes amplified AC to load) |

### Power, Prototyping & Compute
| Item | Specification / Role |
| :--- | :--- |
| **Power Supply** | `+12 V DC` (`+VCC`) |
| **Signal Source** | Function Generator / AC Audio Input |
| **Prototyping** | Solderless Breadboard & Jumper Wires |
| **Compute / Simulator** | **Raspberry Pi 5** (runs the real-time Python/Flask/Canvas oscilloscope & Bode plot simulator in `app.py`) |

---

## Key Design Parameters
- **Stage 1 Q-Point:** $I_C = 1.286\text{ mA}$, $V_{CE} = 6.46\text{ V}$
- **Midband Voltage Gain:** $A_{v,\text{total}} \approx -172$ ($44.7\text{ dB}$ unloaded; $\approx 120$ / $41.6\text{ dB}$ in frequency response)
- **Bandwidth:** $f_L \approx 100\text{ Hz}$ to $f_H \approx 100\text{ kHz}$ ($\text{BW} \approx 99.9\text{ kHz}$)
