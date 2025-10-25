a = True
if a:
    print("kettle bo" \
"iled")
else:
    print("Not boiled")

# a = input("Enter the order here: ").lower()

b = ["samosa","cookies"]
if a in b:
    print("Order taken")
else:
    print("Not available")

# a = input("Enter the size of tea here: ").lower()
b={"small":10,"medium":15,"large":20}
if a in b:
    print(f"The price is {b[a]}")
else:
    print("unknown cup size")

# a = int(input("Enter the temp here: "))
d = True
if d and a>35:
    print("high temperature")
elif d and a<=35:
    print("Temperature is normal")
else:
    print("Device is offline")

# a = int(input("Enter the amount for tea here: "))

print("Delivery free") if a>300 else print("10 rupees delivery fee")

a = input("Enter the seat (sleeper/AC/general/luxury) here: ").lower()

match a:
    case "sleeper":
        print("No AC")
    case "ac":
        print("With AC")
    case "luxury":
        print("With AC and bed")
    case "general":
        print("NO AC No Reservation")
    case _:
        print("invalid seat type")

