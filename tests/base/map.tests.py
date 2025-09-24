mapping = {"name": "lihh1", "age": 20}

print(mapping.keys())
print(list(mapping.keys()))
print(set(mapping.keys()))

print(mapping.values())
print(list(mapping.values()))
print(set(mapping.values()))


for item in mapping:
    ## 此时的item 是key
    print(item)

print(len(mapping)) ## 同样 len 是可以计算 Map 的元素个数的