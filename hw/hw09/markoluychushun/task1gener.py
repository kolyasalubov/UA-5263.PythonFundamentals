import pygame
from random import randint

pygame.init()

screen = pygame.display.set_mode((700, 400))
pygame.display.set_caption("Guess the Number")

BLACK = (25, 30, 45)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

font = pygame.font.SysFont("arial", 28)
small_font = pygame.font.SysFont("arial", 22)

secret_number = randint(1, 100)

attempts = 0
user_input = ""
message = "Enter a number from 1 to 100"
game_over = False

running = True
clock = pygame.time.Clock()

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_RETURN:

                if not user_input:
                    message = "Type a number first!"

                else:
                    guess = int(user_input)
                    user_input = ""

                    if 1 <= guess <= 100:
                        attempts += 1

                        if guess == secret_number:
                            message = "Congratulations! You won!"
                            game_over = True
                            print(message)

                        elif attempts == 10:
                            message = f"Game over! Number was {secret_number}"
                            game_over = True
                            print(message)

                        elif guess < secret_number:
                            message = "Secret number is GREATER!"

                        else:
                            message = "Secret number is SMALLER!"

                    else:
                        message = "Enter a number from 1 to 100!"

            elif event.key == pygame.K_BACKSPACE:
                user_input = user_input[:-1]

            elif event.unicode in "0123456789":
                if len(user_input) < 3:
                    user_input += event.unicode

    screen.fill(BLACK)

    title = font.render("Guess the Number", True, WHITE)
    number = font.render(user_input or "?", True, YELLOW)
    hint = small_font.render(message, True, WHITE)
    counter = small_font.render(f"Attempts: {attempts}/10", True, WHITE)

    pygame.draw.rect(screen, WHITE, (250, 115, 200, 55), 2)

    screen.blit(title, (220, 40))
    screen.blit(number, (275, 125))
    screen.blit(hint, (100, 220))
    screen.blit(counter, (275, 290))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
