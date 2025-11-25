import random as rdm
import os
def draw_game(chance):
    '''
        @params chance = was the chance that user have
    '''
    print("====( Guess a Number Games! )====")
    print("Guess Number Between(1 - 100)")
    print(f"Chance: {chance} left")
    try:
        answer = int(input("Your Guess : "))
    except:
        answer = "Wrong Input"
    clear_screen()
    return answer


def clear_screen():
    os.system("cls")

def games_logic(answer):
    '''
        @params answer = was the user input
    '''
    global chance
    global game_start

    if chance <= 0:
        game_start = False
        print(CORRECT_ANSWER)
        return "GAME OVER"
    
    if answer == "Wrong Input":
        chance -= 1
        return "Wrong Input"
    if(answer < CORRECT_ANSWER):
        chance -= 1
        return "Hint: To Small"
    elif(answer > CORRECT_ANSWER):
        chance -= 1
        return "Hint: To Big"
    elif(answer == CORRECT_ANSWER):
        game_start = False
        return "YOU WIN!!"
    else:
        chance -= 1
        return "Please Answer Correctly!"

try:
    chance = input("Game Mode (Easy/Medium/Hard): ")
    if chance.lower() == "easy":
        chance = 8
    elif chance.lower() == "medium":
        chance = 5
    else:
        chance = 3
except:
    chance = 3

game_start = False
if(chance > 0):
    game_start = True

CORRECT_ANSWER = rdm.randint(1, 100)
while(game_start):
    
    print(games_logic(draw_game(chance)))

