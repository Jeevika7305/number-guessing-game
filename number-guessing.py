import random

number=random.randint(1,100)
while True:
    try:
        choice=int(input("enter a number between 1 to 100: "))
        if choice<number:
            print("too low")
        elif choice>number:
            print("too high")
        else:
            print(f'Well Done!')
            break
    except ValueError:
        print("please enter a valid number")

  
