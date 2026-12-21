# Gromacs-MMPBSA-entropy-energy
Binding Free Energy and Entropy Analysis
## Binding Free Energy and Entropy Analysis

### 1. Objective

Binding free energy and entropy analysis was performed to compare the thermodynamic contributions associated with protein–ligand binding in the cognate and DHBA complexes.

The analysis was performed using energy data obtained from gmx_MMPBSA calculations.

### 2. Input Data

The following XVG files were used:

- `cog_entropy_energy.xvg` – Cognate complex.
- `DH_entropy_energy.xvg` – DHBA complex.

The data contain the following thermodynamic parameters:

- ΔH – Enthalpy contribution.
- TΔS – Entropy contribution.
- ΔG – Gibbs free energy contribution.
- SD – Standard deviation associated with each parameter.

### 3. Python Libraries

The following Python libraries were used:

```bash
pip install pandas numpy matplotlib
```

### 4. Python Code Description

The Python script reads the thermodynamic energy data from both XVG files using Pandas.

The mean values of ΔH, TΔS and ΔG, together with their corresponding standard deviations, are extracted from the input files.

Matplotlib is used to generate two vertically arranged bar plots for comparison of the cognate and DHBA complexes.

### 5. Graph Representation

The figure contains two panels:

**Panel A – Cognate complex**

Displays the enthalpy, entropy and Gibbs free energy contributions for the cognate protein–ligand complex.

**Panel B – DHBA complex**

Displays the corresponding thermodynamic parameters for the DHBA protein–ligand complex.

### 6. Colour Representation

- Pink: Enthalpy (ΔH)
- Green: Entropy contribution (TΔS)
- Sky blue: Gibbs free energy (ΔG)
- Black error bars: Standard deviation

### 7. Observed Energy Values

| Thermodynamic parameter | Cognate (kcal/mol) | DHBA (kcal/mol) |
|---|---:|---:|
| ΔH | -8.63 | -16.90 |
| TΔS | 6.50 | 2.86 |
| ΔG | -2.13 | -14.04 |

### 8. Interpretation

Both systems show negative Gibbs free energy values, indicating favourable binding under the conditions represented by the calculations.

The DHBA complex exhibits a more negative ΔG value (-14.04 kcal/mol) compared with the cognate complex (-2.13 kcal/mol).

The cognate complex has a larger positive TΔS contribution, whereas DHBA shows a larger negative enthalpy contribution.

These observations indicate differences in the enthalpic and entropic contributions to binding between the two systems.

### 9. Output Figure

**Comparative Binding Free Energy and Entropy Analysis**

![Binding Free Energy and Entropy Analysis](energy.png) 

### 10. Software

- GROMACS
- gmx_MMPBSA
- Python
- Pandas
- NumPy
- Matplotlib
