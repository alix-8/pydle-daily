import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
c = ["zinc", "red", "red"]
for y in range(5):
    for x in range(5):
        ring = min(x, y, 4-x, 4-y)
        p(x, y, "", c[ring])
p(2, 1, "🟡", "zinc")
p(1, 2, "▫️", "red")
p(3, 2, "▫️", "red")

show()