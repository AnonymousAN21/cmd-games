import os
import random
import time
import msvcrt  # library for baca keyboard input

# dpe luas game
LEBAR = 30
TINGGI = 15

# setup awal nya untuk ularnya
SNAKE = [(5, 5), (4, 5), (3, 5)]  # mulai dpe snake body
DIRECTION = "RIGHT"
FOOD = (10, 5)

#for clear dpe screen per frame
def clear_screen():
    os.system("cls")

def draw():
    clear_screen()

    # gambar border di atas tambah 2 for dpe sudut
    print("#" * (LEBAR + 2))

    # Setup gambar awal
    for y in range(TINGGI):
        row = "#"
        for x in range(LEBAR):
            if (x, y) == FOOD:
                row += "*"
            elif (x, y) in SNAKE:
                row += "@"
            else:
                row += " "
        row += "#"
        print(row)

    # Draw bottom border
    print("#" * (LEBAR + 2))
    print("Score:", len(SNAKE) - 3)

def move_snake():
    global SNAKE, FOOD, running

    head_x, head_y = SNAKE[0]

    if DIRECTION == "RIGHT":
        head_x += 1
    elif DIRECTION == "LEFT":
        head_x -= 1
    elif DIRECTION == "UP":
        head_y -= 1
    elif DIRECTION == "DOWN":
        head_y += 1

    # Check wall collision
    if head_x < 0 or head_x >= LEBAR or head_y < 0 or head_y >= LEBAR:
        running = False
        return

    new_head = (head_x, head_y)

    # Check self-collision
    if new_head in SNAKE:
        running = False
        return

    SNAKE.insert(0, new_head)

    # Check food collision
    if new_head == FOOD:
        FOOD = (random.randint(0, LEBAR - 1), random.randint(0, TINGGI - 1))
    else:
        SNAKE.pop()  # hapus ekor normal

def get_input():
    global DIRECTION
    if msvcrt.kbhit():
        key = msvcrt.getch().lower()
        if key == b'w' and DIRECTION != "DOWN":
            DIRECTION = "UP"
        elif key == b's' and DIRECTION != "UP":
            DIRECTION = "DOWN"
        elif key == b'a' and DIRECTION != "RIGHT":
            DIRECTION = "LEFT"
        elif key == b'd' and DIRECTION != "LEFT":
            DIRECTION = "RIGHT"


# Running dpe game pake while loop
running = True
while running:
    draw()
    get_input()
    move_snake()
    time.sleep(0.12)

print("Game Over!")
print("Final Score:", len(SNAKE) - 3)
