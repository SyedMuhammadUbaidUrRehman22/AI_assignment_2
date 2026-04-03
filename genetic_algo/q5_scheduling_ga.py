import random

def random_chromosome():
    return [(random.randint(0,2), random.randint(0,3)) for _ in range(6)]

def conflicts(ch):
    c=0
    for i in range(len(ch)):
        for j in range(i+1,len(ch)):
            if ch[i]==ch[j]:
                c+=1
    return c

def fitness(ch):
    return 100 - 10*conflicts(ch)

def mutate(ch,pm):
    for i in range(len(ch)):
        if random.random()<pm:
            ch[i]=(random.randint(0,2), random.randint(0,3))
    return ch

def run():
    pop=[random_chromosome() for _ in range(20)]
    for gen in range(50):
        pop=sorted(pop,key=fitness,reverse=True)
        best=pop[0]
        print(gen,fitness(best))
        new_pop=pop[:5]
        while len(new_pop)<20:
            p1,p2=random.sample(pop[:10],2)
            point=random.randint(1,5)
            child=p1[:point]+p2[point:]
            new_pop.append(mutate(child,0.1))
        pop=new_pop

if __name__=="__main__":
    run()
