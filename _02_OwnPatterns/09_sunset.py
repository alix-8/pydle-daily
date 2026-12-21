import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range

for x in r(5):
    for y in r(5):
        p(x, y, "", "teal")
        if 0 < x < 4 and 0 < y < 4:
            p(x, y, "", "orange")
        if y > 2:
            p(x, y, "", "blue")
p(2, 2, "", "yellow")
p(2, 3, "⛵", "blue")

show()