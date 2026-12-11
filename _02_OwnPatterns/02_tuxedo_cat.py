import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range

for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        if 1 < x:
            if y < 4:
                p(x, y, "", "black")
        if 0 < x < 4:
            p(x, 0, "", "blue")
for y in r(5):
    for x in r(1, 5, 2):
        p(x, 2, "", "teal")
p(2, 3, "", "pink")
        
show()