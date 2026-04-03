import random

landscape = [4, 9, 6, 11, 8, 15, 10, 7, 13, 5, 16, 12]

def get_neighbors(s):
    neighbors = []
    if s > 1: neighbors.append(s - 1)
    if s < len(landscape): neighbors.append(s + 1)
    return neighbors

def first_choice_hc(landscape, start):
    current = start
    path = [current]
    while True:
        neighbors = get_neighbors(current)
        moved = False
        for n in neighbors:
            if landscape[n-1] > landscape[current-1]:
                current = n
                path.append(current)
                moved = True
                break
        if not moved:
            return path, current

def stochastic_hc(landscape, start):
    current = start
    path = [current]
    while True:
        neighbors = get_neighbors(current)
        uphill = [n for n in neighbors if landscape[n-1] > landscape[current-1]]
        if not uphill:
            return path, current
        current = random.choice(uphill)
        path.append(current)

def main():
    print("Start | Algorithm | Path | Terminal | Steps")
    for s in range(1, 13):
        p, t = first_choice_hc(landscape, s)
        print(f"Start={s} — Algorithm=FirstChoice — Path={p} — Terminal={t} — Steps={len(p)-1}")
        p, t = stochastic_hc(landscape, s)
        print(f"Start={s} — Algorithm=Stochastic — Path={p} — Terminal={t} — Steps={len(p)-1}")

    random.seed(42)
    success = 0
    for _ in range(50):
        _, t = stochastic_hc(landscape, 4)
        if t == 11:
            success += 1
    print(f"Reached global max {success} out of 50 times")

if __name__ == "__main__":
    main()
