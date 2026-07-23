def cost(place,pins,nets):
    s=0
    for _,g in pins.merge(nets,on='net_id').groupby('net_id'):
        c=[place[m] for m in g.module_id]
        s+=((abs(c[0][0]-c[1][0])+abs(c[0][1]-c[1][1]))*
            (2 if g.critical.iloc[0] else 1))
    return s
