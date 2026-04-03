import random

demands = [12,45,23,67,34,19,56,38,72,15,49,61,
           27,83,41,55,30,77,64,18,52,39,71,26,
           44,91,33,58,22,85,16,69,47,74,31,53]

def fitness(state):
    return sum(demands[i] for i in state) - 50

def random_state():
    return set(random.sample(range(36),10))

def neighbors(state):
    res=[]
    for s in state:
        for i in range(36):
            if i not in state:
                new=set(state)
                new.remove(s)
                new.add(i)
                res.append(new)
    return res

def hc(state):
    current=state
    while True:
        neigh=neighbors(current)
        best=max(neigh,key=fitness)
        if fitness(best)<=fitness(current):
            return current
        current=best

def rrhc():
    best=None
    best_val=-1
    for _ in range(30):
        s=random_state()
        res=hc(s)
        if fitness(res)>best_val:
            best_val=fitness(res)
            best=res
    print("Best fitness:", best_val)
    print("State:", best)

if __name__=="__main__":
    rrhc()
