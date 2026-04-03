import random

def diagnose_hc(landscape, start):
    visited = set()
    current = start
    while True:
        if current in visited:
            print(f"Terminated at {current} with ridge")
            return
        visited.add(current)

        neighbors = []
        if current > 1: neighbors.append(current-1)
        if current < len(landscape): neighbors.append(current+1)

        better = [n for n in neighbors if landscape[n-1] > landscape[current-1]]
        equal = [n for n in neighbors if landscape[n-1] == landscape[current-1]]

        if not better and not equal:
            print(f"Terminated at {current} with local maximum")
            return
        if not better and equal:
            print(f"Terminated at {current} with plateau")
            return

        current = better[0]

def conflicts(board):
    c = 0
    n = len(board)
    for i in range(n):
        for j in range(i+1,n):
            if board[i]==board[j] or abs(board[i]-board[j])==abs(i-j):
                c += 1
    return c

def stochastic_hc(board):
    current = board[:]
    while True:
        best = current
        for _ in range(20):
            i,j = random.sample(range(8),2)
            new = current[:]
            new[i],new[j] = new[j],new[i]
            if conflicts(new) < conflicts(best):
                best = new
        if conflicts(best) >= conflicts(current):
            return current
        current = best

def solve_rrhc(k):
    for i in range(k):
        board = [random.randint(0,7) for _ in range(8)]
        sol = stochastic_hc(board)
        if conflicts(sol) == 0:
            print("Solved at restart:", i+1)
            return sol
    print("No solution found")

if __name__ == "__main__":
    solve_rrhc(100)
