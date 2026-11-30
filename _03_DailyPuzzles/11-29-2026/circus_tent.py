import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *


r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "zinc")
c = ["maroon", "red", "gray"]
for y in (3, 4):
    for x in r(3):
        p(x, y, "", c[x])
        p(4 - x, y, "", c[x])
        p(2, y, "", c[x])
p(2, 1, "", "maroon")
p(1, 2, "", "maroon")
p(3, 2, "", "maroon")
p(2, 2, "", "white")
p(2, 0, "", "blue")
p(3, 0, "", "blue")

show()