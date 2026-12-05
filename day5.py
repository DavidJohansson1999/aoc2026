import re
import math
from itertools import combinations
from functools import lru_cache
import sys
print(sys.getrecursionlimit())
sys.setrecursionlimit(10000)

with open ("input.txt", "r") as file:
    pattern = []
    for line in file.read().splitlines():
        buttons = re.findall(r"\[([^\]]*)\]", line)

values = set()

def fun(value, pressed):
    cur = pressed[-1]
    if cur.isdigit():
        if value == 0:
            value = int(cur)
        else:
            value = int(str(value) + cur)
    elif "*" in cur:
        value = value * int(cur[-1])
    elif "/" in cur:
        value = math.floor(value / int(cur[-1]))
    elif "->" in cur:
        value = int(str(value).replace(cur[0],cur[-1]))
    elif cur == 'oct':
        octstr = oct(value)
        value = int(octstr[2:])
    elif cur == 'bksp':
        if len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])
    if value >= 10000 or value in values:
        return
    else:
        values.add(value)
        for but in buttons:
            pressed.append(but)
            fun(value, pressed)
            pressed.pop()
            
for but in buttons:
    pressed = [but]
    fun(0, pressed)
print(sum(values))