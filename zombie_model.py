import numpy as np
import matplotlib.pyplot as plt
import os

# Create results folder
os.makedirs("results", exist_ok=True)


# القيم البدايه
S0 = 99
Z0 = 1
R0 = 0

# اجمالي السكان
N = S0 + Z0 + R0

# Model Parameters
beta = 0.3  #معدل العدوا
alpha = 0.1 #معدل التحييد 

# Simulation Duration
days = 30

print("Zombie Outbreak Model")
print("Total Population:", N)
print("Initial Survivors:", S0)
print("Initial Zombies:", Z0)
print("Initial Removed:", R0)




#------------------------------


def simulate_model(beta, alpha, days):

    # جهزنا ثلاث مصفوفات لتخزين أعداد المجموعات خلال أيام المحاكاة.

    #   علاش days + 1؟ لأننا نحتاجوا اليوم صفر، وهو يوم البداية، بالإضافة إلى الأيام الثلاثين.
    S = np.zeros(days + 1)
    Z = np.zeros(days + 1)
    R = np.zeros(days + 1)

    # 




    S[0] = S0
    Z[0] = Z0
    R[0] = R0

    # Run simulation day by day
    for t in range(days):

        # Calculate new infections
        new_infections = beta * S[t] * Z[t] / N

        # Calculate removed zombies
        removed = alpha * Z[t]

        # Update population groups
        S[t + 1] = S[t] - new_infections

        Z[t + 1] = Z[t] + new_infections - removed

        R[t + 1] = R[t] + removed

    return S, Z, R


# Run the simulation
S, Z, R = simulate_model(beta, alpha, days)

print("\nSimulation Completed!")
print("Final Survivors:", round(S[-1], 2))
print("Final Zombies:", round(Z[-1], 2))
print("Final Removed:", round(R[-1], 2))





#------------------------------


# Create time axis
time = np.arange(days + 1)

# Plot simulation results
plt.figure(figsize=(10, 6))

plt.plot(time, S, label="Survivors")
plt.plot(time, Z, label="Zombies")
plt.plot(time, R, label="Removed")

plt.xlabel("Time (Days)")
plt.ylabel("Population")
plt.title("Zombie Outbreak Simulation")

plt.legend()
plt.grid(True)

plt.show()


#------------- التحقق من الشروط-----------------

# Verification Tests

# Test 1: Population Conservation
total_population = S + Z + R

print("\n--- Verification Results ---")

if np.allclose(total_population, N):
    print("Population Conservation: PASSED")
else:
    print("Population Conservation: FAILED")


# Test 2: Non-negative Values
if np.all(S >= 0) and np.all(Z >= 0) and np.all(R >= 0):
    print("Non-negative Values: PASSED")
else:
    print("Non-negative Values: FAILED")


# Test 3: Initial Conditions
if S[0] == S0 and Z[0] == Z0 and R[0] == R0:
    print("Initial Conditions: PASSED")
else:
    print("Initial Conditions: FAILED")



    #------------- سيناريوهات مختلفه-----------------


# Scenario Analysis

scenarios = {
    "Slow Outbreak": {"beta": 0.1, "alpha": 0.3},
    "Baseline": {"beta": 0.3, "alpha": 0.1},
    "Fast Outbreak": {"beta": 0.5, "alpha": 0.05}
}

print("\n--- Scenario Analysis ---")

for name, parameters in scenarios.items():

    scenario_S, scenario_Z, scenario_R = simulate_model(
        parameters["beta"],
        parameters["alpha"],
        days
    )

    print(f"\n{name}")
    print("Final Survivors:", round(scenario_S[-1], 2))
    print("Final Zombies:", round(scenario_Z[-1], 2))
    print("Final Removed:", round(scenario_R[-1], 2))



#-----------طباعه السيناريوهات---------------


# Compare Survivors in All Scenarios

plt.figure(figsize=(10, 6))

for name, parameters in scenarios.items():

    s, z, r = simulate_model(
        parameters["beta"],
        parameters["alpha"],
        days
    )

    plt.plot(
        np.arange(days + 1),
        s,
        label=name
    )

plt.xlabel("Time (Days)")
plt.ylabel("Number of Survivors")
plt.title("Survivors Comparison Across Scenarios")

plt.legend()
plt.grid(True)
plt.show()




# Improved Sensitivity Analysis Graphs
# Sensitivity Analysis Parameters

beta_values = [0.1, 0.2, 0.3, 0.4, 0.5]

alpha_values = [0.05, 0.10, 0.15, 0.20, 0.25]
# 1. Infection Rate Sensitivity
plt.figure(figsize=(9, 5))

survivors_beta = []
zombies_beta = []
removed_beta = []

for b in beta_values:
    s, z, r = simulate_model(b, alpha, days)

    survivors_beta.append(s[-1])
    zombies_beta.append(z[-1])
    removed_beta.append(r[-1])

plt.plot(beta_values, survivors_beta, marker="o", label="Survivors")
plt.plot(beta_values, zombies_beta, marker="o", label="Zombies")
plt.plot(beta_values, removed_beta, marker="o", label="Removed")

plt.xlabel("Infection Rate (Beta)")
plt.ylabel("Final Population")
plt.title("Sensitivity Analysis: Infection Rate")
plt.legend()
plt.grid(True)

plt.savefig("results/infection_sensitivity.png", dpi=300)
plt.show()


# 2. Removal Rate Sensitivity
plt.figure(figsize=(9, 5))

survivors_alpha = []
zombies_alpha = []
removed_alpha = []

for a in alpha_values:
    s, z, r = simulate_model(beta, a, days)

    survivors_alpha.append(s[-1])
    zombies_alpha.append(z[-1])
    removed_alpha.append(r[-1])

plt.plot(alpha_values, survivors_alpha, marker="o", label="Survivors")
plt.plot(alpha_values, zombies_alpha, marker="o", label="Zombies")
plt.plot(alpha_values, removed_alpha, marker="o", label="Removed")

plt.xlabel("Removal Rate (Alpha)")
plt.ylabel("Final Population")
plt.title("Sensitivity Analysis: Removal Rate")
plt.legend()
plt.grid(True)

plt.savefig("results/removal_sensitivity.png", dpi=300)
plt.show()

print("\nImproved sensitivity graphs saved successfully!")



    #---------------------حفظ الرسومات--------------



# Plot 1: Infection Rate Sensitivity
plt.figure(figsize=(9, 5))

for b in beta_values:
    s, z, r = simulate_model(b, alpha, days)
    plt.plot(
        [b] * 3,
        [s[-1], z[-1], r[-1]],
        marker="o"
    )

plt.xlabel("Infection Rate (Beta)")
plt.ylabel("Final Population")
plt.title("Final Population vs Infection Rate")
plt.grid(True)
plt.savefig("results/infection_sensitivity.png", dpi=300)
plt.close()


# Plot 2: Removal Rate Sensitivity
plt.figure(figsize=(9, 5))

for a in alpha_values:
    s, z, r = simulate_model(beta, a, days)
    plt.plot(
        [a] * 3,
        [s[-1], z[-1], r[-1]],
        marker="o"
    )

plt.xlabel("Removal Rate (Alpha)")
plt.ylabel("Final Population")
plt.title("Final Population vs Removal Rate")
plt.grid(True)
plt.savefig("results/removal_sensitivity.png", dpi=300)
plt.close()

print("\nSensitivity graphs saved successfully!")
