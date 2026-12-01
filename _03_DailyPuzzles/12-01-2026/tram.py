import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "zinc")
        if x in [2, 3] and y == 0:
            p(x, y, "=", "brown")
        if x in [1, 4] and y == 4:
            p(x, y, "", "gray")
for x in r(1, 5):
    for y in r(1, 4):
        p(x,y, "", "blue")
        if x in [2, 3] and y == 2:
            p(x, y, "", "white")

show()