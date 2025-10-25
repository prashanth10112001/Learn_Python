# ----------------for loop------------
print("\n----------for loops---------\n")

for i in range(1,11):
    print(i,end=" ")

print()

for i in range(0,16,4):
    print(i,end=" ")

print()

a = ["tea","juice","coke"]

for i in a:
    print(i,end=" ")

print()

for i in enumerate(a):
    print(i)

for idx,val in enumerate(a,start=10):
    print(f"Index is {idx} and value is {val}")

a = ["tea","juice","coke"]
b = [20,40,30]

for item,price in zip(a,b):
    print(f"The item {item} price is {price}")

a = 40
while a<100:
    print(a,end=" ")
    a+=15

print()

a = 2
while a<30:
    if a==10:
        a+=1
        continue
    elif a==12:
        break
    elif a==11:
        a+=1
        pass
    print(a,end=" ")
    a+=1

print()

a = [("one",1),("two",2),("three",3)]

for word,num in a:
    print(word," ",num)

a = 13
b= a%4

if b:
    print(b)

if (b := a%4):
    print(b)

# if (a:=int(input("enter the num: "))) in [1,2,3]:
#     print("the val is",a)
# else:
#     print(a)


print(a)

a = [
    {"id":1,"total":100,"coupon":"p10"},
    {"id":2,"total":150,"coupon":"p20"},
    {"id":3,"total":90,"coupon":"p30"},
]

disc = {
    "p10":(0.2,0),
    "p20":(0.5,0),
    "p30":(0.1,0),
}

for user in a:
    percent, fixed = disc.get(user["coupon"],(0,0))
    discount = user["total"]*percent + fixed
    print(f"{user['id']} paid {user['total']} {discount}")