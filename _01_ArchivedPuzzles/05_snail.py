
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        if y == 4 and x > 0:
            p(x, y, "", "yellow")
        if x == 1 and y > 0:
            p(x, y, "", "yellow")
            p(x, 1, "", "orange")
for x in r(2,5):
    for y in r(1, 4):
        p(x, y, "", "brown")
        if x + y <= 4:
            p(x, y, "", "white")

p(0, 0, "", "black")
p(2, 0, "", "black")

show()