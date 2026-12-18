# SOCView

Interactive 3D learning experience for solid oxide cells (SOC), built with Three.js.

## Viewing

Open [`soc_3d_experience.html`](soc_3d_experience.html) in any modern browser (internet
connection required for the Three.js CDN). No build step or installation needed.

## Features

- 3D cell stack: fuel channel, Ni-YSZ fuel electrode, YSZ/CGO electrolyte,
  LSCF-CGO air electrode, air channel
- Animated electrons (e⁻) flowing through the external circuit and electrodes
- Oxide ions (O²⁻) migrating through the electrolyte
- H₂ / H₂O / O₂ gas transport through channels and porous electrodes
- SOFC (power generation) / SOEC (electrolysis) mode toggle with correct
  half-reactions and particle directions
- Orbit/zoom camera to dive into the cell, layer separation slider,
  click-to-inspect layer info panels, X-ray electrode view

Related to the [nest-soc](https://github.com/dtudk/nest-soc) modeling package (DTU NEST project).
