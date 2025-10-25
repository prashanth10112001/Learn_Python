sugar_amount = 2
print(f"Initial sugar: {sugar_amount}")

# these are immutable not by value by identity
# the value is sugar_amount was initially pointed towards number 2 
# but next you initialized with 12 so now it points towards 12 but still number 2 is present
# here the reference is changed

sugar_amount = 12
print(f"second sugar: {sugar_amount}")

print(f"Id of 2: {id(2)}") #1674416554256
print(f"Id of 12: {id(12)}") #1674416554576

# -----------------SET MUTABLE----------------------------------

print("----------Sets----------")

spice_mix = set()
print(f"Initiial spice mix id is: {id(spice_mix)} ")
spice_mix.add("ginger")
spice_mix.add("cardamon")
spice_mix.add("lemon")
print(f"After spice mix id is: {id(spice_mix)} ")

# -----------------Numbers - integer,boolean,real - float, complex numbers-------------------

print("----------Integers----------")

black_tea_grams = 14
ginger_grams = 3


total_grams =  black_tea_grams + ginger_grams
print(f"Total grams of base tea is {total_grams}")

remain_grams =  black_tea_grams - ginger_grams
print(f"Total grams of remaining base tea is {remain_grams}")

milk_litres = 7
servings = 4
milk_per_servings = milk_litres/servings
print(f"Milk per serving is {milk_per_servings}")

total_tea_bag = 7
pots = 4
bags_per_pot = total_tea_bag // pots
print(f"while tea bags per pot is per {bags_per_pot}")

a = 10
b= 3
c = a / b
print(f"c is {c}") #3.3333333333333
c = a%b
print(f"c is {c}") 

print(a**b) # 10^3

a = 1_000_000_000
print(a) #10000000000


# -------------------boolean-------------------------

print("----------boolean----------")

a = True
b = 5
print(a+b) #True=1-> 1+5=6

a = 0
print(bool(a)) #false
a=2
print(bool(a)) #true
a=None
print(bool(a)) #false

# ---------------------logical operators and , or , not---------------

print("-----------logical operators----------")
a =True
b=False
print(a and b)
print(a or b)

# ------------------Real Numbers-------------------

print("-----------Real Numbers----------")

import sys
from fractions import Fraction
from decimal import Decimal

a = 95.5
b = 95.49

print(a)
print(b)
print(a-b)
# print(sys.float_info)


# ------------------Strings-------------------

print("-----------Strings----------")

a = "hello buddy"
b = "nice to meet you"

print(f"{a}:{b}")

print(a[:5])
print(a[5:])
print(a[3:5])
print(a[::])
print(a[::1])
print(a[::2])
print(a[::-1])
print(a[::-2])

a = "new character äDhĠġ"
print(a)
b=a.encode("utf-8")
print(b)
c=a.encode("utf-8").decode("utf-8")
print(c)


# ---------------------Tuples () Immutable----------------------

print("-----------Tuples----------")

a =("car","bike","cycle")
(c,d,e) = a
print(c,d,e)

a , b = 2,1
print(a,b)
a,b=b,a
print(a,b) 

a =("car","bike","cycle")
print("car" in a)
print("plane" in a)
print("bike" not in a)

# ---------------List [] , Mutable-------------

print("\n-----------List----------\n")

a =["car","bike","cycle"]
print(a)
a.append("plane")
print(a)
a.remove("bike")
print(a)

b =["milk","oil","pepsi"]
b.extend(a)
print(a)
print(b)

b.insert(2,"chips")
print(b)

c=b.pop()
print(b)
print(c)

b.reverse()
print(b)

b.sort()
print(b)

c = [1,2,3,4,5]
print(max(c),min(c))

# ------------Operator Overloading------------------------

a = ["bike","car"]
b = ["milk","juice"]
c = a + b
print(c)

c = ["car","water"]*3
print(c)

a = bytearray(b"BARISOPEN")
print(a)
b=a.replace(b"BAR",b"CAR")
print(a)
print(b)

# ------------------Set {} , always unique -------------------

print("\n----------Sets----------\n")

a = {"car","bike","plane","cycle"}
b = {"boat","rocket","bike","motor"}

c = a | b
print(c)

d = a & b
print(d)


e = a - b
print(e)

print("plane" in e)
print("bike" in e)

# -----------------------Dictionary {:}-------------------------

print("\n----------Dictionary----------\n")

a = dict({"a":1,"b":2})
print(type(a))
print(a)

a = {"one":1,"two":2}
print(a["one"])

a["three"]=3
a["one"]="okati"
print(a)

del a["two"]
print(a)

print("one" in a)

print(a.keys())
print(a.values())
print(a.items())

b={"one":"onna","two":2}
a.update(b)
print(a)
# print(a["size"]) #gives error bcz not exists
print(a.get("size","Not exists"))

# -----------------datetime, time, calendar, timedelta, arrow, dateutil-------------------------

print("\n----------Advance Data Types----------\n")

# import arrow

# a = arrow.utcnow()
# print(a)
# a.to("Europe/Rome")
# print(a)

from collections import namedtuple

a = namedtuple("chaiProfile",["one","two","three"])
print(a)
