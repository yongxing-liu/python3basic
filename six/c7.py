# -*- coding: utf-8 -*-

a = 1
b = 2

if a > b:
    print('go to left')
else:
    print('go to right')

import os

account = os.environ.get('APP_ACCOUNT', 'default_user')
password = os.environ.get('APP_PASSWORD', 'change_me')

print('please input account')
user_account = input()

print('please input password')
user_password = input()

if user_account == account:
    if user_password == password:
        print('success')
else:
    print('fail')
