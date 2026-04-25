import random
import matplotlib.pyplot as plt
import numpy as np  # Statistical calculations

# --- PARAMETERS ---
POP_SIZE = 100
GENERATIONS = 50
TARGET_BEAK_SIZE = 14.0  # The environmental optimum
MUTATION_SIGMA = 0.4     # Standard deviation of mutation noise
SURVIVAL_RATE = 0.2      # Only top 20% survive (Strong Selection Pressure)

# Initialize population with a normal distribution
population = [random.normalvariate(5, 0.8) for _ in range(POP_SIZE)]

history = [population[:]] 

print("--- Simulation Started ---")
print(f"Target Beak Size: {TARGET_BEAK_SIZE}mm\n")

# --- SIMULATION LOOP ---
for gen in range(GENERATIONS + 1):
    # 1. CALCULATE STATISTICS (For your CV/Report)
    current_mean = np.mean(population)
    current_variance = np.var(population)
    
    if gen % 10 == 0:
        print(f"Generation {gen:2d} | Mean: {current_mean:.2f} | Variance: {current_variance:.4f}")

    # 2. SELECTION
    population.sort(key=lambda x: abs(x - TARGET_BEAK_SIZE))
    survivors = population[:int(POP_SIZE * SURVIVAL_RATE)]
    
    # 3. REPRODUCTION & MUTATION
    next_gen = []
    while len(next_gen) < POP_SIZE:
        parents = random.sample(survivors, 2)
        offspring = np.mean(parents) + random.normalvariate(0, MUTATION_SIGMA)
        next_gen.append(max(1.0, offspring))
    
    population = next_gen
    history.append(population[:])

# --- VISUALIZATION ---
plt.figure(figsize=(12, 6))
plt.boxplot(history[::5], labels=[f"Gen {i}" for i in range(0, len(history), 5)])
plt.axhline(y=TARGET_BEAK_SIZE, color='r', linestyle='--', label='Environmental Optimum')
plt.title("Statistical Distribution of Beak Sizes Over Generations", fontsize=14)
plt.xlabel("Generation", fontsize=12)
plt.ylabel("Beak Size (mm)", fontsize=12)
plt.legend()
plt.show()