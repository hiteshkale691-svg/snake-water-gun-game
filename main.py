import random

def game_win(user,computer):
    if user == computer:
        return None

    # Sanke VS Water 
    if user =='s' and  computer == 'w':
        return True
    if user =='w' and computer == 's':
        return False

    # Water vs Gun
    if user =='w' and computer == 'g':
        return True
    if user =='g' and computer =='w':
        return False

    # Gun VS Snake
    if user =='g' and computer =='s':
        return True
    if user =='s' and computer =='g':
        return False
 
rand_no = random.randint(1,3)

print("computer's turn : Snake(s),Water(w),Gun(g)")
if rand_no == 1:
    computer = 's'
elif rand_no == 2:
    computer = 'w'
else:
    computer = 'g'

user = input("Your turn : snake(s),Water(w),Gun(g)").lower()

result = game_win(user,computer) # return true if you win ,false for lose, none for drow
print(f"\nyou chose: {user}")
print(f"\ncomputer chose: {computer}")

if result is None:
    print("IT'S a drow!")
elif(result):
    print("You Win!")
else:
    print(" You Lose!")