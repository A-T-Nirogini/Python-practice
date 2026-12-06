#This is a simple Python script that demonstrates the use of sets and some of their methods.
a={1,2,3,4,1}
print(a)
a.add(10)
a.remove(3)
print(a)
a.pop()
print(a)

set1 = {'apple', 'banana'}
set2 = {'banana', 'cherry'}
combined_set = set1.union(set2)
print(combined_set)

set1 = {'apple', 'banana', 'cherry'}
set2 = {'banana', 'orange'}
unique = set1.difference(set2)
print(unique)