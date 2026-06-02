# -*- coding: utf-8 -*-

def funcname(parameter_list):
    pass

# 1.参数列表可以没有
# 2.return value  None

# 1.实现两个数字的相加
# 2.打印输入的参数

# import sys
# sys.setrecursionlimit(1000)

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.math_utils import add

def h(code):
    print(code)

# print(add(1,2))
# h('python')

a = add(1,2)
b = h('python')

print(a,b)

# print(a,b,c,d,e)
