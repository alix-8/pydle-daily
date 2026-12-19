import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle
r = range
for x in r(5):
    for y in r(5):
        p(x, y, "", "white")
        c = ["", "1️", "2️", "3️"]
        if 0 < x < 4 and y != 3:
            p(x, y, "", "")
            p(x, 4, c[x], " ")
p(2, 3, "", " ")
p(2, 1, "", "white")      
p(1, 1, "︵", " ")
p(3, 1, "︶", " ")
p(2, 0, ")", " ")
p(2, 2, "(", " ")

show()