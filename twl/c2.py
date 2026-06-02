# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.sample_data import LIST_X as list_x, LIST_Y as list_y

def square(x,y):
    return x * y

# for x in list_x:
#     square(x)

r = map(square,list_x,list_y)
print(r)
print(list(r))
