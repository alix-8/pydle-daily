import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range
c = ["red", "yellow"]
for x in r(5):
    for y in r(5):
        ring = min(x, y, 4-x, 4-y) > 0
        p(x, y, "", c[ring])
        if x in (0,4) and y in (0,4):
            p(x, y, "", "white")
        if y == 2:
            a = "yellow"
            if (x+y)%2 != 0:
                a = "white"
            p(x, y, "", a)
p(2, 1, "", "red")

show()