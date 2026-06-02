# -*- coding: utf-8 -*-

a = 1
b = 2

if a > b:
    print('go to left')
else:
    print('go to right')

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.auth_utils import prompt_login, check_credentials

user_account, user_password = prompt_login()

if check_credentials(user_account, user_password):
    print('success')
else:
    print('fail')
