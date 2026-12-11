import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range

for x in r(5):
    for y in r(5):
        p(x, y, "", "orange")
        if 0 < x < 4:
            p(x, 0, "", "white")
for y in r(5):
    for x in r(1, 5, 2):
        p(x, 2, "", "black")
        p(x, 3, "", "yellow")
p(2, 3, "", "brown")
        
show()        