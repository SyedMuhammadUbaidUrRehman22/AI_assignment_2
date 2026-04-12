import random

# ─────────────────────────────────────────────────────────────────
# Q3(a) – Failure Diagnosis
# ─────────────────────────────────────────────────────────────────

def diagnose_hc(landscape, start):
    """Run First-Choice HC and automatically detect the failure mode."""
    current = start
    visited = []
    n = len(landscape)
    while True:
        if current in visited:
            print(f"Terminated at state {current} with f={landscape[current-1]}. "
                  f"Failure mode: Ridge")
            return current, "Ridge"
        visited.append(current)
        val = landscape[current - 1]
        better = []
        equal  = []
        if current > 1:
            lv = landscape[current - 2]
            if lv > val:   better.append(current - 1)
            elif lv == val: equal.append(current - 1)
        if current < n:
            rv = landscape[current]
            if rv > val:   better.append(current + 1)
            elif rv == val: equal.append(current + 1)

        if better:
            current = better[0]   # First-Choice: take first improvement
        elif equal:
            print(f"Terminated at state {current} with f={val}. "
                  f"Failure mode: Plateau")
            return current, "Plateau"
        else:
            print(f"Terminated at state {current} with f={val}. "
                  f"Failure mode: Local Maximum")
            return current, "Local Maximum"


def main_q3a():
    # Three distinct landscapes (≥5 states, not reusing Q1/Q2)
    # Landscape 1: local maximum at state 3 (f=10, both neighbours lower)
    land_local   = [3, 7, 10, 4, 2]          # state 3 is local max
    # Landscape 2: plateau at states 2,3,4 (all f=8)
    land_plateau = [4, 8, 8, 8, 2]           # states 2-4 equal
    # Landscape 3: ridge – state 2 (f=6) and state 4 (f=6) each see the other
    #              as better, causing oscillation  2→4→2→...
    land_ridge   = [3, 6, 2, 6, 1]

    print("=" * 55)
    print("Q3(a) – Failure Diagnosis")
    print("=" * 55)
    print("\nLandscape 1 (local maximum trigger):")
    diagnose_hc(land_local, 3)

    print("\nLandscape 2 (plateau trigger):")
    diagnose_hc(land_plateau, 2)

    print("\nLandscape 3 (ridge trigger):")
    diagnose_hc(land_ridge, 2)


# ─────────────────────────────────────────────────────────────────
# Q3(b) – N-Queens with Stochastic HC + Random Restarts
# ─────────────────────────────────────────────────────────────────

def count_conflicts(board):
    """Return number of attacking pairs (lower = better; 0 = solution)."""
    conflicts = 0
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j]:                   # same row
                conflicts += 1
            elif abs(board[i] - board[j]) == abs(i - j):  # same diagonal
                conflicts += 1
    return conflicts


def stochastic_hc_nqueens(board):
    """Stochastic HC: randomly swap two queens' rows if it reduces conflicts."""
    current = board[:]
    current_conf = count_conflicts(current)
    n = len(current)
    max_no_improve = n * n   # safety limit to avoid infinite loop on flat regions
    no_improve = 0
    while True:
        i, j = random.sample(range(n), 2)
        candidate = current[:]
        candidate[i], candidate[j] = candidate[j], candidate[i]
        new_conf = count_conflicts(candidate)
        if new_conf < current_conf:
            current = candidate
            current_conf = new_conf
            no_improve = 0
            if current_conf == 0:
                break
        else:
            no_improve += 1
            if no_improve >= max_no_improve:
                break
    return current, current_conf


def solve_nqueens_rrhc(num_restarts):
    """Apply RRHC until a zero-conflict solution is found or restarts exhausted."""
    for restart in range(1, num_restarts + 1):
        board = [random.randint(0, 7) for _ in range(8)]
        final, conf = stochastic_hc_nqueens(board)
        if conf == 0:
            return restart, final
    return None, None


def print_board(board):
    n = len(board)
    for row in range(n):
        line = ""
        for col in range(n):
            line += "Q " if board[col] == row else ". "
        print(line)


def main_q3b():
    print("\n" + "=" * 50)
    print("Q3(b) – N-Queens solved with Stochastic HC + RRHC")
    print("=" * 50)
    restarts_needed, solution = solve_nqueens_rrhc(100)
    if solution:
        print(f"Solution found after {restarts_needed} restart(s)")
        print(f"Board representation: {solution}")
        print(f"Conflicts: {count_conflicts(solution)}")
        print()
        print_board(solution)
    else:
        print("No solution found within 100 restarts.")


# ─────────────────────────────────────────────────────────────────
# Q3(c) – Benchmark
# ─────────────────────────────────────────────────────────────────

def benchmark_nqueens(k_values, trials=30):
    print("\n" + "=" * 55)
    print("Q3(c) – N-Queens Benchmark")
    print("=" * 55)
    print(f"{'k':<8} {'Success Rate':<16} {'Avg Restarts to Solution'}")
    print("-" * 45)
    for k in k_values:
        successes = 0
        restart_counts = []
        for _ in range(trials):
            r, sol = solve_nqueens_rrhc(k)
            if sol is not None:
                successes += 1
                restart_counts.append(r)
        rate = successes / trials
        avg_r = sum(restart_counts) / len(restart_counts) if restart_counts else 0
        print(f"{k:<8} {rate:<16.2f} {avg_r:.1f}")


def main():
    main_q3a()
    main_q3b()
    benchmark_nqueens([5, 10, 25, 50, 100])


if __name__ == "__main__":
    main()
