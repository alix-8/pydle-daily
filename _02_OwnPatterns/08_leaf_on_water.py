import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range

for x in r(5):
    for y in r(5):
        p(x, y, "", "blue")

        if 0 < x < 4 and 0 < y < 4:
            p(x, y, "", "green")
            if x + y == 4:
                p(x, y, "╱", "green")
for y in r(4, 5):
    for x in r(1, 3):
        p(x, y, "", "teal")
        p(y,x, "", "teal")
p(1, 1, "", "blue")
p(0, 4, "", "green")
p(3, 3, "", "teal")

help(pydle)

show()