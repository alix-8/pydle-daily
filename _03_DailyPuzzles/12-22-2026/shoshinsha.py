import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

p = pydle
r = range
for x in r(5):
    for y in r(5):
        c = ""
        if x < 2:
            c = "yellow"
        elif x > 2:
            c = "green"
        else:
            c = "lime"
        p(x, y, "", c)
for y in r(2):
    for x in r(1+y, 4-y):
        p(x, y, "", "white")
p(0, 4, "", "white")
p(4, 4, "", "white")

show()