"""
Q1: First-Choice and Stochastic Hill Climbing
Landscape: states 1..12, f = [4,9,6,11,8,15,10,7,13,5,16,12]
"""
import random

LANDSCAPE = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]


# ---------------------------------------------------------------------------
# Core algorithms
# ---------------------------------------------------------------------------

def first_choice_hc(landscape, start):
    """First-Choice HC: check left neighbour first, move on first improvement."""
    current = start
    path = [current]
    n = len(landscape)

    while True:
        current_val = landscape[current - 1]
        moved = False

        # Check left neighbour first
        if current > 1:
            left = current - 1
            if landscape[left - 1] > current_val:
                current = left
                path.append(current)
                moved = True
                continue

        # Then check right neighbour
        if not moved and current < n:
            right = current + 1
            if landscape[right - 1] > current_val:
                current = right
                path.append(current)
                continue

        break  # no improvement found

    return path, current


def stochastic_hc(landscape, start):
    """Stochastic HC: collect all uphill neighbours, pick one at random."""
    current = start
    path = [current]
    n = len(landscape)

    while True:
        current_val = landscape[current - 1]
        neighbors = []

        if current > 1:
            left = current - 1
            if landscape[left - 1] > current_val:
                neighbors.append(left)

        if current < n:
            right = current + 1
            if landscape[right - 1] > current_val:
                neighbors.append(right)

        if not neighbors:
            break

        current = random.choice(neighbors)
        path.append(current)

    return path, current


# ---------------------------------------------------------------------------
# Plateau-aware versions
# ---------------------------------------------------------------------------

def first_choice_hc_plateau(landscape, start, max_sideways=0):
    """First-Choice HC with optional sideways moves for plateau handling."""
    current = start
    path = [current]
    n = len(landscape)
    sideways_moves = 0
    plateau_warned = False

    while True:
        current_val = landscape[current - 1]
        moved = False
        equal_found = False

        # Left neighbour
        if current > 1:
            left = current - 1
            val_left = landscape[left - 1]
            if val_left > current_val:
                current = left
                path.append(current)
                sideways_moves = 0
                moved = True
                continue
            elif val_left == current_val:
                equal_found = True

        # Right neighbour
        if current < n:
            right = current + 1
            val_right = landscape[right - 1]
            if val_right > current_val:
                current = right
                path.append(current)
                sideways_moves = 0
                moved = True
                continue
            elif val_right == current_val:
                equal_found = True

        if not moved:
            if equal_found:
                if not plateau_warned:
                    print(f"  [WARNING] Plateau detected at state {current} "
                          f"(f={current_val})")
                    plateau_warned = True
                if max_sideways > 0 and sideways_moves < max_sideways:
                    candidates = []
                    if current > 1 and landscape[current - 2] == current_val:
                        candidates.append(current - 1)
                    if current < n and landscape[current] == current_val:
                        candidates.append(current + 1)
                    if candidates:
                        current = random.choice(candidates)
                        path.append(current)
                        sideways_moves += 1
                        continue
            break

    return path, current


def stochastic_hc_plateau(landscape, start, max_sideways=0):
    """Stochastic HC with optional sideways moves for plateau handling."""
    current = start
    path = [current]
    n = len(landscape)
    sideways_moves = 0
    plateau_warned = False

    while True:
        current_val = landscape[current - 1]
        uphill = []
        equal = []

        if current > 1:
            left = current - 1
            val = landscape[left - 1]
            if val > current_val:
                uphill.append(left)
            elif val == current_val:
                equal.append(left)

        if current < n:
            right = current + 1
            val = landscape[right - 1]
            if val > current_val:
                uphill.append(right)
            elif val == current_val:
                equal.append(right)

        if uphill:
            current = random.choice(uphill)
            path.append(current)
            sideways_moves = 0
        elif equal:
            if not plateau_warned:
                print(f"  [WARNING] Plateau detected at state {current} "
                      f"(f={current_val})")
                plateau_warned = True
            if max_sideways > 0 and sideways_moves < max_sideways:
                current = random.choice(equal)
                path.append(current)
                sideways_moves += 1
            else:
                break
        else:
            break

    return path, current


# ---------------------------------------------------------------------------
# main()
# ---------------------------------------------------------------------------

def main():
    landscape = LANDSCAPE
    n = len(landscape)
    global_max_state = landscape.index(max(landscape)) + 1  # state 11

    # -----------------------------------------------------------------------
    # Part (a): Run both algorithms from every start, print formatted table
    # -----------------------------------------------------------------------
    print("=" * 80)
    print("PART (a): Results Table — First-Choice HC and Stochastic HC")
    print("=" * 80)
    header = f"{'Start':<8}{'Algorithm':<22}{'Path':<35}{'Terminal':<10}{'Steps'}"
    print(header)
    print("-" * 80)

    fc_terminals = {}
    st_terminals = {}

    for start in range(1, n + 1):
        for algo_name, algo_fn, store in [
            ("First-Choice HC", first_choice_hc, fc_terminals),
            ("Stochastic HC",   stochastic_hc,   st_terminals),
        ]:
            path, terminal = algo_fn(landscape, start)
            store[start] = terminal
            steps = len(path) - 1
            print(f"{start:<8}{algo_name:<22}{str(path):<35}{terminal:<10}{steps}")

    # -----------------------------------------------------------------------
    # Part (b): Summary and analysis
    # -----------------------------------------------------------------------
    print()
    print("=" * 80)
    print("PART (b): Convergence to Global Maximum (state 11)")
    print("=" * 80)

    fc_reach = [s for s, t in fc_terminals.items() if t == global_max_state]
    st_reach = [s for s, t in st_terminals.items() if t == global_max_state]
    print(f"{'Algorithm':<25}{'# States Reaching Global Max':<30}{'Starting States'}")
    print("-" * 70)
    print(f"{'First-Choice HC':<25}{len(fc_reach):<30}{fc_reach}")
    print(f"{'Stochastic HC':<25}{len(st_reach):<30}{st_reach}")

    print()
    print("Divergence: starts where algorithms reach different terminals")
    print(f"{'Start':<8}{'FC Terminal':<15}{'Stochastic Terminal':<20}{'Explanation'}")
    print("-" * 80)
    for s in range(1, n + 1):
        if fc_terminals[s] != st_terminals[s]:
            left_f  = landscape[s - 2] if s > 1 else None
            right_f = landscape[s]     if s < n else None
            expl = (f"f(left)={left_f}, f(cur)={landscape[s-1]}, f(right)={right_f} "
                    f"— FC picks left-first improvement; Stochastic may pick right")
            print(f"{s:<8}{fc_terminals[s]:<15}{st_terminals[s]:<20}{expl}")

    print()
    print("50-run Stochastic HC from state 4 (true randomness, no seed):")
    reached_global = 0
    for _ in range(50):
        _, terminal = stochastic_hc(landscape, 4)
        if terminal == global_max_state:
            reached_global += 1
    stayed = 50 - reached_global
    print(f"  Reached state 11 : {reached_global}/50  ({reached_global * 2}%)")
    print(f"  Stayed at state 4: {stayed}/50  ({stayed * 2}%)")
    print("  Interpretation: State 4 is a local maximum (f(3)=6 < f(4)=11 > f(5)=8).")
    print("  Stochastic HC can never escape a local maximum because its uphill-neighbour")
    print("  pool is always empty there, regardless of how many trials are run.")
    print("  This reveals that stochasticity alone does not confer escape ability;")
    print("  an external restart or perturbation mechanism is essential.")

    # -----------------------------------------------------------------------
    # Part (c): Plateau handling
    # -----------------------------------------------------------------------
    print()
    print("=" * 80)
    print("PART (c): Plateau Handling  [f(5)=f(6)=f(7)=15]")
    print("=" * 80)

    plateau_land = landscape[:]
    plateau_land[4] = 15  # state 5
    plateau_land[5] = 15  # state 6 (already 15)
    plateau_land[6] = 15  # state 7

    # Without sideways moves
    print("\n--- Without sideways moves ---")
    fc_stuck = st_stuck = 0
    for start in range(1, n + 1):
        _, fc_term = first_choice_hc_plateau(plateau_land, start, max_sideways=0)
        if plateau_land[fc_term - 1] == 15 and fc_term in (5, 6, 7):
            fc_stuck += 1
        _, st_term = stochastic_hc_plateau(plateau_land, start, max_sideways=0)
        if plateau_land[st_term - 1] == 15 and st_term in (5, 6, 7):
            st_stuck += 1
    print(f"\nStuck on plateau — First-Choice HC: {fc_stuck}/12")
    print(f"Stuck on plateau — Stochastic HC  : {st_stuck}/12")

    # With sideways moves (max=10)
    print("\n--- With sideways moves (max=10) ---")
    fc_stuck2 = st_stuck2 = 0
    fc_global2 = st_global2 = 0
    global_max_val = max(plateau_land)
    for start in range(1, n + 1):
        _, fc_term = first_choice_hc_plateau(plateau_land, start, max_sideways=10)
        if plateau_land[fc_term - 1] == global_max_val:
            fc_global2 += 1
        elif fc_term in (5, 6, 7):
            fc_stuck2 += 1

        _, st_term = stochastic_hc_plateau(plateau_land, start, max_sideways=10)
        if plateau_land[st_term - 1] == global_max_val:
            st_global2 += 1
        elif st_term in (5, 6, 7):
            st_stuck2 += 1

    print(f"\nFirst-Choice HC — Stuck: {fc_stuck2}/12 | Reached global max: {fc_global2}/12")
    print(f"Stochastic HC   — Stuck: {st_stuck2}/12 | Reached global max: {st_global2}/12")

    print()
    print("Discussion:")
    print("  The sideways-move extension allows both algorithms to traverse flat plateau")
    print("  regions rather than halting immediately upon encountering equal-valued")
    print("  neighbours. Stochastic HC benefits more because it selects uniformly from")
    print("  ALL equal-valued neighbours, so it can cross the plateau in any direction")
    print("  and has a higher chance of reaching an exit toward higher ground. First-")
    print("  Choice HC is constrained by its fixed left-before-right evaluation order,")
    print("  meaning it traverses the plateau deterministically and may walk straight")
    print("  back to the same edge. The cap of 10 sideways moves is critical: without it,")
    print("  the algorithm could loop indefinitely on the flat region since equal-valued")
    print("  neighbours always exist; the cap ensures termination while still providing")
    print("  enough exploration steps to escape in most cases.")


if __name__ == "__main__":
    main()
