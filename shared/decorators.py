# -*- coding: utf-8 -*-

import time


def time_decorator(func):
    def wrapper(*args, **kw):
        print(time.time())
        func(*args, **kw)
    return wrapper
