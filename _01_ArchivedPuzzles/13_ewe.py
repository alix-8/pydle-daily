import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range
a = ["gray", "orange"]
for x in r(5):
    for y in r(5):
        p(x, y, "=", "white")
        if 0<x<4 and 0<y<4:
            p(x, y, "", "zinc")
        if y < 2:
            p(0, y, "", a[y])
            p(4, y, "", a[y])
p(1, 2, "", "black")
p(3, 2, "", "black")
        
show()