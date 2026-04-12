import random

# ─────────────────────────────────────────────────────────────────
# Q5 – GA for Course Scheduling
# ─────────────────────────────────────────────────────────────────

NUM_ROOMS   = 3
NUM_SLOTS   = 4
NUM_COURSES = 6


def random_chromosome():
    """Random list of 6 (room_idx, slot_idx) tuples."""
    return [(random.randint(0, NUM_ROOMS - 1),
             random.randint(0, NUM_SLOTS - 1))
            for _ in range(NUM_COURSES)]


def count_conflicts(chromosome):
    """Count pairs of courses sharing the same (room, slot)."""
    conflicts = 0
    for i in range(len(chromosome)):
        for j in range(i + 1, len(chromosome)):
            if chromosome[i] == chromosome[j]:
                conflicts += 1
    return conflicts


def fitness(chromosome):
    return 100 - 10 * count_conflicts(chromosome)


# ─────────────────────────────────────────────────────────────────
# Q5(b) – Crossover, Repair, Mutation
# ─────────────────────────────────────────────────────────────────

def crossover(p1, p2, point):
    """Standard single-point crossover — may produce conflicting offspring."""
    o1 = p1[:point] + p2[point:]
    o2 = p2[:point] + p1[point:]
    return o1, o2


def repair(chromosome):
    """Post-crossover repair: reassign any duplicate (room, slot) pairs."""
    seen = set()
    repaired = []
    for gene in chromosome:
        if gene not in seen:
            seen.add(gene)
            repaired.append(gene)
        else:
            # Find first conflict-free (room, slot)
            placed = False
            for r in range(NUM_ROOMS):
                for s in range(NUM_SLOTS):
                    if (r, s) not in seen:
                        seen.add((r, s))
                        repaired.append((r, s))
                        placed = True
                        break
                if placed:
                    break
            if not placed:
                # Fallback: assign randomly (all 12 slots used)
                new_gene = (random.randint(0, NUM_ROOMS - 1),
                            random.randint(0, NUM_SLOTS - 1))
                repaired.append(new_gene)
                seen.add(new_gene)
    return repaired


def mutate(chromosome, p_m):
    """With probability p_m per gene, reassign to a random (room, slot)."""
    return [(random.randint(0, NUM_ROOMS - 1), random.randint(0, NUM_SLOTS - 1))
            if random.random() < p_m else gene
            for gene in chromosome]


# ─────────────────────────────────────────────────────────────────
# Q5(c) – Full Scheduling GA
# ─────────────────────────────────────────────────────────────────

def tournament_selection(population):
    """Tournament selection with size 2."""
    a, b = random.sample(population, 2)
    return a if fitness(a) >= fitness(b) else b


def run_scheduling_ga(pop_size=20, generations=50, p_m=0.1, verbose=True):
    population   = [random_chromosome() for _ in range(pop_size)]
    gen_history  = []
    solution_gen = None

    for gen in range(generations):
        population.sort(key=fitness, reverse=True)
        best     = population[0]
        best_fit = fitness(best)
        gen_history.append((gen, best_fit))

        if verbose:
            print(f"Gen {gen:>3}: Best Fitness = {best_fit:>4}, "
                  f"Conflicts = {count_conflicts(best)}")

        if best_fit == 100 and solution_gen is None:
            solution_gen = gen
            if verbose:
                print(f"\nSolution found at generation {gen}: {best}")
                print_schedule(best)

        new_pop = []
        while len(new_pop) < pop_size:
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            point = random.randint(1, NUM_COURSES - 1)
            o1, o2 = crossover(p1, p2, point)
            o1 = repair(mutate(o1, p_m))
            o2 = repair(mutate(o2, p_m))
            new_pop.append(o1)
            if len(new_pop) < pop_size:
                new_pop.append(o2)
        population = new_pop

    population.sort(key=fitness, reverse=True)
    best = population[0]
    if verbose and solution_gen is None:
        print(f"\nFinal best schedule (no conflict-free solution found):")
        print(f"Conflicts: {count_conflicts(best)}  Fitness: {fitness(best)}")
        print_schedule(best)

    return best, solution_gen, gen_history


def print_schedule(chromosome):
    rooms = ["R1", "R2", "R3"]
    slots = ["T1", "T2", "T3", "T4"]
    print("\nCourse assignments:")
    for idx, (r, s) in enumerate(chromosome, start=1):
        print(f"  C{idx}: Room {rooms[r]}, Time {slots[s]}")


def main():
    # ── Q5(a) – 5 random chromosomes ─────────────────────────────
    print("=" * 62)
    print("Q5(a) – Five Random Chromosomes")
    print("=" * 62)
    print(f"{'Chromosome':<45} {'Conflicts':<12} {'Fitness'}")
    print("-" * 62)
    for _ in range(5):
        ch = random_chromosome()
        c  = count_conflicts(ch)
        print(f"{str(ch):<45} {c:<12} {fitness(ch)}")

    # ── Q5(b) – Crossover conflict demo ──────────────────────────
    print("\n" + "=" * 62)
    print("Q5(b) – Crossover Conflict Example")
    print("=" * 62)
    p1 = [(0,0),(1,1),(2,2),(0,1),(1,2),(2,3)]
    p2 = [(2,2),(1,1),(0,0),(2,2),(1,1),(0,3)]
    point = 3
    o1, o2 = crossover(p1, p2, point)
    print(f"Parent 1: {p1}  conflicts={count_conflicts(p1)}")
    print(f"Parent 2: {p2}  conflicts={count_conflicts(p2)}")
    print(f"Crossover at point {point}:")
    print(f"Offspring 1: {o1}  conflicts={count_conflicts(o1)}")
    print(f"Offspring 2: {o2}  conflicts={count_conflicts(o2)}")

    # ── Repair demo ───────────────────────────────────────────────
    print("\n" + "=" * 62)
    print("Q5(b) – Repair Demonstration")
    print("=" * 62)
    conflict_ch = [(0,0),(0,0),(1,1),(2,2),(2,2),(1,1)]
    print(f"Before repair: {conflict_ch}")
    print(f"  Conflicts = {count_conflicts(conflict_ch)}, "
          f"Fitness = {fitness(conflict_ch)}")
    repaired = repair(conflict_ch)
    print(f"After repair:  {repaired}")
    print(f"  Conflicts = {count_conflicts(repaired)}, "
          f"Fitness = {fitness(repaired)}")

    # ── Q5(c) – Full GA run ───────────────────────────────────────
    print("\n" + "=" * 62)
    print("Q5(c) – Full Scheduling GA (pop=20, gen=50, pm=0.1)")
    print("=" * 62)
    run_scheduling_ga(pop_size=20, generations=50, p_m=0.1, verbose=True)


if __name__ == "__main__":
    main()
