import random

# ─────────────────────────────────────────────────────────────────
# Reuse Q1 implementations
# ─────────────────────────────────────────────────────────────────

def first_choice_hc(landscape, start):
    current = start
    path = [current]
    n = len(landscape)
    while True:
        val = landscape[current - 1]
        moved = False
        if current > 1 and landscape[current - 2] > val:
            current -= 1; path.append(current); moved = True
        if not moved and current < n and landscape[current] > val:
            current += 1; path.append(current); moved = True
        if not moved:
            break
    return path, current


def stochastic_hc(landscape, start):
    current = start
    path = [current]
    n = len(landscape)
    while True:
        val = landscape[current - 1]
        neighbours = []
        if current > 1 and landscape[current - 2] > val:
            neighbours.append(current - 1)
        if current < n and landscape[current] > val:
            neighbours.append(current + 1)
        if not neighbours:
            break
        current = random.choice(neighbours)
        path.append(current)
    return path, current


# ─────────────────────────────────────────────────────────────────
# Q2 Landscape
# ─────────────────────────────────────────────────────────────────
LANDSCAPE_Q2 = [5, 8, 6, 12, 9, 7, 17, 14, 10, 6, 19, 15, 11, 8]


def find_local_maxima(landscape):
    """Return 1-indexed states whose f-value strictly exceeds both neighbours."""
    n = len(landscape)
    maxima = []
    for i in range(n):
        left_ok  = (i == 0)     or (landscape[i] > landscape[i - 1])
        right_ok = (i == n - 1) or (landscape[i] > landscape[i + 1])
        if left_ok and right_ok:
            maxima.append(i + 1)
    return maxima


def random_restart_hc(landscape, num_restarts, variant='first_choice'):
    """Random Restart Hill Climbing.
    Returns (best_state, best_value, all_results).
    all_results is a list of (start, terminal, path) tuples.
    """
    n = len(landscape)
    global_max_state = landscape.index(max(landscape)) + 1
    best_state = None
    best_value = float('-inf')
    all_results = []

    print(f"\n{'Restart':<10} {'Start':<8} {'Terminal':<10} "
          f"{'f-value':<10} {'Global Max?'}")
    print("-" * 52)

    for r in range(1, num_restarts + 1):
        start = random.randint(1, n)          # 1-indexed, uniform over all states
        if variant == 'first_choice':
            path, terminal = first_choice_hc(landscape, start)
        else:
            path, terminal = stochastic_hc(landscape, start)
        value = landscape[terminal - 1]
        found = "Yes" if terminal == global_max_state else "No"
        print(f"{r:<10} {start:<8} {terminal:<10} {value:<10} {found}")
        all_results.append((start, terminal, path))
        if value > best_value:
            best_value = value
            best_state = terminal

    return best_state, best_value, all_results


# ─────────────────────────────────────────────────────────────────
# Q2(b) – Empirical probability experiment
# ─────────────────────────────────────────────────────────────────

def empirical_probability(landscape, n_restarts, trials=100, variant='first_choice'):
    """Fraction of trials that find the global max in at most n_restarts."""
    global_max_state = landscape.index(max(landscape)) + 1
    n = len(landscape)
    successes = 0
    for _ in range(trials):
        found = False
        for _ in range(n_restarts):
            start = random.randint(1, n)
            if variant == 'first_choice':
                _, terminal = first_choice_hc(landscape, start)
            else:
                _, terminal = stochastic_hc(landscape, start)
            if terminal == global_max_state:
                found = True
                break
        if found:
            successes += 1
    return successes / trials


def theoretical_probability(p, n):
    return 1 - (1 - p) ** n


# ─────────────────────────────────────────────────────────────────
# Q2(c) – Plateau counter extension
# ─────────────────────────────────────────────────────────────────

def random_restart_hc_plateau(landscape, num_restarts, variant='first_choice',
                               plateau_states=None):
    """RRHC with plateau counter."""
    if plateau_states is None:
        plateau_states = set()
    n = len(landscape)
    global_max_state = landscape.index(max(landscape)) + 1
    best_state, best_value = None, float('-inf')
    global_found = plateau_traps = 0

    for _ in range(num_restarts):
        start = random.randint(1, n)
        if variant == 'first_choice':
            path, terminal = first_choice_hc(landscape, start)
        else:
            path, terminal = stochastic_hc(landscape, start)
        value = landscape[terminal - 1]
        if value > best_value:
            best_value = value
            best_state = terminal
        if terminal == global_max_state:
            global_found += 1
        elif terminal in plateau_states:
            plateau_traps += 1

    return best_state, best_value, global_found, plateau_traps


def main():
    landscape = LANDSCAPE_Q2
    n = len(landscape)
    global_max_state = landscape.index(max(landscape)) + 1

    # ── Local maxima ─────────────────────────────────────────────
    print("=" * 55)
    print("Q2 – Local Maxima")
    print("=" * 55)
    maxima = find_local_maxima(landscape)
    print(f"Local maxima at states: {maxima}")
    print(f"(f values: {[landscape[s-1] for s in maxima]})")

    # ── Q2(a) RRHC – 20 restarts, both variants ─────────────────
    print("\n" + "=" * 55)
    print("Q2(a) – RRHC with First-Choice HC (20 restarts)")
    print("=" * 55)
    bs, bv, _ = random_restart_hc(landscape, 20, variant='first_choice')
    print(f"\nBest State = {bs},  Best Value = {bv}")

    print("\n" + "=" * 55)
    print("Q2(a) – RRHC with Stochastic HC (20 restarts)")
    print("=" * 55)
    bs, bv, _ = random_restart_hc(landscape, 20, variant='stochastic')
    print(f"\nBest State = {bs},  Best Value = {bv}")

    # ── Q2(b) Empirical vs theoretical probability ───────────────
    # Derive p from Q1: First-Choice HC on Q2 landscape
    fc_reach_global = 0
    for s in range(1, n + 1):
        _, term = first_choice_hc(landscape, s)
        if term == global_max_state:
            fc_reach_global += 1
    p = fc_reach_global / n
    print(f"\n{'='*55}")
    print(f"Q2(b) – Theoretical p = {fc_reach_global}/{n} = {p:.4f}")
    print(f"{'='*55}")

    restart_counts = [1, 3, 5, 10, 20]
    trials = 100
    print(f"\n{'Restarts (n)':<15} {'Empirical P':<16} {'Theoretical P'}")
    print("-" * 45)
    for nr in restart_counts:
        emp = empirical_probability(landscape, nr, trials=trials)
        theo = theoretical_probability(p, nr)
        print(f"{nr:<15} {emp:<16.4f} {theo:.4f}")

    # ── Q2(c) Plateau analysis ───────────────────────────────────
    TRIALS  = 30
    RESTARTS = 20
    land_orig = landscape[:]
    land_plat = landscape[:]
    land_plat[6] = 17   # f(7)  = 17
    land_plat[7] = 17   # f(8)  = 17
    plateau_set = {7, 8}

    orig_found = orig_traps = plat_found = plat_traps = 0
    for _ in range(TRIALS):
        _, _, gf, pt = random_restart_hc_plateau(
            land_orig, RESTARTS, plateau_states=set())
        orig_found += gf
        orig_traps += pt
        _, _, gf, pt = random_restart_hc_plateau(
            land_plat, RESTARTS, plateau_states=plateau_set)
        plat_found += gf
        plat_traps += pt

    total = TRIALS * RESTARTS
    print(f"\n{'='*56}")
    print(f"Q2(c) – Plateau Analysis ({TRIALS} trials × {RESTARTS} restarts each)")
    print(f"{'='*56}")
    print(f"{'Condition':<22} {'Global Max Found':<22} {'Plateau Traps'}")
    print("-" * 56)
    print(f"{'Before Plateau':<22} {orig_found}/{total:<17} {orig_traps}/{total}")
    print(f"{'After Plateau':<22} {plat_found}/{total:<17} {plat_traps}/{total}")
    print(f"\nPlateau traps per trial (Before): "
          f"{orig_traps/TRIALS:.2f}/{RESTARTS}")
    print(f"Plateau traps per trial (After):  "
          f"{plat_traps/TRIALS:.2f}/{RESTARTS}")


if __name__ == "__main__":
    main()
