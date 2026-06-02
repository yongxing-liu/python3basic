# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.sample_data import LIST_X as list_x, LIST_Y as list_y

# def square(x):
#     return x * x

# for x in list_x:
#     square(x)

r = map(lambda x: x*x, list_x)
print(list(r))

r = map(lambda x,y: x*x+y, list_x,list_y)
print(list(r))