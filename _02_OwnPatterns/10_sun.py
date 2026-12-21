import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
colors = ["white", "yellow", "orange"]
for x in range(5):
    for y in range(5):
        ring = min(x, y, 4 - x, 4 - y)
        p(x, y, "", colors[ring])
        if ring == 0 and (x + y)%2 == 0:
            p(x, y, "", "yellow")
show()