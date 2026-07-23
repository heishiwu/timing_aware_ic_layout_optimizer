from src.data_generator import generate
from src.baseline import place
from src.model import optimize
from src.visualization import plot
import os

os.makedirs('outputs',exist_ok=True)

m,n,p,g=generate()
b=place(m,g)
o=optimize(b,p,n)

print('finished')
plot(o,'outputs/result.png')
