import random

# ─────────────────────────────────────────────────────────────────
# Q4(a) – Core GA Components
# ─────────────────────────────────────────────────────────────────

def decode(chromosome):
    """Convert a 4-bit binary list to integer x using base-2."""
    return int("".join(map(str, chromosome)), 2)


def fitness(chromosome):
    """f(x) = -x^2 + 14x + 5."""
    x = decode(chromosome)
    return -x**2 + 14*x + 5


def roulette_select(population):
    """Fitness-proportionate selection.
    Shifts all values so minimum fitness maps to 1 (handles negative fitnesses).
    Uses random.random() for the spin."""
    fit_vals = [fitness(ind) for ind in population]
    min_fit  = min(fit_vals)
    shifted  = [f - min_fit + 1 for f in fit_vals]
    total    = sum(shifted)
    r = random.random()
    cumulative = 0.0
    for ind, s in zip(population, shifted):
        cumulative += s / total
        if r <= cumulative:
            return ind
    return population[-1]


def single_point_crossover(parent1, parent2, point):
    """Single-point crossover at given bit index; returns two offspring."""
    o1 = parent1[:point] + parent2[point:]
    o2 = parent2[:point] + parent1[point:]
    return o1, o2


def mutate(chromosome, p_m):
    """Bit-flip mutation: each bit flipped independently with probability p_m."""
    return [1 - bit if random.random() < p_m else bit
            for bit in chromosome]


def test_components():
    test_chroms = [[0,1,1,0], [1,0,0,1], [1,1,0,0], [0,0,1,1]]
    print("=" * 45)
    print("Q4(a) – Component Test")
    print("=" * 45)
    print(f"{'Chromosome':<22} {'Decoded x':<12} {'f(x)'}")
    print("-" * 45)
    for ch in test_chroms:
        print(f"{str(ch):<22} {decode(ch):<12} {fitness(ch)}")


# ─────────────────────────────────────────────────────────────────
# Q4(b) – Complete GA
# ─────────────────────────────────────────────────────────────────

def run_ga(pop_size, num_generations, p_m, elitism, verbose=True):
    """Complete GA.  Returns list of (generation, best_fitness, best_x)."""
    population = [[random.randint(0, 1) for _ in range(4)]
                  for _ in range(pop_size)]
    history = []

    for gen in range(num_generations):
        population.sort(key=fitness, reverse=True)
        best     = population[0]
        best_fit = fitness(best)
        history.append((gen, best_fit, decode(best)))

        if verbose:
            print(f"\n--- Generation {gen} ---")
            print(f"{'Chromosome':<22} {'x':>4} {'f(x)':>7}")
            for ind in population:
                marker = "  <-- BEST" if ind == best else ""
                print(f"{str(ind):<22} {decode(ind):>4} {fitness(ind):>7}{marker}")
            print(f"Best: {best}  x={decode(best)}, f={best_fit}")

        new_pop = []
        if elitism:
            new_pop.append(best[:])

        while len(new_pop) < pop_size:
            p1    = roulette_select(population)
            p2    = roulette_select(population)
            point = random.randint(1, 3)
            o1, o2 = single_point_crossover(p1, p2, point)
            o1 = mutate(o1, p_m)
            o2 = mutate(o2, p_m)
            new_pop.append(o1)
            if len(new_pop) < pop_size:
                new_pop.append(o2)

        population = new_pop

    return history, fitness(population[sorted(range(len(population)),
                                               key=lambda i: fitness(population[i]),
                                               reverse=True)[0]]), \
           decode(population[sorted(range(len(population)),
                                    key=lambda i: fitness(population[i]),
                                    reverse=True)[0]])


# ─────────────────────────────────────────────────────────────────
# Q4(c) – Experiments
# ─────────────────────────────────────────────────────────────────

def experiment_elitism(trials=30, pop_size=4, generations=20, p_m=0.1):
    results = {'no_elitism': [], 'elitism': []}
    for use_elitism in [False, True]:
        key = 'elitism' if use_elitism else 'no_elitism'
        for _ in range(trials):
            hist, _, _ = run_ga(pop_size, generations, p_m, use_elitism, verbose=False)
            best_fit = max(h[1] for h in hist)
            gens_to_50 = next((h[0] for h in hist if h[1] >= 50), generations)
            found_opt  = any(h[2] == 7 for h in hist)
            results[key].append((best_fit, gens_to_50, found_opt))
    return results


def experiment_mutation(p_m_values, trials=30, pop_size=4, generations=20):
    results = {}
    for p_m in p_m_values:
        fits = []
        for _ in range(trials):
            hist, _, _ = run_ga(pop_size, generations, p_m, elitism=True, verbose=False)
            fits.append(max(h[1] for h in hist))
        results[p_m] = fits
    return results


# ─────────────────────────────────────────────────────────────────
# Q4(d) – Manual step (printed for report)
# ─────────────────────────────────────────────────────────────────

def manual_step():
    pop = [[0,1,1,0],[1,0,0,1],[1,1,0,0],[0,0,1,1]]
    total_fit = sum(fitness(ch) for ch in pop)
    print("\n" + "=" * 60)
    print("Q4(d) – Manual GA Step")
    print("=" * 60)
    print(f"{'Individual':<12} {'Chromosome':<20} {'x':>4} {'f(x)':>6} {'Sel. Prob':>12}")
    print("-" * 60)
    cumulative = 0.0
    cumulative_probs = []
    for i, ch in enumerate(pop):
        f = fitness(ch)
        prob = f / total_fit
        cumulative += prob
        cumulative_probs.append(cumulative)
        print(f"P{i+1:<11} {str(ch):<20} {decode(ch):>4} {f:>6} {prob:>12.4f}")
    print(f"\nTotal fitness = {total_fit}")
    print(f"Cumulative probabilities: {[round(c,4) for c in cumulative_probs]}")

    r_vals = [0.12, 0.47, 0.68, 0.91]
    selected = []
    for r in r_vals:
        for i, cp in enumerate(cumulative_probs):
            if r <= cp:
                selected.append(i)
                break
    print(f"\nRandom numbers: {r_vals}")
    print(f"Selected indices (0-based): {selected}")
    p1, p2 = pop[selected[0]], pop[selected[1]]
    p3, p4 = pop[selected[2]], pop[selected[3]]
    print(f"Parent Pair 1: {p1} and {p2}")
    print(f"Parent Pair 2: {p3} and {p4}")

    # Crossover at position 2 (after bit index 1 → first 2 bits from p1)
    point = 2
    o1, o2 = single_point_crossover(p1, p2, point)
    o3, o4 = single_point_crossover(p3, p4, point)
    print(f"\nCrossover at position {point}:")
    print(f"O1 = {o1}  x={decode(o1)}, f={fitness(o1)}")
    print(f"O2 = {o2}  x={decode(o2)}, f={fitness(o2)}")
    print(f"O3 = {o3}  x={decode(o3)}, f={fitness(o3)}")
    print(f"O4 = {o4}  x={decode(o4)}, f={fitness(o4)}")

    # Mutation on O1
    per_bit_r = [0.08, 0.43, 0.91, 0.05]
    p_m = 0.1
    mutated = [1 - b if r < p_m else b for b, r in zip(o1, per_bit_r)]
    print(f"\nMutation on O1={o1} with per-bit r={per_bit_r}, pm={p_m}:")
    for i, (b, r) in enumerate(zip(o1, per_bit_r)):
        action = "FLIP" if r < p_m else "keep"
        print(f"  Bit {i}: {b}, r={r} → {action} → {mutated[i]}")
    print(f"Mutated O1 = {mutated}  x={decode(mutated)}, f={fitness(mutated)}")


def main():
    test_components()

    print("\n" + "=" * 55)
    print("Q4(b) – Complete GA Run (pop=4, gen=10, pm=0.1, elitism=False)")
    print("=" * 55)
    run_ga(4, 10, 0.1, elitism=False, verbose=True)

    print("\n" + "=" * 55)
    print("Q4(c) – Elitism Comparison (30 trials, 20 generations)")
    print("=" * 55)
    res = experiment_elitism(trials=30, pop_size=4, generations=20, p_m=0.1)
    for key in ['no_elitism', 'elitism']:
        data    = res[key]
        avg_fit = sum(d[0] for d in data) / len(data)
        found   = sum(1 for d in data if d[2])
        avg_gen = sum(d[1] for d in data) / len(data)
        label   = "No Elitism" if key == 'no_elitism' else "Elitism"
        print(f"\n{label}:")
        print(f"  Avg best fitness      : {avg_fit:.2f}")
        print(f"  Runs finding x=7      : {found}/30")
        print(f"  Avg gens to reach f≥50: {avg_gen:.2f}")

    print("\n" + "=" * 55)
    print("Q4(c) – Mutation Rate Study (30 trials each)")
    print("=" * 55)
    pm_values = [0.01, 0.1, 0.3, 0.5]
    mut_res = experiment_mutation(pm_values, trials=30)
    print(f"{'Mutation Rate':<16} {'Avg Best Fitness'}")
    print("-" * 35)
    for pm, fits in mut_res.items():
        print(f"{pm:<16} {sum(fits)/len(fits):.2f}")

    manual_step()


if __name__ == "__main__":
    main()
