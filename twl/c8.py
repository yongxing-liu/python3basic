# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.decorators import time_decorator as decorator

@decorator  # 装饰器的一个语法糖 @符号
def f1():
    print('This is a function')

f1()
# ES6 class
# @ AOP
# f = decorator(f1)
# f()
