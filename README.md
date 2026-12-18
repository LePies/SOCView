# SOCView

Interactive 3D learning experience for solid oxide cells (SOC), built with Three.js.

## Viewing

Open [`soc_3d_experience.html`](soc_3d_experience.html) in any modern browser (internet
connection required for the Three.js CDN). No build step or installation needed.

## Explore

- Orbit and zoom through the cell stack: fuel channel, Ni-YSZ fuel electrode,
  YSZ/CGO electrolyte, LSCF-CGO air electrode, and air channel.
- Click an electrode, or use **Fuel pores** / **Air pores**, to enter the porous
  microscope. Reactants converge on triple-phase boundaries, react, and leave as
  products with the correct direction for SOFC, SOEC, or open-circuit operation.
- Use the microscope **Reaction**, **States**, and **Equations** tabs for guided
  reaction steps, operating-point controls, and live Nernst, Butler–Volmer,
  activation, ohmic, concentration, terminal-voltage, and Faraday equations.
- Drag the overpotential-profile probe to inspect cumulative voltage loss through
  the cell. Current density and temperature controls update the profile and values.

The potential model is an illustrative teaching model, not a replacement for the
resolved [nest-soc](https://github.com/dtudk/nest-soc) simulation package (DTU NEST
project). Microscope feature sizes and the profile axis are not to scale.
