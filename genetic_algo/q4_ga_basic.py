import random

def decode(c):
    return int("".join(map(str,c)),2)

def fitness(c):
    x = decode(c)
    return -x*x + 14*x + 5

def roulette(pop):
    total = sum(fitness(c) for c in pop)
    r = random.random() * total
    s = 0
    for c in pop:
        s += fitness(c)
        if s >= r:
            return c

def crossover(p1,p2):
    point = random.randint(1,3)
    return p1[:point]+p2[point:], p2[:point]+p1[point:]

def mutate(c,pm):
    return [bit if random.random()>pm else 1-bit for bit in c]

def run():
    pop = [[random.randint(0,1) for _ in range(4)] for _ in range(4)]
    for gen in range(10):
        new_pop = []
        for _ in range(2):
            p1 = roulette(pop)
            p2 = roulette(pop)
            c1,c2 = crossover(p1,p2)
            new_pop += [mutate(c1,0.1), mutate(c2,0.1)]
        pop = new_pop
        best = max(pop, key=fitness)
        print(gen, decode(best), fitness(best))

if __name__ == "__main__":
    run()
