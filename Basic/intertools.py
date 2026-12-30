# Intertools : it is a collection of tools for handling iterators 
# Iterators are data type used in for loop
# itertools: product, permutations, combinations, accumulate, groupby, and infinite iterators

'''
from itertools import product
a = [1,2]
b = [3]
prod = product(a,b, repeat = 2 )
print(list(prod))
'''
'''
from itertools import permutations
a = [1,2,3]
perm = permutations(a)      # Length of permuations can also be given as second argument  perm = permutations(a, 2) 
print(list(perm))
'''
'''
from itertools import combinations   # Will make all possible combination with specified length is given as argument
a = [1,2,3,4]
comb = combinations(a, 2)
print(list(comb))
from itertools import combinations_with_replacement # It also inculdes the number itself in combinations 
b = [1,2,3,4]
comb_wr = combinations_with_replacement(b,2)
print(list(comb_wr))
'''
'''
from itertools import accumulate
import operator
a = [1,2,3,4,5,6]
acc = accumulate(a)
acc1 = accumulate(a, func=operator.mul)
b = [1,2,6,72,4]
acc2 = accumulate(b, func=max)
print(list(acc))
print(list(acc1))
print(list(acc2))
'''
'''
from itertools import groupby # The group by functions make an iterator that return keys and group from inner

def samller_than_3(x):
    return x < 3
a = [1,2,3,4]
grp = groupby(a, key=samller_than_3)      # grp = groupby(a, key=lambda x:x<3 )
for key, value in grp:
    print(key, list(value))

persons = [{'name': 'Rishabh', 'age': 25}, {'name': 'Radhika', 'age': 25}, 
           {'name': 'Vanshita', 'age': 27}, {'name': 'Vishnu', 'age': 30}]
grp1 = groupby(persons, key=lambda x:x['age'])
for key, value in grp1:
    print(key, list(value))
'''

from itertools import count, cycle, repeat

for i in count(10):
    print(i)
    if i == 15:
        break
a = [1,2,3]
# for i in cycle(a):    don not run, it runs for infinite times
#     print(i)

for i in repeat(1,7):
    print(i)