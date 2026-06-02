# -*- coding: utf-8 -*-


def print_student_files(name, gender='男', age=18, college='杨挂小学'):
    print('我叫' + name)
    print('我今年' + str(age) + '岁')
    print('我是' + gender + '生')
    print('我在' + college + '上学')


class Student():
    sum = 0
    name = ''
    age = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def do_homework(self):
        print('homework')
