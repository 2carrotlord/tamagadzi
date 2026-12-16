import pygame, os, enum

class mazlicek(pygame.sprite.Sprite):
    def __init__(self, spritesheet_path):
        super().__init__()

        cely_obrazek = pygame.image.load(spritesheet_path).convert_alpha()
        
        sirka_obrazku = cely_obrazek.get_width()
        vyska_obrazku = cely_obrazek.get_height()
        
        pocet_snimku = 10
        self.sirka_snimku = sirka_obrazku // pocet_snimku
        self.vyska_snimku = vyska_obrazku
        
        self.snimky = []
        for i in range(pocet_snimku):
            x_pozice = i * self.sirka_snimku
            
            oblast = pygame.Rect(x_pozice, 0, self.sirka_snimku, self.vyska_snimku)
            snimek = cely_obrazek.subsurface(oblast)
            snimek = pygame.transform.scale(snimek, (self.sirka_snimku * 5, self.vyska_snimku * 5))
            self.snimky.append(snimek)
            
        self.aktualni_snimek = 0
        self.image = self.snimky[self.aktualni_snimek]
        self.rect = self.image.get_rect(center=(165, 190))
        self.rychlost_animace = 0.15
        
    def update(self):
        self.aktualni_snimek += self.rychlost_animace
        if self.aktualni_snimek >= len(self.snimky):
            self.aktualni_snimek = 0
        self.image = self.snimky[int(self.aktualni_snimek)]

class GuessGame:
    sizeX = 256
    sizeY = 256
    def __init__(self, screen, rootdir):
        self.running = True
        self.screen = screen
        self.rootdir = rootdir
        self.font = pygame.font.SysFont("Consolas", 30)
        self.pet = mazlicek(os.path.join(self.rootdir, "obrazky_mazliček", "kocka.png"))
        self.pet.update()
        self.petY = self.sizeY - self.pet.image.get_height()
        self.path = os.path.dirname(__file__)
        self.speech_bubble = pygame.image.load(os.path.join(self.path, "resource", "speech_bubble.png"))
    def get_text(self):
        return "Hádej"
    def draw(self):
        self.screen.fill((255,255,255))
        self.pet.update()
        self.screen.blit(self.pet.image, (0,self.petY))
        self.screen.blit(self.speech_bubble, (70, 20))
        self.screen.blit(self.font.render(self.get_text(), False, (0,0,0)), (102, 50))
        pygame.display.flip()

def main(rootdir):
    screen = pygame.display.set_mode((GuessGame.sizeX, GuessGame.sizeX))
    guess = GuessGame(screen, rootdir)
    clock = pygame.time.Clock()
    while guess.running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(0)
        guess.draw()
        clock.tick(60)