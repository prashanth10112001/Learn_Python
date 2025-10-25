# ------------------- Exceptional Handling ------------------------
print("\n----------Exceptions -----------\n")

orders = ["masala","ginger"]

# print(orders[2]) # IndexError: list index out of range,keyerror,zerodivisioerror typeerror nameerror

# ------------------- try except ------------------------
print("\n---------- try except -----------\n")

chai_menu = {"masala":30,"ginger":40}

#chai_menu["elaichi"] # gives error

try:
    chai_menu["elaichi"]
except KeyError:
    print("The key that you are trying to access does not exists")


def serve_chai(flavor):
    try:
        print(f"Preparing {flavor} chai...")
        if flavor == "unknown":
            raise ValueError("we dont know that flavor")
    except ValueError as e:
        print("Error: ",e)
    else:
        print(f"{flavor} chai is served")
    finally:
        print("Next customer please")

serve_chai("masala")
serve_chai("unknown") #error gracefully handled


# ------------------- Catching multiple exceptions ------------------------
print("\n---------- Catching multiple exceptions -----------\n")

def process_order(item,quantity):
    try:
        price = {"masala":20}[item]
        cost = price * quantity
        print(f"Tital coiset is {cost}")
    except KeyError:
        print("Sorry that chai is not on menu")
    except TypeError:
        print("Quantity must be in number")

process_order("ginger",2)
# process_order("masala","two")


# ------------------- Custom Error Handling ------------------------
print("\n---------- Custom Error Handling -----------\n")


def brew_chai(flavor):
    if flavor not in ["masala","ginger","lemon"]:
        raise ValueError("Unsupported chai flavor")
    print(f"Brewing {flavor} chai..")

# brew_chai("mint")


# ------------------- Custom Exceptional Handling ------------------------
print("\n---------- Custom Exceptional Handling-----------\n")

class OutOfIngredientsError(Exception):
    pass

def make_chai(milk,sugar):
    if milk == 0 or sugar == 0:
        raise OutOfIngredientsError("Missing out of sugar")
    print("Chai is ready")

# make_chai(200,0)

# ------------------- Mini Project Exceptional Handling ------------------------
print("\n---------- Mini Project Exceptional Handling-----------\n")

class InvalidChaiError(Exception): pass

def bill(flavor,cups):
    menu = {"masala":20,"ginger":40}
    try:
        if flavor not in menu:
            raise InvalidChaiError("that chai not available")
        if not isinstance(cups,int):
            raise TypeError("Number of cups must be integer")
        total = menu[flavor] * cups
        print(f"Your bill for {cups} cups of {flavor} chai: rupees {total}")
    except Exception as e:
        print("Error: ",e)
    finally:
        print("Thank you for choosing")

bill("mint",2)
bill("masala","three")
bill("ginger",3)

# ------------------- File handling with try except and with ------------------------
print("\n----------File handling with try except and with-----------\n")

# file  = open("order.txt","w")
# try:
#     file.write("Masala Chai - 2 cups")
# finally:
#     file.close()

with open("order.txt","a") as file:
    file.write("ginger tea - 4 cups")
