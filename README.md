# Waveplate Polarization Simulation using Jones Calculus

An interactive 3D simulation of an electromagnetic plane wave passing through a waveplate at z = 0, built with NumPy and Matplotlib.

**Author:** Yuvraj Saikia (Roll No. 250121068), B.Tech Engineering Physics

## Features

- Half-Wave Plate (Γ = π) and Quarter-Wave Plate (Γ = π/2) modes
- Real-time sliders for the input amplitudes, input phase shift and waveplate angle
- 3D plot of the incoming (blue) and outgoing (red) waves with their polarization ellipses
- Live display of the Jones matrix, input state and output state

## Repository structure

```
.
├── README.md
├── waveplate_simulation.py
├── docs/
│   └── physics_and_mathematics.pdf
└── images/
    ├── hwp_output.png
    └── qwp_output.png
```

## Getting started

Requires Python with NumPy and Matplotlib.

```bash
pip install numpy matplotlib
python waveplate_simulation.py
```

## Controls

| Control | Range | Initial value |
|---|---|---|
| Input Ex Amp | 0 to 1 | 0.707 |
| Input Ey Amp | 0 to 1 | 0.707 |
| Input Phase Shift (rad) | 0 to 2π | 0 |
| Waveplate Angle (deg) | -90 to 90 | 45 |
| Waveplate type | HWP or QWP | HWP |

## Simulation outputs

Both cases use the same elliptically polarized input: Ex = Ey = 0.707, δ = 2.059 rad, θ = 45°.

### Half-Wave Plate

![Half-wave plate output](images/hwp_output.png)

An HWP inverts the polarization handedness and reflects the ellipse's major axis across the fast axis, while preserving the ellipticity.

### Quarter-Wave Plate

![Quarter-wave plate output](images/qwp_output.png)

A QWP changes the wave's ellipticity, mapping the input to a different elliptical state with a new ratio of major to minor axes.

## Theory

The waveplate is modelled as M = R⁻¹(θ) W(Γ) R(θ), acting on the input Jones vector. See [physics_and_mathematics.pdf](docs/physics_and_mathematics.pdf) for the derivation.

## Strengths

- **Computationally efficient:** compact 2×2 matrix algebra suits real-time use.
- **Phase-preserving:** complex amplitudes and relative phase allow full reconstruction of the field.
- **Educational:** 3D waves and projected ellipses show the effect of θ and Γ.

## Limitations

- Only fully polarized, coherent light can be represented, not unpolarized or partially polarized light.
- Assumes monochromatic plane waves and lossless, non-dispersive, homogeneous elements. Chromatic dispersion, absorption, surface reflection and beam profile are not modelled.
