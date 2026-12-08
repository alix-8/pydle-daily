import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        if x == 2 and x + y != 3:
            p(x, y, "", "blue")

for x in r(2):
    for y in r(5):
        if 0 < y < 4:
            p(0, y, "", "gray")
            p(4, y, "", "gray")
        if x + y == 1 or x + y == 5:
            p(x, y, "", "gray")
            p(4-x, y, "", "gray")

show()