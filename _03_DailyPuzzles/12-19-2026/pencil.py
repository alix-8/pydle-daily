import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        if 2 < x + y < 6:
            p(x, y, "", "yellow")
for x in r(0, 2):
    for y in r(0, 2):
        if x + y != 2:
            p(4-x, y, "", "black")
            p(x, 4-y, "", "brown")
p(4, 0, "", "red")
p(0, 4, "", "black")

show()