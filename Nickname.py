import random  
while True:
    name = input("please enter your full name ")
    l = len(name)-1
    sym = random.choice("£$%^&*#@?!")
    print(sym+name[random.randint(0,l)]+name[random.randint(0,l)]+random.choice("£$%^&*#@?!")+name[random.randint(0,l)]+name[random.randint(0,l)]+name[random.randint(0,l)]+name[random.randint(0,l)]+name[random.randint(0,l)]+name[random.randint(0,l)])
    choice = input("Would you like another name?")
    if choice == "yes": 
        continue
    elif choice =="no":
        break 