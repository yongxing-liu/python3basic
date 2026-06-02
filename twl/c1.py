# -*- coding: utf-8 -*-

# 匿名函数

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.math_utils import add

print(add(1,2))

f = lambda x,y: x+y
print(f(1,2))

# lambda 表达式
# lambda parameter_list: expression（不能写代码语句）
# 三元表达式

# x,y x 大于 与 x 否则 y
# x > y ? x : y

# 条件为真时返回的结果 if 条件判断 else 条件为假时的返回结果

x = 2
y = 1
r =  x if x > y else y
print(r)