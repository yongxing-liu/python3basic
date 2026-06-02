# -*- coding: utf-8 -*-

# 模版
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shared.student_utils import Student as BaseStudent

class Student(BaseStudent):
    name = 'qiyue'

    def __init__(self,name,age):  # self 代表的是实例
        super().__init__(name, age)
        print(self.name)

student1 = Student('haha',18)
print(student1.__dict__)
# print(student1.name) 寻找，先在实例中寻找，没有的话再在类中寻找
# print(Student.name)
print(Student.__dict__)