# Datatypes in python...

# 1.integer
x=10
print(type(x),x)

# 2.float
y=3.17
print(type(y),y)

# 3.complex
z=10+2j
print(type(z),z)

# 4.lists
a=["Apple","mango","banana","dragon"]
print(type(a),a)

#5.tuple
b=("dev","suri","dan")
print(type(b))

# 6.range
range(100)

i=0
for i in range(10):
    print(i)
print(type(i))

# 7.dictionary.
d={"name":"Devendra","age":23,"role":"AI engineer"}
print(d)
print(type(d))

# none datatype.
n=None
print(type(n))   


# casting.
x=int(1)
y=int(3.26)
z=int("345666")
print(type(x))
print(type(y))
print(type(z))
