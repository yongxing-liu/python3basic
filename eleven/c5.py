# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.enums import VIP, Common

# result = VIP.GREEN > VIP.BLACK
result1 = VIP.GREEN is VIP.GREEN
print(result1)
# VIP.black VIP.green
# print(VIP.YELLOW.value)
# print(type(VIP.YELLOW.name))
# print(type(VIP.YELLOW))
# print(VIP['GREEN'])

# 枚举类型、枚举的名字、枚举的值
# VIP.YELLOW = 6

for v in VIP:
    print(v)
