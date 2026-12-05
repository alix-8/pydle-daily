import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "blue")
for x in r(0, 2):
    for y in r(3, 5):
        p(x, y, "", "white")
        p(4-x, y, "", "white")
        p(4-x, 4-y, "", "white")
for x in r (1, 4):
    for y in r(1, 4):
        if x % 2 != 0 and y == 3 or y == 1:
            p(x, y, "", "blue")
p(1, 1, "", "yellow")

show()