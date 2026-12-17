import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

p = pydle
r = range
w = "white"

for x in r(5):
    for y in r(5):
        p(x, y, "", "gray")
        if y < 3:
            p(x, y, "", w)
        if 0 < x < 4:
            p(x, 1, "●", w)
for x in r(0, 2):
    for y in r(0,2):
        if x + y != 1:
            p(x, 4-y, "", w)

show()