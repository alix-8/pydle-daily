import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

p = pydle

for y in range(5):
    for x in range(2 - y, 3 + y):
        s = ["", "▪️"]
        p(x, y, s[(x+y)%2], "red")
        p(x, 4, "", "green")
        
p(0, 3, "", "green")
p(4, 3, "", "green")
p(0, 4, "", "black")
p(4, 4, "", "black")

show()