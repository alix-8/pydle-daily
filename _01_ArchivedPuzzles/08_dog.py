import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
b = "brown"
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
    for y in r(2, 4):
        if x < 4:
            p(x, 3, "", b)
        else:
            p(x, 2, "", b)
        for x in r(1, 4):
            p(x, y, "", b)
    for x in r(1, 5, 2):
        p(x, 4, "", b)
p(3, 2, "", "black")
p(3, 1, "", b)

show()