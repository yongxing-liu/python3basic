# -*- coding: utf-8 -*-

DEFAULT_ACCOUNT = 'qiyue'
DEFAULT_PASSWORD = '123456'


def prompt_login():
    print('please input account')
    user_account = input()
    print('please input password')
    user_password = input()
    return user_account, user_password


def check_credentials(user_account, user_password,
                      account=DEFAULT_ACCOUNT, password=DEFAULT_PASSWORD):
    return account == user_account and password == user_password
