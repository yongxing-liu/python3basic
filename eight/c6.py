# -*- coding: utf-8 -*-

# 3.默认参数

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.student_utils import print_student_files

print_student_files('哈哈','男',18,'杨挂小学')

print_student_files('哈哈')
print('~~~~~~~~~~~~~~~~~~~~~')
print_student_files('呵呵')
print('~~~~~~~~~~~~~~~~~~~~~')
print_student_files('呵呵','女',18)
print('~~~~~~~~~~~~~~~~~~~~~')
print_student_files('果果',age = 17,college = '光明小学',gender = '女')
# 实参会和形参对应起来

# 不能把参数放在默认参数后

