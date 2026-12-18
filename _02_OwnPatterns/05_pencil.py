import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        c = [3, 4, 5]
        if x + y in c:
            p(x, y, "", "yellow")
for x in r (0, 2):
    for y in r(0, 2):
        if x + y != 2:
            p(4-x, y, "", "black")
            p(x, 4-y, "", "brown")
p(0, 4, "", "black")
p(4, 0, "", "red")

show()