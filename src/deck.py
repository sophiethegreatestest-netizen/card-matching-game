import pygame
import random

BORDER = (40, 40, 40)
DETAIL = (0, 0, 0)
FONT = pygame.font.SysFont('Arial', 50)

class Card:

    def __init__(self, value, x, y, fill):
        self.value = value
        self.x = x
        self.y = y
        self.fill = fill
        self.rect = pygame.Rect(self.x, self.y, 60, 80)
        self.text = FONT.render(str(self.value), True, DETAIL)
        self.flipped = True

    def mouse_on(self, x, y):
        if x < self.x or x > self.x + 60 or y < self.y or y > self.y + 80:
            return False
        else:
            return True

    def make_rect(self):
        self.rect = pygame.Rect(self.x, self.y, 60, 80)

    def draw(self, screen):
        if not self.flipped:
            pygame.draw.rect(screen, self.fill, self.rect)
            screen.blit(self.text, (self.x + 17, self.y + 13))
        else:
            pygame.draw.rect(screen, (20, 90, 210) , self.rect)
        pygame.draw.rect(screen, BORDER, self.rect, 5)


    def __repr__(self):
        return str(self.value)

def shuffle():
    cards = [
        Card(1, 50, 125, (200, 100, 180)),
        Card(1, 280, 285, (200, 100, 180)),
        Card(2, 165, 125, (20, 250, 205)),
        Card(2, 215, 285, (20, 250, 205)),
        Card(3, 280, 125, (120, 40, 60)),
        Card(3, 50, 325, (120, 40, 60)),
        Card(4, 395, 125, (90, 120, 255)),
        Card(4, 100, 385, (90, 120, 255)),
        Card(5, 50, 225, (100, 190, 90)),
        Card(5, 215, 385, (100, 190, 90)),
        Card(6, 330, 185, (200, 210, 70)),
        Card(6, 330, 385, (200, 210, 70)),
    ]
    order = []
    x = 50
    y = 125
    while len(cards) > 0:
        rand = random.randint(0, len(cards) - 1)
        choice = cards[rand]
        order.append(choice)
        cards.pop(rand)

        choice.x = x
        choice.y = y
        choice.make_rect()
        x = x + 115
        if x > 395:
            x = 50
            y = y + 100


    return order