import random 

secret_num = random.randint(1,10)
guess = 0
while guess != secret_num:
   
    int( input("Please Enter Guess Num "))
    guess += 1

    if guess == secret_num:
        print("Success Guessing ")
    else :
        print(f"Please Try Again ")    

print(f"The secret number was: {secret_num}")