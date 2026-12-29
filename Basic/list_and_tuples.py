# Unlike string, list are mutable in nature. Thay can store multi data type values. It is just indexed like string 


#List
xyz = ['apple', 79, "Sita Ram", 45.797, True, False]
print(xyz[-4])
a = len(xyz)
print(a)
xyz[0] = "Banana" # Because it is mutable. 
print(xyz) 
print(xyz[1:4])
xyz.append("Rishabh Ghuwalewala")

#xyz.reverse()
xyz.pop(-1)
xyz.insert(3, "Sita")
print(xyz) 


# just like strings, Tuples are immutable in nature 
#Tuple
a = (0,1,2,3,4,5,6, 'Rishabh Ghuwalewala', False)
print(type(a))
print(a.count(1))
print(len(a))


# working with tuple is much more efficient than working with list.
#  Also, creation time of tuple is much faster than list and also less space is occupied by tuple than the list. 