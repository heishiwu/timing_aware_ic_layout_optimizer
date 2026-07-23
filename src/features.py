def extract(modules,pins,nets):
    d={m:0 for m in modules.module_id}
    for _,r in pins.merge(nets,on='net_id').iterrows():
        d[r.module_id]+=int(r.critical)
    x=modules.copy()
    x['criticality']=x.module_id.map(d)
    return x.sort_values('criticality',ascending=False)
