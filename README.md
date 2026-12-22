# Wind Tunnel Aerodynamic Data Analysis Mini App

A small interactive web app for exploring aerodynamic data from flight-physics simulations and wind tunnel data. Select one or more runs and a coefficient (CL, CM (not yet calculated) or CD) and compare them against angle of attack.


## Why I built it

My third-year individual project generates a lot of static and dynamic aerodynamic data (sweeps over angle of attack, wing sweep and elevator deflection) from both simulations and wind tunnel data. Comparing runs by editing plotting scripts was slow, so I built a simple interface for it. Later both static and dynamic simulations(and controllers) will be implemented along with dynamic wind tunnel data.

## Features

- Multi-select runs to overlay on one plot
- Switch between CL, CD and L/D
- Hover to read exact values

## Data

`data.csv` holds one row per (run, alpha) point, with columns:

| Column | Meaning |
|---|---|
| run | Configuration label, e.g. `L20 R20 E-5` (left sweep, right sweep, elevator) |
| alpha | Angle of attack (deg) |
| CL, CD, LD| Lift, drag coefficients and Lift over drag|

The data came from wind tunnel tests of a clean configuration of wrist-sweep morphing wing, sweep data has been ommitted. 

## Structure

- **Data layer:** pandas loads and filters the CSV
- **Logic:** Dash callbacks turn the dropdown selections into a Plotly figure
- **Presentation:** the Dash layout (dropdowns and graph)

## Run it

```bash
pip install -r requirements.txt
python WindTunnelDataApp.py
```

Then open http://127.0.0.1:8050.

## Possible next steps
- Add Cm calculation 
- Add static aerodynamic simulations completed with an AVL wrapper 
- Add dynamic simulations of the aircraft using 3-DoF Python model and implemented control system
- Add dynamic wind tunnel data analysis
