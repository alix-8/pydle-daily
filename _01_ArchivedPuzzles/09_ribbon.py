import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
for x in r(1, 4):
    for y in r(0, 2):
        p(x, y, "", "maroon")
for x in r(3):
    for y in r(2, 5):
        if x + y == 4:
            p(4-x, y, "", "red")
            p(x, y, "", "maroon")
        

p(2, 1, "", "white")

show()