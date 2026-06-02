# -*- coding: utf-8 -*-
'''
    一段小程序
'''

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.auth_utils import prompt_login, check_credentials

user_account, user_password = prompt_login()

if check_credentials(user_account, user_password):
    print('success')
else:
    print('fail')

# constant 常量（在python里并非正真意义上的常量）大写
# 一个文件就是一个模块
# 变量在函数、类里
