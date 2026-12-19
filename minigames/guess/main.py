import pygame, os, random, threading
from time import sleep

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
        self.awaiting_input = False
        self.input_buffer = ""
        self.font = pygame.font.SysFont("Consolas", 30)
        self.pet = mazlicek(os.path.join(self.rootdir, "obrazky_mazliček", "kocka.png"))
        self.pet.update()
        self.petY = self.sizeY - self.pet.image.get_height()
        self.path = os.path.dirname(__file__)
        self.speech_bubble = pygame.image.load(os.path.join(self.path, "resource", "speech_bubble.png"))
        self.target = random.randint(1, 100)
        self.speech = "Hádej"
    def timeout(self, time, exit=False):
        self.input_buffer = ""
        sleep(time)
        if exit: self.running = False
        self.awaiting_input = True
        self.speech = "Hádej"
    def make_guess(self):
        guess = int(self.input_buffer)
        if guess == self.target:
            self.speech = "Výhra"
            self.draw()
            threading.Thread(target=self.timeout, args=[3, True]).start()
        elif guess > self.target: self.speech = "Nižší"
        else: self.speech = "Vyšší"
        self.draw()
        threading.Thread(target=self.timeout, args=[1.4]).start()
    def input_handler(self, key, keycode):
        if self.awaiting_input:
            match keycode:
                case 8:
                    self.input_buffer = self.input_buffer[:-1]
                    return
                case 13:
                    if self.input_buffer == "": return
                    self.awaiting_input = False
                    self.make_guess()
                case _:
                    if key in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9") and len(self.input_buffer) < 3:
                        self.input_buffer += key
        
    def input_box(self):
        self.screen.fill((0,0,0), (43, 98, 168, 62))
        self.screen.fill((255,255,255), (44, 99, 166, 60))
        xs,ys=self.font.size(self.input_buffer)
        self.screen.blit(self.font.render(self.input_buffer, True, (0,0,0)), (127-(xs>>1), 129-(ys>>1)))
    def draw(self):
        self.screen.fill((255,255,255))
        self.pet.update()
        self.screen.blit(self.pet.image, (0,self.petY))
        self.screen.blit(self.speech_bubble, (70, 20))
        self.screen.blit(self.font.render(self.speech, False, (0,0,0)), (102, 50))
        if self.awaiting_input: self.input_box()
        pygame.display.flip()

def main(**kwargs):
    screen = pygame.display.set_mode((GuessGame.sizeX, GuessGame.sizeX))
    guess = GuessGame(screen, kwargs["rootdir"])
    clock = pygame.time.Clock()
    guess.draw()
    threading.Thread(target=guess.timeout, args=[1.2]).start()
    while guess.running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(0)
            if event.type == pygame.KEYUP:
                # Backspace event.key = 8, enter 13
                guess.input_handler(event.unicode, event.key)
        clock.tick(60)
        guess.draw()
    return True
