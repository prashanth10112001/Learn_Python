# ---------------------- Class and Objects ------------------------
print("\n---------- Class and Objects ------------\n")

# everything is an object even the class also is an object

class Chai:
    pass

class Chai_time:
    pass

print(type(Chai))

ginger_tea = Chai() #object created of class chai

print(type(ginger_tea))
print(type(ginger_tea) is Chai)
print(type(ginger_tea) is Chai_time)

# ---------------------- Class and Object Namespaces ------------------------
print("\n---------- Class and Object Namespaces ------------\n")

class Chai:
    origin = "India"

print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)

#creating objs from class Chai

masala = Chai()
print(masala.origin)
print(masala.is_hot)

masala.is_hot = False
print("Class after change in masala chai->",Chai.is_hot)
print("masala class after change in masala chai->",masala.is_hot)

masala.flavor = "Masala"
print(masala.flavor)

# ---------------------- Attribute Shadowing ------------------------
print("\n---------- Attribute Shadowing ------------\n")

class Chai:
    temperature = "hot"
    strength = "strong"

cutting = Chai()
print(cutting.temperature)

cutting.temperature = "mild"
cutting.cup ="small"
print("After chaing the temp of obj cutting->",cutting.temperature)
print("Cup size is->",cutting.cup)
# del cutting.cup
# print("After deleting the obj attribute but there is no fall back->",cutting.cup)
print("After chaing the temp of obj cutting the class->",Chai.temperature)

del cutting.temperature
print("After deleting the obj temp fallbacks to original attribute->",cutting.temperature)

# ---------------------- Self argument ------------------------
print("\n---------- Self argument ------------\n")

class Chaicup:
    size = 150

    def describe(self):
        return f"A Cup size with {self.size}ml"

cup = Chaicup()
print(cup.describe())
# print(Chaicup.describe()) #gives error
print(Chaicup.describe(cup)) 

cup_two = Chaicup()
cup_two.size= 200
print(Chaicup.describe(cup_two)) 
print(cup_two.describe()) 
print(cup.describe()) 



# ---------------------- Constructors and init ------------------------
print("\n---------- Constructors and init ------------\n")

class ChaiOrder:
    
    def __init__(self,type_,size):
        self.type = type_
        self.size = size
        
    def summary(self):
        return f"{self.size}ml of {self.type} chai"

order = ChaiOrder("Masala",200)
print(order.summary())

order_two = ChaiOrder("Ginger",300)
print(order_two.summary())

# ---------------------- Inheritance and Composition ------------------------
print("\n---------- Inheritance and Composition ------------\n")

class BaseChai:
    def __init__(self,type_):
        self.type=type_

    def prepare(self):
        print(f"Preparing {self.type} chai....")

class MasalaChai(BaseChai):
    def add_spices(self):
        print("Addfing cardomon, ginger, cloves")

class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("Regular")

    def serve(self):
        print(f"Serving {self.chai.type} chai in the shop")
        self.chai.prepare()

class FancyChaiShop(ChaiShop):

    chai_cls = MasalaChai

shop = ChaiShop()
fancy = FancyChaiShop()
shop.serve()
fancy.serve()
fancy.chai.add_spices()

        

# ---------------------- 3 ways to access base class ------------------------
print("\n---------- 3 ways to access base class ------------\n")
# := ways
# code duplication
# explicit call
# super()

class Chai:
    def __init__(self,type_,strength):
        self.type= type_
        self.strength = strength
    

# class GingerChai(Chai):
#     def __init__(self, type_, strength,spice_level):
#         self.type=type_
#         self.strength=strength
#         self.spice_level=spice_level

# class GingerChai(Chai):
#     def __init__(self, type_, strength,spice_level):
#         Chai.__init__(self,type_,strength)
#         self.spice_level=spice_level

class GingerChai(Chai):
    def __init__(self, type_, strength,spice_level):
        super().__init__(type_,strength)
        self.spice_level=spice_level


# ---------------------- Method Resolution Order ------------------------
print("\n---------- Method Resolution Order ------------\n")

class A:
    label = "A: Base Class"

class B(A):
    label = "B: Masala Blend"

class C(A):
    label = "C: Herbal blend"

class D(B,C):
    pass

cup = D() #first class will be called in multiple classes
print(cup.label)
print(D.__mro__)


# ---------------------- Static Methods ------------------------
print("\n---------- Static Methods ------------\n")

class ChaiUtils:
    @staticmethod
    def clean_ingredients(text):
        return [item.strip() for item in text.split(",")]

raw = " water , milk , ginger , honey "

# obj = ChaiUtils()
# print(obj.clean_ingredients(raw))

cleaned = ChaiUtils.clean_ingredients(raw)
print(cleaned)


# ---------------------- ClassMethod vs StaticMethod ------------------------
print("\n---------- ClassMethod vs StaticMethod ------------\n")

class ChaiOrder:
    def __init__(self,tea_type,sweetness,size):
        self.tea_type=tea_type
        self.sweetness=sweetness
        self.size=size

    @classmethod
    def from_dict(cls, order_data):
        return cls(
            order_data["tea_type"],
            order_data["sweetness"],
            order_data["size"],
        )

    @classmethod
    def from_string(cls, order_string):
        tea_type,sweetness,size = order_string.split("-")
        return cls(tea_type,sweetness,size)


class ChaiUtils:
    @staticmethod
    def is_valid_size(size):
        return size in ["small","medium","large"]

print(ChaiUtils.is_valid_size("medium"))

order1 = ChaiOrder.from_dict({"tea_type":"Masala","sweetness":"Medium","size":"large"})
order2 = ChaiOrder.from_string("Ginger-Low-Small")
order3 = ChaiOrder("Lemon","High","Large")

print(order1)
print(order1.__dict__)
print(order2.__dict__)
print(order3.__dict__)

        

# ---------------------- Property Generator Getter & Setter ------------------------
print("\n---------- Property Generator Getter & Setter ------------\n")

class TeaLeaf:

    def __init__(self,age):
        self._age=age

    
    @property
    def age(self):
        return self._age + 2

    @age.setter
    def age(self,age):
        if 1<= age <= 5:
            self._age = age
        else:
            raise ValueError("Tea leaf age must be btw 1 and 5 yrs")

leaf = TeaLeaf(2)
print(leaf.age)
leaf.age=3
print(leaf.age)
