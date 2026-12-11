import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range
w = "white"
a = [0, 4, 8]
for x in r(5):
    for y in r(5):
        p(x, y, "", "red")
        if 0 < x < 4:
            p(x, 4, "", "brown")
        if y == 0 or y == 4:
            if x + y in a:
                p(x, y, "", "black")
p(1, 2, "", w)
p(3, 1, "", w)
p(3, 3, "", w)

show()