import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "../.."))
from pydle import *

r = range
p = pydle
for x in r(5):
    for y in r(5):
        p(x, y, "","red")
        if x in [0, 3, 4]:
            p(x, 0, "","black")
        if x == 4:
            a = ["", '╲', "‖", "‖", "U"]
            p(x, y, a[y],"gray")
b = ["", "$", "50"]
c = ["", "00", "10"]
for x in r(1,3):
    for y in r(1,3):
        p(x, 1, b[x],"zinc")
        p(x, 2, c[x],"zinc")

show()