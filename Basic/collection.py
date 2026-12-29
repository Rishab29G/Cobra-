# Collections: Counter, namedtuple, OrderedDict, defaultdict, deque
'''
from collections import Counter     # Works like dictonary

a = "aaabbbcccdddffelaigfhy"

my_counter = Counter(a)
print(my_counter)
# print(my_counter.keys())
# print(my_counter.values())

# print(my_counter.most_common(1))
# print(my_counter.most_common(1)[0][0])
print(list(my_counter.elements()))
'''

'''
from collections import namedtuple     # Easy to create and lightweight object type, similar to struct 

Point = namedtuple("Point", 'x,y')    # This will create a class called point with fields x and y
pt = Point(1, -4)
print(pt)
print(pt.x, pt.y)
'''
'''
from collections import OrderedDict   # It remember the order that the items were inserted 
                                      # BTW Built in dictonary also remeber the order from python 3.7 orwards
ordered_dictonary = OrderedDict()

ordered_dictonary['a'] = 1
ordered_dictonary['b'] = 2
ordered_dictonary['c'] = 3
ordered_dictonary['d'] = 4
ordered_dictonary['e'] = 5 
print(ordered_dictonary)
'''

'''
from collections import defaultdict     # default dictonary is also similar to usual dictonary container, only differnce is that it will have default value if the key has not been set

d = defaultdict(int)
d['a'] = 1
d['b'] = 2
print(d['c'])   # It will give the default value of integer as 0 to c
'''

from collections import deque     # It is a double ended queue, which is used to add and remove elements from both the sides 
d = deque()
d.append(1)
d.append(2)
d.append(3)
d.append(4)
d.append(5)
d.appendleft(6)
print(d)

d.pop()
print(d)

d.extend([7,8,9])  # d.extendleft([7,8,9])
print(d)

d.rotate(2)    # d.rotate(-1)
print(d)
