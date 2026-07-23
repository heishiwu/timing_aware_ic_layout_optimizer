import matplotlib.pyplot as plt

def plot(p,path):
    plt.scatter([x for x,y in p.values()],[y for x,y in p.values()])
    plt.savefig(path)
    plt.close()
