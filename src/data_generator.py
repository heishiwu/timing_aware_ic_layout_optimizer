import numpy as np
import pandas as pd

def generate(seed=1,n=30,grid=(12,12)):
    r=np.random.default_rng(seed)
    m=pd.DataFrame({'module_id':[f'M{i}' for i in range(n)],'area':r.integers(1,3,n)})
    nets=[]; pins=[]
    for i in range(40):
        nid=f'N{i}'
        nets.append({'net_id':nid,'critical':bool(r.random()<0.3)})
        for x in r.choice(m.module_id,3,replace=False):
            pins.append({'net_id':nid,'module_id':x})
    return m,pd.DataFrame(nets),pd.DataFrame(pins),grid
