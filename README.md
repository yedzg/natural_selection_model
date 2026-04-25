# natural_selection_model
A Python simulation of natural selection using stochastic processes and variance analysis.
# Stochastic Modeling of Evolutionary Adaptation

This project explores the intersection of **biology and statistics** by simulating natural selection through a stochastic model. 

## Project Overview
The simulation models a bird population where 'Beak Size' is a phenotypic trait subject to environmental selection pressure. Over 50 generations, the model demonstrates how iterative selection leads to **statistical convergence**.

## Key Statistical Concepts Applied
- **Gaussian Noise:** Used to model genetic mutations (`Normal Distribution`).
- **Variance Reduction:** Demonstrates how selection pressure narrows the population distribution (Lowering SD).
- **Stochastic Optimization:** The population "finds" the environmental optimum through iterative sampling.
- **Monte Carlo Simulation:** Using repeated random sampling to obtain numerical results.

## How It Works
1. **Initialization:** A population is generated with a normal distribution ($\mu=5, \sigma=0.8$).
2. **Selection:** Individuals closest to the target size ($14mm$) are selected as parents.
3. **Inheritance:** Offspring traits are calculated as the mean of parents plus a mutation factor.
4. **Analysis:** The shift in mean and variance is tracked across 50 generations.

## Visual Results
![Simulation Results](results.png)
*Figure 1: Boxplot showing the distribution of beak sizes over 50 generations. Note the convergence towards the target and the narrowing of the Interquartile Range (IQR).*
