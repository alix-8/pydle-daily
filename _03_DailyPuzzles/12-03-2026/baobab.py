import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
b = "brown"
for x in r(5):
    for y in r(5):
        p(x, 4, "", b)
        if y < 3:
            p(x, y, "", "green")
            if (x + y) % 2 != 0:
                p(x, y, "*", "lime")
        if x in r(1, 4):
            p(x, 3, "", b)
            p(x, 2, "", b)

show()