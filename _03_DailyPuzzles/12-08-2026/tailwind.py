import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *


r = range
for x in r(5):
    for y in r(5):
        pydle(x, y, "", "white")
for x in r(1, 5):
    for y in r (0, 2):
        if (x + y) % 2 == 0:
            pydle(x, y, "", "navy")
            pydle(4-x, 4-y, "", "blue")

show()