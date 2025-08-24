import random
num1 =1
num2 =100
ans = random.randint(num1,num2)
guesses = 0
is_running = True
print("python guessing game")
print(f"selet a number between {num1}and{num2}")
while is_running:
    guess = input("enter your guess(press q to quit): ").lower()
    if guess=="q":
        print("game over")
        is_running= False
        
    
