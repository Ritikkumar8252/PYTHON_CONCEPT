# ==================================
# OOPS IN PYTHON - COMPLETE NOTES
# ==================================

"""
Author: Ritik Yadav (CSE - Data Science)
Language: Python
Style: Beginner to Advanced (With Hinglish + English Explanation)
"""

# ================================================================
# 1️⃣ CLASS & OBJECT
# ================================================================

"""
CLASS:
- A class is a blueprint or template for creating objects.
- It defines attributes (variables) and methods (functions).

OBJECT:
- An object is an instance of a class.
- It represents real-world entities.

Think: Class = Design, Object = Actual Product
"""

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def show(self):
        print(f"Name: {self.name}, Roll: {self.roll}")

# Create Objects
s1 = Student("Ritik", 101)
s2 = Student("Aarav", 102)

s1.show()
s2.show()


# ================================================================
# 2️⃣ ATTRIBUTES & METHODS
# ================================================================

"""
ATTRIBUTES = Data/Variables defined inside class.
METHODS = Functions defined inside class which operate on data.

Types of Attributes:
1. Instance Attribute - Unique for each object.
2. Class Attribute - Shared by all objects.
"""

class Car:
    wheels = 4  # Class attribute (shared)

    def __init__(self, brand, model):
        self.brand = brand      # Instance attribute
        self.model = model

    def show(self):
        print(f"{self.brand} {self.model} has {Car.wheels} wheels")

c1 = Car("Tata", "Nexon")
c2 = Car("Hyundai", "Creta")

c1.show()
c2.show()


# ================================================================
# 3️⃣ CONSTRUCTOR & DESTRUCTOR
# ================================================================

"""
CONSTRUCTOR (__init__):
- Automatically called when object is created.
- Used to initialize object attributes.

DESTRUCTOR (__del__):
- Automatically called when object is deleted or program ends.
- Used for cleanup (closing files, connections etc.)
"""

class Person:
    def __init__(self, name):
        print("Constructor called")
        self.name = name

    def __del__(self):
        print("Destructor called for", self.name)

p1 = Person("Ritik")
del p1


# ================================================================
# 4️⃣ ENCAPSULATION
# ================================================================

"""
Encapsulation = Binding data (variables) and methods together in one unit (class).

Also helps in Data Hiding:
- Public: Accessible anywhere
- Protected (_var): Accessible in child classes
- Private (__var): Accessible only inside class
"""

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private variable

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
account.deposit(500)
print("Current Balance:", account.get_balance())


# ================================================================
# 5️⃣ INHERITANCE (All Types)
# ================================================================

"""
Inheritance allows a class (child) to acquire properties/methods of another class (parent).

Types of Inheritance:
1. Single Inheritance
2. Multilevel Inheritance
3. Multiple Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance
"""

# 1. Single Inheritance
class Parent:
    def func1(self):
        print("Parent class function")

class Child(Parent):
    def func2(self):
        print("Child class function")

obj = Child()
obj.func1()
obj.func2()

# 2. Multilevel Inheritance
class Grandfather:
    def house(self):
        print("Grandfather's house")

class Father(Grandfather):
    def car(self):
        print("Father's car")

class Son(Father):
    def bike(self):
        print("Son's bike")

obj = Son()
obj.house(); obj.car(); obj.bike()

# 3. Multiple Inheritance
class A:
    def showA(self): print("From A")

class B:
    def showB(self): print("From B")

class C(A, B):
    pass

obj = C()
obj.showA(); obj.showB()

# 4. Hierarchical Inheritance
class Parent:
    def show(self):
        print("Parent Method")

class Child1(Parent):
    pass

class Child2(Parent):
    pass

Child1().show()
Child2().show()


# ================================================================
# 6️⃣ MRO (Method Resolution Order)
# ================================================================

"""
MRO decides the order in which Python looks for a method in multiple inheritance.

You can check it using:
ClassName.mro() or ClassName.__mro__
"""

class A:
    def process(self): print("A")

class B(A):
    def process(self): print("B")

class C(A):
    def process(self): print("C")

class D(B, C):
    pass

d = D()
d.process()
print(D.mro())  # MRO order


# ================================================================
# 7️⃣ POLYMORPHISM
# ================================================================

"""
Polymorphism = One thing, multiple forms.
Example: + works for both numbers and strings.

We use:
1. Method Overriding (runtime polymorphism)
2. Duck Typing (same method name in different classes)
"""

# Method Overriding
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

obj = Dog()
obj.sound()

# Duck Typing Example
class Laptop:
    def execute(self):
        print("Running Python code")

class Mobile:
    def execute(self):
        print("Running Kotlin code")

def coder(device):
    device.execute()

coder(Laptop())
coder(Mobile())


# ================================================================
# 8️⃣ METHOD OVERLOADING & OVERRIDING
# ================================================================

"""
METHOD OVERLOADING:
- Python doesn’t support true overloading.
- We can achieve it using default arguments or *args.

METHOD OVERRIDING:
- Child class redefines a method of parent class.
"""

# Overloading Example
class Math:
    def add(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            return a + b + c
        elif a != None and b != None:
            return a + b
        else:
            return a

print(Math().add(2, 3))
print(Math().add(2, 3, 4))

# Overriding Example
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")

Child().show()


# ================================================================
# 9️⃣ OPERATOR OVERLOADING
# ================================================================

"""
Operator Overloading:
- Redefine the behavior of operators for user-defined objects.
- Done using special (magic) methods like __add__, __sub__, etc.
"""

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

p1 = Point(2, 3)
p2 = Point(4, 5)
print(p1 + p2)


# ================================================================
# 🔟 STATIC METHODS & VARIABLES
# ================================================================

"""
STATIC METHOD:
- Doesn’t use self or class reference.
- Used when method logic is independent of instance or class data.

STATIC VARIABLE (Class Variable):
- Belongs to class, shared by all instances.
"""

class Utility:
    count = 0  # Static variable

    def __init__(self):
        Utility.count += 1

    @staticmethod
    def show_info():
        print("This is a static method - doesn’t need object")

u1 = Utility()
u2 = Utility()
Utility.show_info()
print("Total Objects Created:", Utility.count)


# ================================================================
# 1️⃣1️⃣ AGGREGATION
# ================================================================

"""
Aggregation = HAS-A relationship between classes.

Example:
- Department HAS-A Professor
- Car HAS-A Engine
"""

class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self, engine):
        self.engine = engine  # Car has an Engine

    def drive(self):
        self.engine.start()
        print("Car is running")

eng = Engine()
car = Car(eng)
car.drive()


# ================================================================
# 1️⃣2️⃣ ABSTRACTION
# ================================================================

"""
Abstraction = Hiding internal details and showing only necessary info.
We use abstract classes (from abc module).
"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Bike(Vehicle):
    def start(self):
        print("Bike started with kick")

b = Bike()
b.start()

print("\n✅ All OOPs Concepts Covered Successfully!")
