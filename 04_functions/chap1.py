def order(name,chai_type):
    print(name," ",chai_type)

order("aman","masala")
order("ria","lemon")
order("vian","ginger")

def fetch():
        print("fetching")
    
def filter_sp():
    print("filtering")

def summarize():
    print("summarizing")


def report():
    fetch()
    filter_sp()
    summarize()
    print("report generated!")

report()

def calc_tea(cups,price):
     return cups*price

print(calc_tea(3,15))

def add_vat(price,vat_rate):
     return price* (100+vat_rate)/100

orders = [100,200,300]

for price in orders:
     print(add_vat(price,10))

def serve():
    a = "bike"
    def order():
        a = "cycle"
        print("inner func",a)
    order()
    print("inside",a)

a="car"
serve()
print("Outside",a)

def serve():
    a = "nice"
    def inside_serve():
        nonlocal a # acces to above variable inside to inside func only 
        a = "inside nice"
    inside_serve()
    print(a)

serve()

boss = "new"

def cake():
    
    def pastry():
        global boss
        boss = "heidi"
    pastry()

cake()
print(boss)

a = "ginger tea"

def prepare(order):
    print(f"Chai type is {order}")

prepare("nice stuff")
prepare(a)

orders = [1,2,3]

def edits(cup):
    cup[1] = 23

edits(orders)
print(orders)

def making(tea,milk,sugar ):
    print(tea,milk,sugar)

making("chai","priya","ganna")
making(tea="green",milk="priya",sugar="nice")

def specials(*ingredients,**extras):
    print(ingredients)
    print(extras)

specials("cinnamon","car","bike",23,"nice to", sweet="gulab",picke="mothers")

# def orders(order=[]):
#     order.append("masala")
#     print(order)


def orders(order=None):
    if order is None:
        order = []
    print(order)

orders()
orders()

def make_chai():
    print("here is your choice")
    # return "here is yur chai"

res = make_chai()
print(res)

def idle_chai():
    pass

print(idle_chai())

def idle_chai():
    return 120

total = idle_chai()
print(total)

def idle_chai(cups_left):
    if cups_left ==0:
        return "sorry chai over"
    return "chai is ready"
    

print(idle_chai(0))
print(idle_chai(5))

def idle_chai():
    return 120,100

sp = idle_chai()
print(sp)
sp,cp = idle_chai()
print(sp,cp)

def latter(cups):
    return cups*100

total = 0

def after_we(cups):
    global total
    total+=cups

def pours(n):
    print("n=",n)
    if n==0:
        return "ALl cups done"
    return pours(n-1)

print(pours(3))

chais = ["light", "ginger", "lemon", "light"]

stores = list(filter(lambda chai: chai != "light", chais))
print(stores)

def choas(a="masala"):
    '''this is documentinh teh sdddddd
    '''

    """jghbmsdcoishkjd"""
    return a

print(choas.__doc__)
print(choas.__name__)

import recipie.flavours
print(recipie.flavours.eleichi_chai())

from recipie.flavours import eleichi_chai,ginger_chai
print(ginger_chai)

from .recipie.flavours import eleichi_chai,ginger_chai
