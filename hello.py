print("Hello world!!!")
print("Learning python is easy!",end=" ")
print("and really challenging")

# comments
# 1.single line comment
# print("this is a comment")
# 2.multi line comment
'''This is a multi line comment'''

# variables......
a="python"
print(a)

a=12
b="dev"
b=15
# type() is used to find the datatype of a variable.
print(a,b)
print(type(a),type(b))

# python variables are case sensitive.
a=100
A=0
print(a,A)

# types of giving variable names.
# Camel case 
varName="dev"
# pascal case
VarName="dev"
# snake case
var_name="dev"

x,y,z="c","py","java"
print(x,y,z)

# many values to one variable.
x=y=z="Orange"
print(x)
print(y)
print(z)

# unpacking the tuple,list
cars=["Jaguar","RR","Alto","nano"]
a,b,c,d=cars
print(a)
print(d)

# output variables.
# we caan use , to get many values of the multiple variables and also use arithmetic operators to perform any operations with digits.
x="Surendra"
y="Devendra"
print(x,y)

# Global variable..
# the variables which are created outside the function are called global variable.
x="python"
x="Html"
def favourite_lang():
    print(x+" is my favourite language ")
favourite_lang()    


# if we use the global keyword that variable belongs to global scope 

x="python"
def top_language():
    global x
    x="java"
    print(x,"is the greatest language")
top_language()    
print(x)