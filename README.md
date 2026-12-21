# SOCView

Interactive 3D learning experiences for solid oxide cells (SOC), built with Three.js.
Two complementary, self-contained experiences live in this repository:

- [`soc_3d_experience.html`](soc_3d_experience.html) — the **Explorer**: a guided 3D tour of
  the cell layers, porous-electrode microscope, atomic TPB view, and a 0D reduced-order lab
  (operating point, IV, EIS, degradation, missions).
- [`soc_digital_twin.html`](soc_digital_twin.html) — the **Digital Twin**: a spatially-resolved,
  multi-physics, transient simulation with live field overlays and a real-time telemetry dashboard.

## Viewing

Open either HTML file in any modern browser (internet connection required for the Three.js CDN).
No build step or installation is needed.

## SOC Digital Twin

Open [`soc_digital_twin.html`](soc_digital_twin.html) for the multi-physics digital twin.

### What it simulates

- A **1D spatially-resolved** along-channel electrochemical model. The channel is discretized into
  segments; a single equipotential terminal voltage drives every segment, and the local current
  density follows from the local Nernst potential and the local gas composition, which evolves as
  fuel is consumed (SOFC) or produced (SOEC). This produces real spatial gradients — falling Nernst
  potential and current density toward the fuel outlet — that a 0D model cannot show.
- **Closed-form Butler–Volmer** activation (α = 0.5, inverted analytically via `asinh`), Arrhenius
  exchange currents and ohmic resistance, and a flow-dependent concentration (limiting-current) term.
- A **coupled transient thermal field** (one solid node per segment) with axial conduction,
  convection to a gas stream that marches along the channel and heats up, and ambient loss. The cell
  warms under SOFC load and can run endothermic below the thermoneutral voltage in SOEC.
- Live **IV / power curves** computed from the spatially-resolved model, plus utilization, efficiency,
  hydrogen rate, and dominant-loss diagnostics.

### Explore

- Orbit and zoom the layered cell; a **field-overlay ribbon** above the stack shows the live spatial
  distribution of **temperature**, **H₂ mole fraction**, or **current density** along the channel
  (auto-ranged with a minimum span so small fluctuations are not exaggerated).
- Watch the **live telemetry** gauges (terminal voltage, current, power density, efficiency, average
  and hotspot temperature, fuel utilization, H₂ rate, dominant loss) and the tabbed plots:
  **spatial profiles**, **through-cell overpotential**, **time series**, and **IV & power**.
- Run the **transient engine** (play/pause, single-step, reset, 0–5× speed) and trigger **scenario
  presets**: load step, fuel starvation, thermal surge, and SOEC switch.
- Switch **SOFC / SOEC / OCV** and open the **Contrast Lab**, **Missions**, **Equations**, and
  **Model Scope** panels. Export the full state and spatial profiles as JSON.

### Learning design

The twin implements recommendations from the two-round learner panel (`docs/learner-experience-panel.md`):

- a canonical **SOFC/SOEC sign-vs-value contrast experiment** at matched inlet and current;
- **predict-then-reveal** cards at mode switches and load steps (dismissible, remembered locally);
- **reasoning-gated missions** where XP is awarded for the explanation, not the guess.

All progress is stored only in this browser's `localStorage`; there is no backend and no student data.

### Keyboard controls

| Key | Action |
| --- | --- |
| **1 / 2 / 3** | Select SOFC / SOEC / OCV |
| **Space** | Play / pause the transient engine |
| **Esc** | Close the lab or a prediction card |

## Explorer (original)

Open [`soc_3d_experience.html`](soc_3d_experience.html) for the guided explorer.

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

## Model scope — Explorer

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

## Model scope — Digital Twin

The digital twin is also an illustrative teaching model, not a predictive engineering
tool. Its **1D spatial resolution** and **transient thermal network** are deliberate
extensions beyond the 0D explorer and are **not validated** for predictive design:

- The thermal model uses representative constants (axial conductivity, convection
  coefficient, ambient loss, gas heat capacity) and a fixed thermoneutral voltage of
  1.25 V (LHV); real values depend on temperature, fuel, and hardware.
- Spatial gradients are along-channel only (1D); 2D/3D transport, radiation, seal/edge
  effects, and detailed degradation mechanisms are not computed.
- The Nernst reference potential is a teaching constant (E₀ = 1.0 V), and current
  density is treated as a magnitude with the operating mode stored separately.
- Switching SOFC/SOEC does **not** flip the Nernst equation or its sign; matched inlet
  and current can still yield different Nernst *values* because composition evolves
  differently along the channel.

Both experiences are reduced-order teaching aids. For resolved simulation, use
[nest-soc](https://github.com/dtudk/nest-soc).
