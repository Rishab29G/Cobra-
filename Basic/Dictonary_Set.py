# Dictonary: Contains key:value.  Unordered, mutable, indexed, duplicate keys not allowed

d = {} # empty dictonary 
a = {
    'key' : 'value',
    33 : 'Rishabh',
    'list' : [1,23,45]
}
print(a['list'])
print(a.items())
print(a.keys())
a.update({33:'Rishabh Ghuwalewala',34:'Laxmi Ghuwalewala'})
print(a)
print(a.get('key'))
# print(a.get('key34')) # return None
# print(a['key34']) # Gives an error

#Sets : Contains only values. Only unique values, unindexed, unordered, items inside set is immutable(but, set is mutable in itself)
#       You can not have List inside the Set
s1 = {2, 45, 463, 45, 45, 'Rishabh Ghuwalewala'}
e = set()  # Dont's use s = {} as empty set, as it is empty dictionary.
s1.add(True)
s1.remove(45)
# s.pop()
print(s1)
s2 = {2, 57, 1 ,56, 'Rishabh Ghuwalewala'}
print(s1.union(s2))
print(s1.intersection(s2)) # {True, 2, 'Rishabh Ghuwalewala'} True because, 1 == ture; hash(True) == hash(1) 🤯