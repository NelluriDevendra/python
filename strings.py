# strings in python are sequence of characters encoded inside double quotes.
a="alex"
print(type(a),a)

# multiline strings
b="""this is about the multi-
line strings in the programming language 
python"""
print(b)

# strings as arrays
name="Devendra"
print(name[1])

# looping through array.
for x in "Devendra":
    print(x)

# to find length of a string.
x="bfiwubieukjcnkw"
print(len(x))

# checking if a string is present in a text.
message="This is a message written to check whether a string is present in a given text or not."
print("Devendra" in message)

print("Devendra" not in message)    

# string slicing..
x="This is about string slicing"
print(x[0:])
print(x[:])
print(x[:27])
print(x[9:18])
print(x[::-1])


# string methods.
a="python is intresting"
print(a.upper())
print(a.lower())
print(a.strip())
print(a.replace("p","C"))
print(a.split(" "))

# string concatenations

x="Nelluri"
y="Devendra"
z=x + " " + y
print(z)

# f-strings used to concatenate text and numbers
age=22
name="N.Devendra"
combined=f"My name is {name}, I am {age} years old"
print(combined)

# escape characters.
print("This\n is\n about\n the\n escape characters\n in\n python ")