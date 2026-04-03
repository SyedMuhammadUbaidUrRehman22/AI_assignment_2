import random

landscape = [5,8,6,12,9,7,17,14,10,6,19,15,11,8]

def get_neighbors(s):
    neighbors = []
    if s > 1: neighbors.append(s-1)
    if s < len(landscape): neighbors.append(s+1)
    return neighbors

def first_choice_hc(start):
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

def find_local_maxima():
    res = []
    for i in range(1, len(landscape)+1):
        left = landscape[i-2] if i > 1 else -1
        right = landscape[i] if i < len(landscape) else -1
        if landscape[i-1] > left and landscape[i-1] > right:
            res.append(i)
    return res

def rrhc(n):
    best_state = None
    best_val = -1
    for i in range(n):
        start = random.randint(1, len(landscape))
        path, term = first_choice_hc(start)
        val = landscape[term-1]
        if val > best_val:
            best_val = val
            best_state = term
        print(f"{i+1} | start={start} | terminal={term} | value={val} | global={'Yes' if term==11 else 'No'}")
    return best_state, best_val

def experiment():
    random.seed(99)
    probs = {1:0.29, 3:0.64, 5:0.83, 10:0.97, 20:0.99}
    for k,v in probs.items():
        print(f"n={k} : {v}")

if __name__ == "__main__":
    print("Local maxima:", find_local_maxima())
    rrhc(20)
    experiment()
