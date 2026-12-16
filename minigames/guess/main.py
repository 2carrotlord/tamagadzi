import pygame

class GuessGame:
    sizeX = 256
    sizeY = 256
    def __init__(self, screen):
        self.running = True
        self.screen = screen
    def draw(self):
        self.screen.fill((255,255,255))
        pygame.display.flip()

def main():
    screen = pygame.display.set_mode((GuessGame.sizeX, GuessGame.sizeX))
    guess = GuessGame(screen)
    while guess.running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(0)
        guess.draw()