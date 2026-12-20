# Civil Engineering Calculator

A lightweight Python toolkit for common civil engineering calculations, created to help students automate repetitive calculations and understand basic engineering relationships. No external dependencies required.

## Features

| Calculation | Formula | Output |
|---|---|---|
| Rectangular concrete volume | V = L × B × h | m³ |
| Steel bar mass | m = ρ × πd²/4 × L (ρ = 7850 kg/m³) | kg |
| Full circular pipe discharge | Q = A × v | L/s |
| Simply supported beam (uniform load) | V = wL/2; M = wL²/8 | kN; kN·m |

All calculations use SI units; diameters entered in millimeters are converted to meters internally.

## Getting started

Requires Python 3.9 or newer.

```sh
python calculator.py
```

Choose a calculation from the interactive menu and enter the requested values.

## Run tests

```sh
python -m unittest -v
```

## Scope and future work

An initial educational project focused on construction quantities, basic hydraulics and structural mechanics. Future work may include BIM data integration, additional calculations, and a graphical interface.

This tool uses simplified assumptions and is not a code-compliant structural or hydraulic design system. Results must be independently verified before any real project application.
