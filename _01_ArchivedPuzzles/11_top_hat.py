import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "black")
        if y < 4 and x == 1 or x < 1 and y == 4:
            p(x, y, "", "gray")
    for x in r(1, 4):
        p(x, 2, "", "yellow")

    for y in r(0, 4):
        p(0, y, "", "white")
        p(4, y, "", "white")

show()