import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle

for y in range(5):
    for x in range(5):
        p(x, y, "", "black")
        if y > 0 and 0 < x < 4:
                p(x, y, "", "orange")
        if x == 0 or x == 4:
            if y < 4:
                p(x, y, "", "red")
        p(x, 1, "", "red")
p(2, 2, "", "red")

show()