import pygame 
import random 
import os

pygame.init()
obrazovka = pygame.display.set_mode((1000,200))
CESTA_K_KODU = os.path.dirname(os.path.abspath(__file__))
slozka_dino = os.path.join(CESTA_K_KODU, "dino_obrazky")

dino_obrazek = pygame.transform.scale(pygame.image.load(os.path.join(slozka_dino, "kocka_bezi.png")).convert_alpha(), (40,40))
dino_obrazek_skrceni = pygame.transform.scale(pygame.image.load(os.path.join(slozka_dino,"kocka_bezi_dole.png")).convert_alpha(), (40,40))
kaktus_obrazek_1 = pygame.transform.scale(pygame.image.load(os.path.join(slozka_dino,"cervena_bavlnka.png")).convert_alpha(), (40,40))
kaktus_obrazek_2 = pygame.transform.scale(pygame.image.load(os.path.join(slozka_dino,"velka_krabice.png")).convert_alpha(), (80,40))
ptak_obrazek = pygame.transform.scale(pygame.image.load(os.path.join(slozka_dino,"letajici_nuz.png")).convert_alpha(), (40,40))

cas = pygame.time.Clock()
pygame.time.set_timer(pygame.USEREVENT, 1000)

y_dino = 150
y_vyska_dino = 40
velocity = 5

skore = 0
skore_text = "0"
font = pygame.font.SysFont("Consolas", 20)

jumpCount = 10
x_kaktus = 1000

isJump = False
run = True
onscreen = True
char = obrazovka.blit(dino_obrazek, (200,y_dino,20, y_vyska_dino))
random_kaktus = random.randint(1,3)
while run:
    pygame.time.delay(30)
    obrazovka.fill ((255,255,255))
    if onscreen:
        char = obrazovka.blit(dino_obrazek, (200,y_dino,20, y_vyska_dino))

    if random_kaktus == 1:
        kaktus_verze_1 = obrazovka.blit(kaktus_obrazek_1, (x_kaktus,150,20,40))
        if pygame.Rect.colliderect(char, kaktus_verze_1):
            skore = 0
    elif random_kaktus == 2:
        kaktus_verze_2 = obrazovka.blit(kaktus_obrazek_2, (x_kaktus,150,20,40))
        if pygame.Rect.colliderect(char, kaktus_verze_2):
            skore = 0
    else:
        ptak = obrazovka.blit(ptak_obrazek, (x_kaktus,100,20,40))
        if pygame.Rect.colliderect(char, ptak):
            skore = 0

    x_kaktus -= 10 + skore*0.1

    if x_kaktus <= 0:
        x_kaktus = 1000
        random_kaktus = random.randint(1,3)

    skore += 0.03
    skore_text = str(int(skore//1))
    obrazovka.blit(font.render(skore_text, True,(0,0,0)), (950,20))
    for action in pygame.event.get():
        if action.type == pygame.QUIT:
            run = False
    
    if not isJump:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]:
            isJump = True
            onscreen = True
        elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
            onscreen = False
            char = obrazovka.blit(dino_obrazek_skrceni, (200, y_dino + 40, 20, y_vyska_dino - 0))  
        else:
            onscreen = True
            y_vyska_dino = 40
            y_dino = 150

    else:
        if jumpCount >= -10:
            y_dino -= (jumpCount * abs(jumpCount)) * 0.3
            jumpCount -= 1
        else:
            jumpCount = 10
            isJump = False
        
    cas.tick(60)
    pygame.display.flip()
pygame.quit()
