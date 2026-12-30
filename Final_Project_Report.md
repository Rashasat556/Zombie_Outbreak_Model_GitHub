# Zombie Outbreak Model
## A Simulation of Infection Spread

**Prepared by:** Rasha Mukhtar Sati  
**Project type:** Modeling and Simulation  
**Programming language:** Python 3.13

## Abstract

This project presents a mathematical simulation of a hypothetical zombie outbreak in a closed population. It studies how infection spreads over time and how infection and removal rates affect the population. Inspired by the classical SIR framework, the model uses three compartments: Survivors (S), Zombies (Z), and Removed (R). A discrete-time approach is used, with one time step representing one day.

The simulation is implemented in Python using NumPy for numerical calculations and Matplotlib for visualization. It runs for 30 days and compares three outbreak scenarios. Sensitivity analysis changes one parameter at a time to investigate the separate effects of infection and removal rates. Three verification checks cover population conservation, non-negative values, and initial conditions.

Because real-world zombie outbreak data does not exist, empirical validation is not possible. The results should be interpreted as outcomes of a hypothetical mathematical model, not as real-world predictions.

**Keywords:** Modeling and Simulation, Zombie Outbreak, Discrete-Time Model, Infection Rate, Removal Rate, Python, Sensitivity Analysis.

## 1. Introduction

Modeling and simulation are techniques for representing systems and investigating their behavior under different conditions. A mathematical model simplifies a system into variables, parameters, and relationships that can be studied computationally.

This project uses a hypothetical zombie outbreak to explore infection dynamics in a closed population. The population is divided into Survivors, Zombies, and Removed individuals. Survivors may become zombies through infection, while zombies may be neutralized and transferred to the Removed group.

## 2. Problem Statement

The project investigates how a zombie infection spreads through a closed population and how the numbers of survivors, zombies, and removed individuals change over time.

Research questions:

1. How does the number of survivors change over time?
2. What happens when the infection rate increases?
3. How does the removal rate affect the number of zombies?
4. How do different combinations of infection and removal rates affect the outbreak?
5. How does each model parameter influence the final population distribution?

## 3. Objectives

- Develop a mathematical model for a hypothetical zombie outbreak.
- Represent the population using Survivors, Zombies, and Removed compartments.
- Simulate infection spread over 30 days.
- Investigate the effects of infection rate (β) and removal rate (α).
- Compare different outbreak scenarios.
- Perform one-parameter-at-a-time sensitivity analysis.
- Verify the implementation using basic consistency tests.
- Visualize simulation results.

## 4. Model Description

The model is inspired by the SIR epidemiological framework but uses the following adapted compartments:

| Symbol | Compartment | Description |
|---|---|---|
| S | Survivors | Healthy individuals susceptible to infection. |
| Z | Zombies | Infected individuals capable of spreading infection. |
| R | Removed | Neutralized individuals who no longer participate in the outbreak. |

### 4.1 Initial conditions

| Variable | Initial value |
|---|---:|
| Survivors (S₀) | 99 |
| Zombies (Z₀) | 1 |
| Removed (R₀) | 0 |
| Total population (N) | 100 |

Thus, \(S_0+Z_0+R_0=N=100\).

### 4.2 Parameters

- **Infection rate (β):** controls the rate at which zombies infect survivors through contact.
- **Removal rate (α):** controls the rate at which zombies are neutralized and removed from the outbreak.

The rates are applied at each daily time step.

## 5. Model Assumptions

1. **Closed population:** the total population remains constant.
2. **Homogeneous mixing:** all individuals are assumed to have equal opportunities to interact.
3. **Infection by contact:** infection occurs through contact between zombies and survivors.
4. **Permanent transformation:** an infected survivor permanently becomes a zombie.
5. **Permanent removal:** a neutralized zombie cannot return to the outbreak.
6. **No births or migration:** no individuals enter or leave the population during the simulation.

These assumptions simplify the system and define the scope of the model.

## 6. Mathematical Model

One time step represents one day.

### 6.1 New infections

\[
I_t=\frac{\beta S_t Z_t}{N}
\]

where \(I_t\) is the number of new infections at time \(t\).

### 6.2 Removed zombies

\[
D_t=\alpha Z_t
\]

where \(D_t\) is the number of zombies removed at time \(t\).

### 6.3 Population updates

\[
S_{t+1}=S_t-I_t
\]

\[
Z_{t+1}=Z_t+I_t-D_t
\]

\[
R_{t+1}=R_t+D_t
\]

### 6.4 Population conservation

\[
S_t+Z_t+R_t=N=100
\]

The equations transfer individuals between compartments while preserving the total population.

## 7. Simulation Algorithm

The algorithm follows these steps:

1. Initialize parameters and initial population values.
2. Create arrays to store S, Z, and R for each day.
3. Calculate new infections.
4. Calculate removed zombies.
5. Update Survivors, Zombies, and Removed.
6. Repeat the daily calculations until the simulation duration is reached.
7. Display the results and graphs.

## 8. Implementation

The project uses Python 3.13, NumPy, Matplotlib, and Visual Studio Code.

The main function is `simulate_model(beta, alpha, days)`. It receives the infection rate, removal rate, and simulation duration. It initializes the population arrays, applies the daily equations, and returns the population trajectories.

Baseline parameters:

| Parameter | Value |
|---|---:|
| Initial Survivors | 99 |
| Initial Zombies | 1 |
| Initial Removed | 0 |
| Total population | 100 |
| β | 0.30 |
| α | 0.10 |
| Duration | 30 days |

## 9. Verification

Verification checks whether the mathematical model has been implemented consistently in the program.

### 9.1 Population conservation

The test checks that \(S+Z+R=100\) throughout the simulation. **Result: Passed.**

### 9.2 Non-negative values

The test checks that the population values do not become negative in the tested run. **Result: Passed.**

### 9.3 Initial conditions

The test checks that the simulation begins with \(S_0=99\), \(Z_0=1\), and \(R_0=0\). **Result: Passed.**

All three reported verification tests passed. These checks support implementation consistency under the tested conditions; they do not prove correctness for every possible parameter combination.

## 10. Experiments and Scenario Analysis

The simulation runs for 30 days under three combinations of β and α.

### 10.1 Scenario parameters

| Scenario | β | α |
|---|---:|---:|
| Slow Outbreak | 0.10 | 0.30 |
| Baseline | 0.30 | 0.10 |
| Fast Outbreak | 0.50 | 0.05 |

### 10.2 Final results after 30 days

| Scenario | Survivors | Zombies | Removed |
|---|---:|---:|---:|
| Slow Outbreak | 98.51 | ≈0.00 | 1.49 |
| Baseline | 26.15 | 31.04 | 42.81 |
| Fast Outbreak | 0.09 | 40.35 | 59.56 |

### 10.3 Interpretation

- **Slow Outbreak:** the low infection rate and high removal rate allow most individuals to remain survivors; the zombie population approaches zero.
- **Baseline:** the population is distributed across all three compartments, with a substantial number of zombies and removed individuals.
- **Fast Outbreak:** the high infection rate and low removal rate result in very few survivors and a severe outbreak under this parameter combination.

Because both β and α change between scenarios, this comparison reflects their combined effect, not the isolated effect of either parameter.

## 11. Sensitivity Analysis

Sensitivity analysis changes one parameter at a time while holding the other fixed. The simulation duration remains 30 days.

### 11.1 Infection rate sensitivity

The removal rate is fixed at \(\alpha=0.10\).

| β | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.10 | 96.15 | 0.93 | 2.92 |
| 0.20 | 75.78 | 10.94 | 13.28 |
| 0.30 | 26.15 | 31.04 | 42.81 |
| 0.40 | 5.26 | 26.41 | 68.32 |

As β increases, the number of survivors decreases. Zombies initially increase, but their final count can decrease at higher infection rates because more individuals have moved through the zombie compartment into the Removed group by day 30.

### 11.2 Removal rate sensitivity

The infection rate is fixed at \(\beta=0.30\).

| α | Survivors | Zombies | Removed |
|---:|---:|---:|---:|
| 0.05 | 8.72 | 53.45 | 37.83 |
| 0.10 | 26.15 | 31.04 | 42.81 |
| 0.15 | 49.90 | 16.42 | 33.68 |
| 0.20 | 71.18 | 6.98 | 21.84 |
| 0.25 | 84.71 | 2.34 | 12.95 |

As α increases, the final number of zombies decreases and the number of survivors increases. The final Removed count can also decrease at higher α because faster removal reduces the time zombies have to infect additional survivors.

### 11.3 Overall findings

- Higher β reduces the final number of survivors.
- Higher α reduces the final number of zombies.
- The final zombie count must be interpreted alongside Survivors and Removed.
- Parameter effects are clearer when each parameter is varied separately.

## 12. Validation

Validation asks whether a model adequately represents its intended system. This project represents a hypothetical zombie outbreak, and no real-world zombie outbreak data exists for independent empirical comparison.

The model was therefore reviewed for logical consistency, consistency of its equations, suitability of its assumptions for the hypothetical scenario, and behavior across the tested parameter combinations.

Empirical accuracy cannot be established. The outputs are hypothetical simulation results, not real-world predictions.

## 13. Limitations

- The model assumes a closed population.
- Homogeneous mixing ignores differences in contact patterns.
- Individual behavioral differences are not represented.
- Geographic movement, distance, and barriers are omitted.
- Parameter values are not calibrated using real-world data.
- Infection and removal processes are simplified and permanent.

## 14. Future Development

Possible extensions include:

1. Adding spatial movement and interactions between individuals.
2. Modeling different contact patterns and individual behaviors.
3. Exploring additional combinations of infection and removal rates.
4. Building an interactive interface for changing parameters.
5. Including geographic features such as maps, barriers, and population density.

## 15. Conclusion

This project developed a discrete-time mathematical simulation of a hypothetical zombie outbreak using three population compartments: Survivors, Zombies, and Removed. The simulation was implemented in Python and run over 30 days.

Scenario analysis showed that different combinations of infection and removal rates produce different outcomes. Sensitivity analysis showed that increasing β reduces survivors, while increasing α reduces zombies.

The three reported verification tests passed: population conservation, non-negative values, and initial conditions. Empirical validation was not possible because independent real-world outbreak data does not exist.

The project demonstrates how mathematical modeling and computer simulation can be used to study system behavior, compare hypothetical scenarios, and investigate the effects of model parameters.

## 16. Software and Reproducibility

**Environment:** Python 3.13  
**Libraries:** NumPy and Matplotlib

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the model:

```bash
python zombie_model.py
```

The actual tested `zombie_model.py` source file and generated result images should be included in the repository before publication. The report does not substitute for the source code.

## References

1. Downey, A. B. *Modeling and Simulation in Python*. Green Tea Press.
2. Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. *Discrete-Event System Simulation*. Pearson.
3. Classical SIR epidemiological modeling framework, adapted for this hypothetical project.
