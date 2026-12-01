import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(2, 1, "^^", "yellow")
        p(x, y, "", "white")
        if y <= 1:
            p(x, y, "", "red")
        else:
            if 0 < x < 4:
                p(x, y, "", "orange")
            if y > 2:
                if (x + y) % 2 == 0:
                    p(x, y, "", "white")
        if x in [1, 3]:
            p(x, 1, "|", "zinc")

show()