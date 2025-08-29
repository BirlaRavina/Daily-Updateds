# set and its methods
s = {2, 3, 4, 6 , 22}
print(s)
# add an element
s.add(20)
print(s)
# remove any perticuler element
s.remove(6)
print(s)
# remove element from first position
s.pop()
print(s)

s1 = {1, 2,3, 4, 5,6}
s2 = { 3, 4, 5, 7}
print(s1.union(s2))
print(s1.union())
print(s1.difference(s2))
print(s1.issubset(s2))
print(s2.issubset(s1))
print(s1.issuperset(s2))
print(s2.issuperset(s1))
print(s1.symmetric_difference(s2))
print(s1.intersection(s2))