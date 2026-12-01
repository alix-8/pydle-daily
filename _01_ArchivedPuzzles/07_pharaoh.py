import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
e = "yellow"
o = "orange"
for x in r(5):
    for y in r(5):
        p(x, y, "", "blue")
        p(4, y, "", "brown")
        p(0, 3, "", e)
        p(2, 2, "", o)
        p(2, 1, "", "black")        
        if y < 4:
            p(3, y, "", "white")
            p(2, 3, "", "white")
        if x + y == 1:
            p(x, y, "", e)
        if 0 < y < 4:
            p(1, y, "", o)

show()