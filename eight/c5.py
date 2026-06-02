# -*- coding: utf-8 -*-

# 参数
# 1.必须参数:
# a.形式参数，形参
# b.实际参数，实参
# 2.关键字参数

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.math_utils import add

c = add(y=3,x=2)  # 关键字参数
# 代码的可读性
# 区别在于函数的调用上
