# SOCView

Interactive 3D learning experience for solid oxide cells (SOC), built with Three.js.

## Viewing

Open [`soc_3d_experience.html`](soc_3d_experience.html) in any modern browser (internet
connection required for the Three.js CDN). No build step or installation is needed.

## Explore the cell

- Orbit and zoom through the fuel channel, Ni–YSZ fuel electrode, YSZ/CGO
  electrolyte, LSCF–CGO air electrode, and air channel.
- Click an electrode, or use **Fuel pores** / **Air pores**, to enter the porous
  microscope. Reactants converge on triple-phase boundaries, react, and leave as
  products with the correct direction for SOFC, SOEC, or open-circuit operation.
- Select **Atomic TPB view** in the microscope's **Reaction** tab to inspect a
  schematic cation/oxide lattice, electronic sites, orbitals, and charge transfer.
- Use the **Reaction**, **States**, and **Equations** tabs for guided reaction steps,
  operating controls, and live Nernst, Butler–Volmer, activation, ohmic,
  concentration, terminal-voltage, and Faraday equations.
- Drag the overpotential-profile probe to inspect cumulative voltage loss through
  the cell. Current density and temperature controls update the profile and values.

## Advanced Laboratory

Choose **Advanced Lab** or press **L** to open five connected workspaces:

- **Operating point:** solve the coupled reduced-order model while varying current,
  temperature, H₂/H₂O and O₂ fractions, fuel flow, charge-transfer coefficient, and
  operating age. Review Nernst/terminal voltage, power, efficiency, utilization,
  hydrogen rate, limiting current, and the dominant loss. Export the complete input
  and result payload as JSON.
- **IV & power:** calculate 61 operating points from 0–15 kA/m², animate the current
  sweep, locate peak power, and export the curve as CSV.
- **EIS analyzer:** adjust series ohmic resistance and two resistor/CPE elements,
  then inspect Nyquist, magnitude-Bode, and phase-Bode plots from 0.1 Hz to 100 kHz.
  An animated probe sweeps the full frequency range.
- **Degradation:** apply empirical Ni-coarsening/polarization and ohmic-growth
  factors over 0–100 kh, compare SOFC and SOEC voltage trajectories, estimate a
  threshold crossing, animate ageing, and export CSV data.
- **Guided missions:** complete eight interactive learning missions and earn XP.
  Progress is stored only in this browser's `localStorage` and can be reset.

### Keyboard controls

| Key | Action |
| --- | --- |
| **L** | Open the Advanced Lab |
| **M** | Open Guided Missions |
| **1 / 2 / 3** | Select SOFC / SOEC / OCV |
| **A** | Toggle atomic view while inside an electrode |
| **Esc** | Close the lab, leave atomic view, or leave the microscope |

## Model scope

This is an illustrative teaching model, not a replacement for the resolved
[nest-soc](https://github.com/dtudk/nest-soc) simulation package (DTU NEST project).
The operating-point solver uses numerical Butler–Volmer inversion, average fuel
composition from utilization, flow-dependent limiting current, Arrhenius kinetic
and ohmic terms, and empirical degradation factors. It is reduced-order and not
validated for predictive engineering design. High-utilization and collapsed-voltage
warnings identify operating points outside a sustainable range.

The EIS workspace is an independent normalized equivalent-circuit teaching model;
its parameters are not fitted to measurements or inferred from the operating-point
solver. Microscope and atomic feature sizes, orbital shapes, and the profile axis
are schematic and not to scale.
