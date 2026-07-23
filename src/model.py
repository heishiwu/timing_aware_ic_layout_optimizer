import random
from .evaluation import cost

def optimize(place,pins,nets):
    best=dict(place)
    value=cost(best,pins,nets)
    for _ in range(50):
        q=dict(best)
        a,b=random.sample(list(q),2)
        q[a],q[b]=q[b],q[a]
        v=cost(q,pins,nets)
        if v<value:
            best,value=q,v
    return best
