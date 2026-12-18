import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
o = "blue"
for x in r(5):
    for y in r (5):
        p(x, y, "", "pink")
for x in r(0, 2):
    for y in r(0, 2):
        if x + y < 2:
            p(x, y, "", o)
            p(x, 4-y, "", o)
            p(4-x, y, "", o)
            p(4-x, 4-y, "", o)

p(2, 2, "╱", "red")
p(3, 1, "╱", "pink")
p(4, 0, "⠿", "yellow")


show()