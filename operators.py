# operators are used to perform operations on variables and values 
# Arithmetic operators(+,-,*,/,//,%,**)....
a=90
b=10
print(a+b)
print(a-b)
print(a*b)
print(a%b)   # output is the remainder 
print(a/b)   # output with decimal value
print(a//b)  # output without decimal value
print(a**b)  # power value

# relational operators.....
a=20
b=21.5
print(a>b)
print(a<b)
print(a==b)
print(a<=b)
print(a>=b)

# equality operator..
a=2
b=98
print(a==b)
print(a!=b)

# logical operators..
# AND- if both are true then  only true else false
# or - if any one of the argument is true its true
# not - complement of it

# ternary operator..
number=202
x= "century" if number == 100 else "Not a century"
print(x)

# Identity operators...
# Returns True if both variables are the same object and false if not.
x=100
y=222
print(x is y)
print(x is not y)

# member operator 
x=[12,33,22,34,5,55,0]
print( 12 in x)
print(22 in x)
print(0 not in x)
print(1000 in x)