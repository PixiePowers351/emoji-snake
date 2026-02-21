import time
import keyboard
import random
import os
from colorama import Fore, Style

grid = []
h = 20
w = 20
for x in range(0,h):
    grid.append([])
    for y in range(0,w):
        grid[x].append(f"{Fore.BLACK}{Style.DIM}⬛{Style.RESET_ALL}")

snakeHeadSprites = ['😀', '😁', '😂', '🤣', '😃', '😄', '😅', '😆', '😉', '😊', '😋', '😎', '😍', '😘', '🥰', '😗', '😙', '🥲', '😚', '🙂', '🤗', '🤩', '🤔', '🤨', '😐', '😑', '😶', '🫥', '🙄', '😏', '😣', '😥', '😮', '🤐', '😯', '😪', '😫', '🥱', '😴', '😌', '😛', '😜', '😝', '🤤', '😒', '😓', '😔', '😕', '🫤', '🙃', '🤑', '😲', '🙁', '😖', '😞', '😟', '😤', '😢', '😭', '😦', '😧', '😨', '😩', '🤯', '😬', '😮', '😰', '😱', '🥵', '😳', '🤪', '🥴', '😠', '😷', '🤒', '🤕', '🥳', '🥺', '🥹', '🤠', '🤥', '🤫', '🤭', '🫢', '🧐', '🤓', '😺', '😸', '😹', '😻', '😼', '😽', '😿', '😾', '🐱', '😇']
foodSprites = ['🍕', '🍔', '🍟', '🌭', '🍿', '🥓', '🥚', '🧇', '🥞', '🧈', '🍞', '🥐', '🥨', '🥯', '🥖', '🧀', '🥗', '🥙', '🥪', '🌮', '🌯', '🥫', '🍖', '🍗', '🍠', '🥟', '🥡', '🍱', '🍘', '🍙', '🍚', '🍜', '🦪', '🍣', '🍤', '🍥', '🥮', '🍢', '🧆', '🥘', '🥘', '🍲', '🍝', '🥣', '🥧', '🍦', '🍧', '🍨', '🍩', '🍪', '🎂', '🍰', '🧁', '🍫', '🍬', '🍭', '🍡', '🧉','🧊', '🥤', '🧋', '🥝', '🥥', '🍇', '🍈', '🍉', '🍊', '🍋', '🍌', '🍍', '🥭', '🍎', '🍏', '🍐', '🍑', '🍒', '🍓', '🫐', '🍅', '🫒', '🍆', '🌽', '🌶', '🫑', '🍄', '🥑', '🥒', '🥬', '🥦', '🥔', '🧄', '🧅', '🥕', '🌰', '🥜', '🫘', ]
cats = ['😺', '😸', '😹', '😻', '😼', '😽', '😿', '😾', '🐱']


while True:
    snakeHead = snakeHeadSprites[random.randint(0,len(snakeHeadSprites))]
    snakeSprite = "🟡"
    snakeDead = "😵"
    for x in cats:
        if x == snakeHead:
            snakeSprite = "🟧"
            snakeDead = "🙀"

    foodSprite = foodSprites[random.randint(0,len(foodSprites))]

    snake = [[random.randint(1,h-2), random.randint(1,w-2)]]
    food = [random.randint(0,h-1), random.randint(0,w-1)]
    if food[0] == snake[0][0] and food[1] == snake[0][1]:
        food = [random.randint(0,h-1), random.randint(0,w-1)]
    direction = random.randint(0,3)

    def gridNew():
        os.system('cls')
        grid = []
        for x in range(0,h):
            grid.append([])
            for y in range(0,w):
                grid[x].append(f"{Fore.BLACK}{Style.DIM}⬛{Style.RESET_ALL}")
        grid[food[0]][food[1]] = foodSprite
        grid[snake[0][0]][snake[0][1]] = snakeHead
        for x in range(1,len(snake)):
            grid[snake[x][0]][snake[x][1]] = snakeSprite

        for x in grid:
            buffer = ""
            for y in x:
                buffer = buffer + y
            print(buffer)      

    previousSnake = []
    gridNew()
    while True:
        if keyboard.is_pressed("down") and direction!= 0:
            direction = 1
        if keyboard.is_pressed("up") and direction!=1:
            direction = 0
        if keyboard.is_pressed("left") and direction!=3:
            direction = 2
        if keyboard.is_pressed("right") and direction!=2:
            direction = 3
            
        buffer = []
        for x in snake:
            buffer.append(x)
        buffer.pop(len(buffer)-1)

        if direction == 0:
            for x in range(0,len(snake)):
                snake[x] = [snake[x][0]-1,snake[x][1]]
        elif direction == 1:
            for x in range(0,len(snake)):
                snake[x] = [snake[x][0]+1,snake[0][1]]
        elif direction == 2:
            for x in range(0,len(snake)):
                snake[x] = [snake[x][0],snake[x][1]-1]
        elif direction == 3:
            for x in range(0,len(snake)):
                snake[x] = [snake[x][0],snake[x][1]+1]

        for x in range(1,len(snake)):
            snake[x] = buffer[x-1]

        if snake[0][0] == h:
            snake[0] = [h-1,snake[0][1]]
            snakeHead = snakeDead
            break
        if snake[0][0] == -1:
            snake[0] = [0,snake[0][1]]
            snakeHead = snakeDead
            break
        if snake[0][1] == w:
            snake[0] = [snake[0][0],w-1]
            snakeHead = snakeDead
            break
        if snake[0][1] == -1:
            snake[0] = [snake[0][0],0]
            snakeHead = snakeDead
            break
        flag = False
        for x in range(1,len(snake)):
            if snake[0][0] == snake[x][0] and snake[0][1] == snake[x][1]:
                if direction == 0:
                    snake[0] = [snake[0][0]+2,snake[0][1]]
                elif direction == 1:
                    snake[0] = [snake[0][0]-2,snake[0][1]]
                elif direction == 2:
                    snake[0] = [snake[0][0],snake[0][1]+2]
                elif direction == 2:
                    snake[0] = [snake[0][0],snake[0][1]-2]
                snakeHead = snakeDead
                flag = True
                break
        if flag == True:
            break
            

        if snake[0][0] == food[0] and snake[0][1] == food[1]:
            if direction == 0:
                snake.append([snake[0][0]+1,snake[0][1]])
            elif direction == 1:
                snake.append([snake[0][0]-1,snake[0][1]])
            elif direction == 2:
                snake.append([snake[x][0],snake[x][1]+1])
            elif direction == 3:
                snake.append([snake[x][0],snake[x][1]-1])
            while food[0] == snake[0][0] and food[1] == snake[0][1]:
                food = [random.randint(0,h-1), random.randint(0,w-1)]
        gridNew()
        time.sleep(0.15)
    gridNew()
    print("Lol")
    input()
    snakeHead =""
    os.system("cls")