import random 

secret_num = random.randint(1,10)
guess = 0
attempts = 0

while guess != secret_num and attempts < 3:
   
    guess = int( input("Please Enter Guess Num Between 1 to 10 "))
    attempts += 1

    if guess == secret_num:
        print("Success Guessing ")
    elif guess >secret_num :
        print(f"Too High Number ")
    else:
        print(f"Too Low Number ")


            

if guess != secret_num:
    print("Game Over! You used all 3 attempts.")

print(f"The secret number was: {secret_num}")