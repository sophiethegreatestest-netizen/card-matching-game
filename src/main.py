import pygame
from time import time, sleep
from random import randint

clock = pygame.time.Clock()
size = (500, 500)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Card Matching Game")
pygame.init()

# #IGNORE ALL CODE ABOVE THIS LINE (except line 4)
############################################################################

from deck import *

RED = (175, 0, 0)
BLUE = (20, 30, 190)
GREEN = (60, 150, 30)
PURPLE = (130, 0, 205)
ORANGE = (205, 78, 0)
YELLOW = (255, 225, 20)
WHITE = (255, 255, 255)  # Added: Color needed for button

time_left = 99
cards_left = 12  # ADDED: Initial card count for the game
player_won = False

# Global variables for end screens
wfont = pygame.font.SysFont('Arial', 70)
winsurface = wfont.render("You Win!", True, [255, 255, 255])
losesurface = wfont.render("You Lose", True, [255, 255, 255])

# ADDED: Global font definition for the game counters
TIMER_FONT_SIZE = 25
timer_font = pygame.font.SysFont('Arial', TIMER_FONT_SIZE)

# ADDED: Button and Text Setup Globals
BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
BUTTON_X = (size[0] // 2) - (BUTTON_WIDTH // 2)  # Center horizontally
BUTTON_Y = 430  # Position the button near the bottom
RESTART_RECT = pygame.Rect(BUTTON_X, BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT)

# Font for the button text
bfont = pygame.font.SysFont('Arial', 30)
button_text_surface = bfont.render("RESTART", True, (0, 0, 0))  # Black text

firstcard = None
secondcard = None

#temp code for testing card
#card = Card(0, 100, 100, (200,30,255))
#card2 = Card(2, 200, 200, (255, 255, 255))

cards = shuffle()

def get_card_index(x, y):
    global cards
    for i in range(len(cards)):
        if cards[i].mouse_on(x, y):
            return i
    return -1

def draw_win_screen():
    """Fills the screen and draws the 'You Win!' message."""
    screen.fill(ORANGE)
    screen.blit(winsurface, (120, 200))


def draw_lose_screen():
    """Fills the screen and draws the 'You Lose' message."""
    screen.fill(BLUE)
    screen.blit(losesurface, (110, 200))


def draw_restart_button():
    """Draws the visible, non-functional restart button."""

    # Draw the white rectangle for the button (with a slight border radius for style)
    pygame.draw.rect(screen, WHITE, RESTART_RECT, 0, 8)

    # Calculate text position to center it within the button
    text_x = BUTTON_X + (BUTTON_WIDTH - button_text_surface.get_width()) // 2
    text_y = BUTTON_Y + (BUTTON_HEIGHT - button_text_surface.get_height()) // 2

    # Blit the text onto the button
    screen.blit(button_text_surface, (text_x, text_y))

def check_card_match():
    global cards, firstcard, secondcard
    sleep(2)
    if firstcard.fill == secondcard.fill:
        cards.remove(firstcard)
        cards.remove(secondcard)
    else:
        firstcard.flipped = True
        secondcard.flipped = True
    firstcard = None
    secondcard = None

def events():
    global done, cards_left, time_left, cards, firstcard, secondcard
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.MOUSEBUTTONDOWN:
            mousex = event.pos[0]
            mousey = event.pos[1]
            if mousex >= 150 and mousex <= 350 and mousey >= 430 and mousey <= 480:
                cards_left = 12
                time_left = 99
                cards = shuffle()
                return
            i = get_card_index(mousex, mousey)
            if i != -1:
                cards[i].flipped = False
                if firstcard == None:
                    firstcard = cards[i]
                else:
                    secondcard = cards[i]


        # NOTE: No mouse click logic is implemented here,
        # so the button does not respond to clicks.


def draw_game():
    """Draws the main game screen."""
    screen.fill(GREEN)
    global cards_left, time_left, timer_font, TIMER_FONT_SIZE, cards # Added global references

    # Display time_left visually on the game screen
    time_text = timer_font.render(f"Time Left: {time_left}", True, WHITE)
    screen.blit(time_text, (10, 10))

    # ADDED: Display cards_left visually on the game screen
    cards_text = timer_font.render(f"Cards Left: {cards_left}", True, WHITE)
    # Position it below the time counter (40 font size + 10 padding)
    screen.blit(cards_text, (10, 10 + TIMER_FONT_SIZE + 10))

    # temp code for testing card
    for card in cards:
        card.draw(screen)
# the process function happens 60 times a second
def process():
    global time_left, cards, last_tick

    tick = time()
    if tick >= last_tick + 1:
        last_tick = tick
        time_left = time_left - 1

    if time_left <= 0:
        draw_lose_screen()
    elif len(cards) == 0:
        draw_win_screen()
    else:
        draw_game()

    # ADDED: The button is drawn every frame, making it always visible
    draw_restart_button()


def main():
    global done, last_tick, secondcard

    done = False
    last_tick = time()
    while not done:
        events()

        process()

        pygame.display.flip()
        if secondcard != None:
            check_card_match()
        clock.tick(60)

    pygame.quit()


main()
