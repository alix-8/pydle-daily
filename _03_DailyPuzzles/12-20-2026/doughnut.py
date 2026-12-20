import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

p = pydle
r = range
for x in r(5):
    for y in r(5):
        p(x, y, "", "brown")
        a = [0, 4, 8]
        b = [0, 2, 4]
        p(x, 4, "", "yellow")
        if x + y in a and x in b:
            p(x, y, "", "white")
p(0, 3, "", "yellow")
p(4, 3, "", "yellow")

show()