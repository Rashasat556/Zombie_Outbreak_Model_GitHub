# Zombie Outbreak Model
### A Simulation of Infection Spread

A Python-based discrete-time simulation of a hypothetical zombie outbreak in a closed population. The model is inspired by the SIR framework and tracks three groups:

- **Survivors (S):** healthy individuals susceptible to infection.
- **Zombies (Z):** infected individuals who can spread the infection.
- **Removed (R):** neutralized zombies who no longer participate in the outbreak.

## Project objectives

- Simulate infection spread over 30 days.
- Investigate the effects of the infection rate (`beta`) and removal rate (`alpha`).
- Compare slow, baseline, and fast outbreak scenarios.
- Perform one-parameter-at-a-time sensitivity analysis.
- Check population conservation, non-negative values, and initial conditions.
- Visualize the results using Matplotlib.

## Model

The simulation uses one discrete time step per day.

New infections:

\[
I_t = \frac{\beta S_t Z_t}{N}
\]

Removed zombies:

\[
D_t = \alpha Z_t
\]

Population updates:

\[
S_{t+1}=S_t-I_t
\]

\[
Z_{t+1}=Z_t+I_t-D_t
\]

\[
R_{t+1}=R_t+D_t
\]

Population conservation:

\[
S_t+Z_t+R_t=N=100
\]

Initial conditions: `S0 = 99`, `Z0 = 1`, `R0 = 0`, `N = 100`.

## Main scenarios

| Scenario | Infection rate (β) | Removal rate (α) |
|---|---:|---:|
| Slow Outbreak | 0.10 | 0.30 |
| Baseline | 0.30 | 0.10 |
| Fast Outbreak | 0.50 | 0.05 |

Reported final values after 30 days:

| Scenario | Survivors | Zombies | Removed |
|---|---:|---:|---:|
| Slow Outbreak | 98.51 | ≈0.00 | 1.49 |
| Baseline | 26.15 | 31.04 | 42.81 |
| Fast Outbreak | 0.09 | 40.35 | 59.56 |

These are deterministic model outputs, not real-world predictions.

## Sensitivity analysis

## Sensitivity Analysis

### 1. Infection Rate Sensitivity (β varied, α fixed at 0.10)

| β | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.10 | 96.15 | 0.93 | 2.92 |
| 0.20 | 75.78 | 10.94 | 13.28 |
| 0.30 | 26.15 | 31.04 | 42.81 |
| 0.40 | 5.26 | 26.41 | 68.32 |

**Infection Rate Sensitivity Graph:**

![Infection Sensitivity](results/infection_sensitivity.png)

---

### 2. Removal Rate Sensitivity (α varied, β fixed at 0.30)

| α | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.05 | 8.72 | 53.45 | 37.83 |
| 0.10 | 26.15 | 31.04 | 42.81 |
| 0.15 | 49.90 | 16.42 | 33.68 |
| 0.20 | 71.18 | 6.98 | 21.84 |
| 0.25 | 84.71 | 2.34 | 12.95 |

**Removal Rate Sensitivity Graph:**

![Removal Sensitivity](results/removal_sensitivity.png)

### Infection rate (α fixed at 0.10)

| β | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.10 | 96.15 | 0.93 | 2.92 |
| 0.20 | 75.78 | 10.94 | 13.28 |
| 0.30 | 26.15 | 31.04 | 42.81 |
| 0.40 | 5.26 | 26.41 | 68.32 |

### Removal rate (β fixed at 0.30)

| α | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.05 | 8.72 | 53.45 | 37.83 |
| 0.10 | 26.15 | 31.04 | 42.81 |
| 0.15 | 49.90 | 16.42 | 33.68 |
| 0.20 | 71.18 | 6.98 | 21.84 |
| 0.25 | 84.71 | 2.34 | 12.95 |

## Assumptions

1. Closed population.
2. Homogeneous mixing.
3. Infection by contact.
4. Permanent transformation from survivor to zombie.
5. Permanent removal.
6. No births or migration.

## Verification and validation

Three implementation checks passed in the reported run:

- Population conservation.
- Non-negative population values.
- Correct initial conditions.

These checks are **verification**, not empirical validation. Since no real-world zombie outbreak data exists, empirical validation and real-world accuracy cannot be established.

## Requirements

- Python 3.13
- NumPy
- Matplotlib

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the simulation:

```bash
python zombie_model.py
```

> **Note:** Add the actual `zombie_model.py` source file and generated plots to this repository before publishing. This starter repository does not invent or replace your tested implementation.

## Suggested repository structure

```text
Zombie_Outbreak_Model/
├── zombie_model.py
├── results/
│   ├── population_simulation.png
│   ├── infection_sensitivity.png
│   └── removal_sensitivity.png
├── Final_Project_Report.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Author

**Rasha Mukhtar Sati**

## References

- Downey, A. B. *Modeling and Simulation in Python*. Green Tea Press.
- Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. *Discrete-Event System Simulation*. Pearson.
- Classical SIR epidemiological modeling framework, adapted for this hypothetical project.
