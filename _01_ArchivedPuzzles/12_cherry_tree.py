import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from pydle import *

r = range
p = pydle

for x in r(5):
    for y in r(5):
        p(2, y, "", "brown")
        
for x in r(1, 4):
    for y in r(1, 3):
        p(x, y, "🍒", "green")

p(2, 0, "", "green")

show()