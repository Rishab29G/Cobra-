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

from itertools import combinations   # Will make all possible combination with specified length is given as argument
a = [1,2,3,4]
comb = combinations(a, 2)
print(list(comb))
from itertools import combinations_with_replacement # It also inculdes the number itself in combinations 
b = [1,2,3,4]
comb_wr = combinations_with_replacement(b,2)
print(list(comb_wr))