print(str(True))
print(str(False))

print(str(11))

print(str(11.1))

print(str([1,2,3]))
print(type(str([1,2,3]))) ## list集合 直接转换为 [1,2,3]的字符串

print(str(set([1,2,3])))
print(type(str(set([1,2,3])))) ## 直接转换为字符串类型的 {1,2,3}

print(str({"name": "test01"}))
print(type(str({"name": "test01"}))) ## 直接转换字符串类型的 {'name': 'test01'}

print(str(None))
print(type(str(None)))


from pathlib import Path
print(__file__)
path = Path(__file__)

print(type(path))
print(str(path))
print(type(str(path))) ## 如果是Path类型的话，直接通过api str() 将其转换为str类型

import time
print(str(time.time_ns()))