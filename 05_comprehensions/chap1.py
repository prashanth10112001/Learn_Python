# ----------list comprehensions -----------------

print("\n--------list comprehensions----------\n")

menu = [
    "chai",
    "iced lemon",
    "iced elaichi",
    "green chai",
    "coco cola"
]

iced_ones = [tea for tea in menu if "iced" in tea]
print(iced_ones)

iced_ones = ["nice" if "iced" in tea else "cook" if "iced" not in menu else "nice" for tea in menu]
print(iced_ones)

# ----------set comprehensions -----------------

print("\n--------set comprehensions----------\n")

fav_chais = [
    "masala chai",
    "green tea",
    "lemon chai",
    "elaichi chai",
    "green tea"
]

unique_chais = {chai for chai in fav_chais }
print(unique_chais)


recipies={
    "masala chai":["ginger","cardmon","clover"],
    "elaichi chai":["milk","cardmon"],
    "spicy chai":["ginger","black pepper","clover"],
}

uni_spices = { spice  for ingredients in recipies.values() for spice in ingredients}
print(uni_spices)

# ----------dictionary comprehensions -----------------

print("\n--------dictionary comprehensions----------\n")

tea_prices = {
    "masala chai":30,
    "green tea":20,
    "lemon tea":10
}

tea_prices_usd = {tea:price/80 for tea,price in tea_prices.items()  }
print(tea_prices_usd)

# ---------- Generator comprehensions () for saving memory -----------------

print("\n-------- Generator  comprehensions----------\n")

daily_sales = [5,9,18,2,3,0,11]

total_cups = (sale for sale in daily_sales if sale>5)
print(total_cups)


total_sum = sum(sale for sale in daily_sales if sale>5)
print(total_sum)


