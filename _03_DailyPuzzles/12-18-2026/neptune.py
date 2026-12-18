import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

p = pydle
r = range

for x in r(5):
    for y in r(5):
        if (x+y)%2 == 0:
            p(x, y, ".", "")
        if 0 < x < 4 and 0 < y < 4:
            p(x, y, "", "blue")
        if x+y == 4:
            c = ""
            if 0 < x < 4 and 0 < y < 4:
                c = "blue"
            p(x, y, "⟋", c)

show()