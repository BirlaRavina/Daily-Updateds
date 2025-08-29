# Dictionaries and its methods
dct = {'name': 'asd', 'age':22, 'city': 'Indore'}
print(dct)
print(dct['name'])
dct['fullName'] = 'abc'
print(dct)
for i, j in dct.items():
    print(i,':', j)
for i in dct.values():
    print(i, end=' ')
for k in dct.keys():
    print(k)


# fromkeys and zip()
k = [1, 2, 3, 4]
# v = 'a'
v = ('a', 'b', 'c', 'd')
newdct = dict.fromkeys(k, v)
dct2 = dict(zip(k, v))
print(newdct)
print(dct2)
dct2.pop(1)
dct2.popitem()
print(dct2)
print(dct2.values())
print(dct2.keys())