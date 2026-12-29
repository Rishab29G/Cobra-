# Dictonary: Contains key:value.  Unordered, mutable, indexed, duplicate keys not allowed
# Tuple as a key is possible in dictonary but list is not possible
'''
d = {} # empty dictonary 
a = {
    'key' : 'value',
    33 : 'Rishabh',
    'list' : [1,23,45]
}
a["email"] = 'max@gmail.com'
print(a['list'])
del a['email']
# print(a.items())
# print(a.keys())
# a.update({33:'Rishabh Ghuwalewala',34:'Laxmi Ghuwalewala'})
print(a)
# print(a.get('key'))
# print(a.get('key34')) # return None
# print(a['key34']) # Gives an error
try:
    print(a['name'])
except:
    print("Error")
'''
'''
for key in a:     # By default it prints keys
    print(key)
# OR
for key in a.keys():
    print(key)

for values in a.values():
    print(values)
'''
'''
for keys, values in a.items():
    print(f"{keys} : {values}")
'''
'''
b = a        # Both a and b are pointing to same dictonary in the memory 
b["email"] = 'max@gmail.com'
print(b)
print(a)
'''
'''
b = a.copy()  # or    b =  dict(a)
b["email"] = 'max@gmail.com'
print(b)
print(a)
'''

#Sets : Contains only values. Only unique values, unindexed, unordered, items inside set is immutable(but, set is mutable in itself)
#       You can not have List inside the Set

'''
s1 = {2, 45, 463, 45, 45, 'Rishabh Ghuwalewala'}
e = set()  # Dont's use s = {} as empty set, as it is empty dictionary.
s1.add(True)
s1.remove(45)
s1.discard(45)    # If the element is not found, it does not generate error
# s.pop()
print(s1)
s2 = {2, 57, 1 ,56, 'Rishabh Ghuwalewala'}
print(s1.union(s2))
print(s1.intersection(s2)) # {True, 2, 'Rishabh Ghuwalewala'} True because, 1 == ture; hash(True) == hash(1) 🤯
'''
setA = {1, 2, 3, 4, 5, 6, 7, 8, 9}
setB = {1, 2, 3, 10, 11, 12}
diff1 = setA. difference(setB)
diff2 = setB. difference(setA)
diff3 = setA.symmetric_difference(setB)
# setA.update(setB)
# setA.intersection_update(setB)
# setA.difference_update(setB)
# setA.symmetric_difference(setB)
print(setA)
'''
print (diff1)
print (diff2)
print (diff3)
'''

# setB = setA      # Both a and b are pointing to same set in the memory, so , value of setA is also changed 
setB = setA.copy()   #  setB = set(setA)
setB.add(23)
print(setA)
print(setB)

a = frozenset([1,2,3,4,5,6,7,8,9])   # Any update methods does not works but unino, intersection, etc.. works
# a.add(2)