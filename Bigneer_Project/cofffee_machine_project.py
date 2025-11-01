water = 1000
milk = 500
coffee = 200
money = 0

def latte(price):
    global milk, water, coffee, money
    water -= 200
    milk -= 150
    coffee -= 24
    money += price
    return milk, water, coffee, money

def espresso(price):
    global milk, water, coffee, money
    water -= 50   
    coffee -= 18
    milk -= 0
    money += price
    return milk, water, coffee, money

def cappuccino(price):
    global milk, water, coffee, money
    water -= 250
    milk -= 100
    coffee -= 24
    money += price
    return milk, water, coffee, money

def report():
    print(f"water:{water}ml, milk:{milk}ml, coffee:{coffee}g, money:₹{money}")   
    

def off():
    print("Turning off machine. Goodbye!")
    exit()

def price_Tag(price):
    flag = True
    while flag:
        try:
            bill = int(input(f"PLEASE Pay the Bill of Coffee (latte: 20 , espresso: 30 ,cappuccino: 40) : "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if bill < price:
            print("please pay FULL AMOUNT")
            continue

        elif bill > price:
            return_amount = bill-price
            print(f"you pay extra amount that is {return_amount}, which will be returned to your account.")
            flag = False
            return price
        else:
            print("Thank's You pay the Bill")
            flag = False
            return price
print("\nWELCOME FOR COFFEE DATE\n")
while water != 0:   
    print("\n--- MENU ---")
    print("1. Latte - ₹20")
    print("2. Espresso - ₹30")
    print("3. Cappuccino - ₹40")
    print("Type 'report' to view machine status.")
    print("Type 'off' to stop the machine.\n")
    user_choice = input("What You Want To Prefer (latte/ espresso/ cappuccino) : ").strip().lower()

    if user_choice == "latte":
        if milk >= 150 and water >=200 and coffee >= 24:
            price = 20 
            if price_Tag(price):          
                latte(price)
            
        else:
            print("NOT SUFFICENT AMOUNT PRESENT!'latte'\n")
    elif user_choice == "espresso":
        if  water>=50 and coffee>= 18:
            price = 30
            if price_Tag(price):
                espresso(price)
        else:
            print("NOT SUFFICENT AMOUNT PRESENT!'espress'\n")   
            
    elif user_choice == "cappuccino":
        if milk>= 100 and water>=250 and coffee>= 24:
            price = 40
            if price_Tag(price):
                cappuccino(price)
        else:
            print(f"NOT SUFFICENT AMOUNT PRESENT! ,cappuccino'\n")  
    elif user_choice == "report":
        report()
    elif user_choice == "off":
        off()  
    else:
        print(" please enter valid choice")



