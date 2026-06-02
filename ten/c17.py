# -*- coding: utf-8 -*-

import re

s = 'life is short,i use python,i love python'
r = re.search('life(.*)python(.*)python',s)
if r is not None:
    print(r.group(0))
    print(r.group(1))
    print(r.group(2))
    print(r.group(0,1,2))
    print(r.group())
else:
    print('Pattern not found in string')


# r = re.findall('life(.*)python',s)
# print(r)