# String is immutable(original string never changes by any applied function or what so ever) in nature. 
'''
w = 'Rishabh Ghuwalewala'
print(w.lower())
print(w) # Here, the value of string `w` never changes, even if we have applied any function on it. 
#w[4] = 'i'
print(w[4])


a = 'Ram' # Single quoted string
b = " Radhe"
c = """Sita
Ram""" # Triple quoted string
print(a,b)
print(c)

# str_name[), that is str_name[0:3] 0th,1st and 2nd character is included not 3rd character
#Indexing can be done from both the sides, that is starts from 0 in front and starts from -1 in back 

d = a[0:3]
e = b[-2]
print(d)
print(e)

print(b[-4:-1]) 
print(b[1:4])


print(len(b))
print(b.endswith("dhe")) # it is case sensitive 
print(b.startswith("Ra"))
print(b.upper())


y = 'SubhPrabhatam'
print(f"{y} {a} Rishabh Ghuwalewala") # F-string is a new function of Python which allows us to use strings more efficiently. 

# print("Rishabh Ghuwalewala " + y) # in previous versions 

'''
my_stirng = "My name is Rishabh Ghuwalewala"
a = my_stirng.split(" ")
print(a)
new_string = ' / '.join(a)
print(new_string)