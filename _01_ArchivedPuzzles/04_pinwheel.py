import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "zinc")
        if y == 2:
            p(x, y, "", "green")
            if x < 2 :
                p(x, y, "", "maroon")
        if x == 2:
            p(x, y, "", "navy")
            if y > 2:
                p(x, y, "", "purple")

p(1, 1, "", "maroon")
p(3, 1, "", "navy")
p(1, 3, "", "purple")
p(3, 3, "", "green")
p(2, 2, "O", "yellow")

show()