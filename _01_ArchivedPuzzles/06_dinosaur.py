import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
g = "green"
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        for y in r(2, 4):
            p(x, y, "", g)
            if x == 0:
                p(x, y, "", "yellow")
        if x in [1, 4]:
            p(x, 4, "", g)
p(0, 0, "", "black")
p(0, 1, "", g)
p(1, 0, "", g)

show()