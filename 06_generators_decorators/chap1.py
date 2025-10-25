# generators one at a time , generating
"""
    Generators have keywords yield , saves memory , you dont want results immediately
"""

def serve_chai():
    yield "Cup 1:masala chai"
    yield "Cup 2:ginger chai"
    yield "Cup 3:lemon chai"

stall = serve_chai()
print(stall)
# print(list(stall))
# print(set(stall))
for cup in stall:
    print(cup)

def get_chai_list():
    return ["cup 1","cup 2","cup 3"]

def get_chai_gen():
    yield "cup 1"
    yield "cup 2"
    yield "cup 3"

chai = get_chai_gen()
print(chai)
print(next(chai))
print(next(chai))
print(next(chai))


# ---------------INfinite Generators-------------------
print("\n---------INfinite Generators----------\n")

# these are used on streams and rall time , constant updates , drains memory

# def infinte_chai():
#     count = 1
#     while True:
#         yield f"Refil #{count}"
#         count+=1

# refil = infinte_chai()
# user2 = infinte_chai()

# for _ in range(3):
#     print(next(refil))

# print()
# for _ in range(6):
#     print(next(user2))

# ---------------Send Values to Generators-------------------
print("\n---------Send Values to Generators----------\n")

def chai_customer():
    print("Welcomcom eto order")
    order = yield
    while True:
        print(f"Preparing {order}")
        order = yield # if we comment it goes into infinite loop

stall = chai_customer()

next(stall) # start the generator

stall.send("masala chai")
stall.send("ginger chai")

# ---------------Yield from and close Generators-------------------
print("\n---------Yield from and close Generators----------\n")

def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"

def imported_chai():
    yield "Matcha"
    yield "Oolong"

def full_menu():
    yield from local_chai()
    yield from imported_chai()

for chai in full_menu():
    print(chai)

def chai_stall():
    try:
        while True:
            order = yield "waiting for chai order"

    except:
        print("Stall closed no more chai")

stall = chai_stall()

print(next(stall))
stall.close()

# --------------- Decorators -------------------
print("\n--------- Decorators ----------\n")

from functools import wraps

def my_decorator(func):

    @wraps(func)
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper

@my_decorator
def greet():
    print("Hello from decorators")

greet()
print(greet.__name__) # gives as wrapper not as greet , but after using tool wraps now you get as greet


# --------------- Logger with Decorators -------------------
print("\n--------- Logger with decorator ----------\n")

from functools import wraps

def log_activity(func):
    @wraps(func)
    def wrapper(*args,**kwrags):
        print(f"Calling {func.__name__}")
        result = func(*args,**kwrags)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@log_activity
def brew_chai(type,milk="no"):
    print(f"Brewing {type} chai and milk status {milk}")

brew_chai("ginger")

# --------------- Authorization Decorators -------------------
print("\n--------- Authorization decorator ----------\n")

from functools import wraps

def require_admin(func):
    @wraps(func)
    def wrapper(user_role):
        if user_role != "admin":
            print("Access denied!!!!")
            return None
        else:
            return func(user_role)
    return wrapper

@require_admin
def access_tea_inventory(role):
    print("Access granted to tea inventory")

access_tea_inventory("user")
access_tea_inventory("admin")






