# -*- coding: utf-8 -*-


def add(x, y):
    result = x + y
    return result


def squsum(*param):
    sum = 0
    for i in param:
        sum += i * i
    return sum
