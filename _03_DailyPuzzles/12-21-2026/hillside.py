import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

p = pydle
r = range
c = ["🐑", "🪨", " "]

for x in r(5):
    for y in r(5):
        p(x, y, c[((4-x)+y)%3], "green")
        p(x, 0, "", "blue")
        p(4, 0, "☀️", "blue" )
        if x == 0 or x == 4:
            p(x, 1, "", "blue")

show() 