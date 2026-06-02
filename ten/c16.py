# -*- coding: utf-8 -*-

import re

s = '83C72D1D8E67'
# re.match/re.search return None when there is no match
r = re.match('\d',s)
if r is not None:
    print(r.span())
else:
    print('No match found')

r1 = re.search('\d',s)
if r1 is not None:
    print(r1.group())
else:
    print('No search result found')

r2 = re.findall('\d',s)
print(r2)
