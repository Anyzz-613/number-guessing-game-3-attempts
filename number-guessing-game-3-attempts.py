import random
p=str(input("Enter The Player Name"))
print("WELCOME TO NUMBER GUESSING GAME!!",p)
print("INSTRUCTION:")
print("*You will have three chances to guess the correct number*")
print("*Choose your own number range*")
a=int(input("Enter the starting digit of your range:"))
b=int(input("Enter the ending digit of your range:"))
sn=(random.randint(a,b))
for i in range(1,4):
    pn=int(input("enetr the user guess number:"))
    if pn==sn:
        print("CONGRATULATIONS", p ,"YOU GUESSED THE CORRECT NUMBER")
        print("You won in", i, "attempts!")
        break   
    elif pn>sn:
        print("ur guess to high!")
        print("your chance",i,"is done")
    else:
        print("ur guess is to low")
        print("your chance",i,"is done")
else:
    print("game over!!")
    print("the guess number was",sn)

    
    
