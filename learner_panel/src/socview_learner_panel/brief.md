# SOCView current-state brief

SOCView is a standalone Three.js learning experience in `soc_3d_experience.html`; it opens directly in a modern browser and uses a CDN, with no application build step. The current advanced version is intended to explain solid oxide cells through a dark, science-fiction 3D interface.

## Existing learning interactions

- Learners can orbit and zoom through the fuel channel, Ni–YSZ fuel electrode, YSZ/CGO electrolyte, LSCF–CGO air electrode, and air channel.
- Clicking an electrode or using Fuel pores / Air pores enters a porous microscope. Animated reactants converge on triple-phase boundaries, react, and leave as products in SOFC, SOEC, or open-circuit modes.
- An Atomic TPB view shows a schematic cation/oxide lattice, electronic sites, orbitals, and charge transfer. Feature sizes and orbital shapes are explicitly schematic.
- Microscope Reaction, States, and Equations tabs provide reaction steps, operating controls, and live Nernst, Butler–Volmer, activation, ohmic, concentration, terminal-voltage, and Faraday equations.
- A draggable profile probe shows cumulative overpotential through cell zones.
- An Advanced Lab contains an operating-point solver, 61-point IV/power sweeps, an independent normalized series-R plus two-R/CPE EIS teaching model, empirical degradation curves, JSON/CSV exports, and eight localStorage-backed missions with XP.
- Keyboard shortcuts open the lab and missions, switch SOFC/SOEC/OCV, toggle atomic view, and navigate back.

## Audience and scope

The selected audience is university SOC students. The experience should build electrochemical intuition and connection between microscopic mechanisms, equations, and operating behavior. It is not a predictive engineering tool.

The operating-point model uses numerical Butler–Volmer inversion, average fuel composition from utilization, flow-dependent limiting current, Arrhenius kinetic and ohmic terms, and empirical degradation factors. The EIS workspace is independent and normalized; its parameters are not fitted to measurements or inferred from the solver. High-utilization and collapsed-voltage warnings identify unsustainable operating points.

Switching between SOFC and SOEC changes reaction and carrier directions and terminal-voltage bookkeeping; it does not reverse the Nernst equation or its sign. At identical actual gas composition and temperature the Nernst value is unchanged, but the solver recomputes mode-specific average composition, so matched inlet and current can produce different Nernst values. Recommendations must distinguish sign invariance from value invariance. Current density is treated as a magnitude with mode stored separately, not as a signed current. Average fuel composition is lumped and must not be described as a spatially resolved TPB-local measurement. OCV partial currents, thermoneutral heat balance, spatial composition gradients, and specific degradation mechanisms are not computed by the current experience; any recommendation involving them must be labeled a new extension requiring separate scientific validation.

## Design constraints and opportunities

Recommendations must preserve scientific guardrails and should work within a standalone browser experience. Utilization is computed from current and fuel flow, not exposed as a standalone input; recommendations must use the existing controls or explicitly label a new control. Avoid assuming a backend, real multiplayer, a game engine replacement, or real student data. The current missions award XP but do not yet form a strong assessment loop. The advanced lab is powerful but may present too much control and information at once for novices. The 3D animations are visually engaging but learners need reasons to predict, make choices, explain observations, and receive feedback. Any proposed quiz, adaptive hint, narrative, or progress system must assess reasoning rather than reward guessing or grinding.
