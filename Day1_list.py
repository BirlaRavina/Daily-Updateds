# list data type and its methos
l = [1, 2, 44 ,1, 5, 'a', 'hello', 5.6]
print(l)

# append element at last place
l.append(100)
l.append(200)
print("append", l)

# extend or add another list to existing list
l.extend([300, 400])
l.extend((1, 2, 3))
print("extended list", l)

# insert a value to specific position
l.insert(3, 45)
print(l)
print(l.count(1))

# clear all the items from the list
# l.clear()
# reverse a list
l.reverse()

# sorted a list
l3 = [4,3,2 ,4, 1]
print(sorted(l3))
print(l3)
print("reversed list", l)

# sort to list permanent
l2 = [9,4,3,5,55,31,1]
l2.sort()
print("sorted list", l2)

# copy a list
l4 = l3
print(l4)
l4.append('hello')
print(l3, l4)

# copy a list using copy()
l4 = l3.copy()
l4.extend((45, 66))
print(l3, l4)