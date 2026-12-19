#knihovny
import pygame 
import os
import sys
import random
import importlib.util
from platformdirs import user_data_dir
import io

defaultXSize = 300
defaultYSize = 420
lastMinigameReturnValue = None

#obrazovka
pygame.init()
obrazovka = pygame.display.set_mode((defaultXSize, defaultYSize))

#Čas hry
cas = pygame.time.Clock()
pygame.time.set_timer(pygame.USEREVENT, 1000) #rychlost hry
play_time = 0

#Fonty
font = pygame.font.SysFont("Consolas", 20)
font_button = pygame.font.SysFont("Consolas", 30)
font_reakce = pygame.font.SysFont("Consolas", 15)

#Načítání obrázků 
CESTA_K_KODU = os.path.dirname(os.path.abspath(__file__))
Slozka_s_obrazky_staty = os.path.join(CESTA_K_KODU, "obrazky_staty")
Slozka_s_obrazky_mazlicek = os.path.join(CESTA_K_KODU, "obrazky_mazliček")

#zvuky v1
pygame.mixer.init()

#Načítání obrázků pro jídlo 
scale_img = (35,40)
hunger_stav_1 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "hunger1.png")).convert_alpha(), scale_img)
hunger_stav_2 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "hunger2.png")).convert_alpha(), scale_img)
hunger_stav_3 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "hunger3.png")).convert_alpha(), scale_img)
hunger_stav_4 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "hunger4.png")).convert_alpha(), scale_img)
hunger_stav_5 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "hunger5.png")).convert_alpha(), scale_img)
hunger_stav = [hunger_stav_5, hunger_stav_4, hunger_stav_3, hunger_stav_2, hunger_stav_1]

#Načítání obrázků pro vodu
voda_stav_1 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "water1.png")).convert_alpha(), scale_img)
voda_stav_2 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "water2.png")).convert_alpha(), scale_img)
voda_stav_3 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "water3.png")).convert_alpha(), scale_img)
voda_stav_4 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "water4.png")).convert_alpha(), scale_img)
voda_stav_5 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "water5.png")).convert_alpha(), scale_img)
voda_stav = [voda_stav_5, voda_stav_4, voda_stav_3, voda_stav_2, voda_stav_1]

#Načítání obrázků pro odpadky
odpad_stav_1 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "dirt1.png")).convert_alpha(), scale_img)
odpad_stav_2 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "dirt2.png")).convert_alpha(), scale_img)
odpad_stav_3 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "dirt3.png")).convert_alpha(), scale_img)
odpad_stav_4 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "dirt4.png")).convert_alpha(), scale_img)
odpad_stav_5 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "dirt5.png")).convert_alpha(), scale_img)
spina_stav = [odpad_stav_1, odpad_stav_2, odpad_stav_3, odpad_stav_4, odpad_stav_5]

#Načítání obrázků pro zábavu 
zabava_stav_1 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "happy1.png")).convert_alpha(), scale_img)
zabava_stav_2 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "happy2.png")).convert_alpha(), scale_img)
zabava_stav_3 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "happy3.png")).convert_alpha(), scale_img)
zabava_stav_4 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "happy4.png")).convert_alpha(), scale_img)
zabava_stav_5 = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "happy5.png")).convert_alpha(), scale_img)
zabava_stav = [zabava_stav_5, zabava_stav_4, zabava_stav_3, zabava_stav_2, zabava_stav_1]

#Načítání obrázků pro bobek
bobek_obrazek = pygame.transform.scale(pygame.image.load(os.path.join(Slozka_s_obrazky_staty, "bobek.png")).convert_alpha(), (20,20))

#Odpovědi mazlíčka po interakci 
interakce = ""
reakce = ["ahoj :3", "error 404", "meow meow", "kňááá", "HUH?", "mám hlad"]

#mnoukani
mnoukani = ["./zvuky/mnau1.mp3", "./zvuky/mnau2.mp3", "./zvuky/mnau3.mp3", "./zvuky/mnau4.mp3", "./zvuky/mnau5.mp3"]
pocet_interakci = 0

#Staty mazlíčka 
counter_hlad = 100
text_hlad_cislo = "100"
hlad_text = font.render("jídlo", True, (0,0,0))

counter_voda = 100
text_voda_cislo = "100"
voda_text = font.render("voda", True, (0,0,0))

counter_spina = 0
text_spina_cislo = "0"
spina_text = font.render("špína", True, (0,0,0))

counter_zabava = 100
text_zabava_cislo = "100"
zabava_text = font.render("zábava", True, (0,0,0))

#Deathscreen 
death = ""

#Přidání odpadků
odpadky = []
def pridat_odpad(pocet = 3):
    global novy_odpad
    for odp in range (pocet):
        x = random.choice([random.randint(0, 70), random.randint(200, 250)])
        y = random.randint(130,250)
        bobek = bobek_obrazek.get_rect(topleft = (x,y))
        odpadky.append((bobek_obrazek, bobek))

def save_state() -> None:
    """
    Saves food, water, dirt and happiness counters to file
    """
    global counter_zabava, counter_hlad, counter_spina, counter_voda
    path = os.path.join(user_data_dir("Tamogatchi", ensure_exists=True), "save")
    save_file = io.open(path, "wb")
    save_file.write(bytes([0x1, counter_hlad, counter_hlad, counter_spina, counter_zabava]))
    save_file.close()
def load_state() -> None:
    """
    Loads saved counters
    """
    global counter_zabava, counter_spina, counter_voda, counter_hlad
    path = os.path.join(user_data_dir("Tamogatchi", ensure_exists=True), "save")
    if not os.path.exists(path): return
    save_file = io.open(path, "rb")
    buffer = save_file.read()
    save_file.close()
    try:
        if buffer[0] < 1: return
        counter_hlad = int(buffer[0x1])
        counter_voda = int(buffer[0x2])
        counter_spina = int(buffer[0x3])
        counter_zabava = int(buffer[0x4])
        if buffer[0] < 2: return
        
        if buffer[0] < 3: return
        # raise NotImplemented("Unexpected save file version")
        return # Silent fail
    except IndexError:
        # raise Exception("Save file corrupted")
        return

#Interakce s mazlíčkem 
interakce_list = []
def interakce_kocka():
    global pocet_interakci
    pocet_interakci += 1
    interakce = random.choice(reakce)
    x_reakce = random.choice([random.randint(0, 60), random.randint(200, 220)])
    y_reakce = random.randint(130,250)
    odpoved_kocky = font_reakce.render(interakce, True,(0,0,0))
    interakce_list.append((odpoved_kocky, (x_reakce, y_reakce)))
    if pocet_interakci > 1:
        pygame.mixer.music.unload()
    mnouk = random.choice(mnoukani)
    pygame.mixer.music.load(mnouk)
    pygame.mixer.music.play()

#Animace mazlíčka
class mazlicek(pygame.sprite.Sprite):
    def __init__(self, obrazky):
        super().__init__()
    
        obrazek_mazlicek = os.path.join(Slozka_s_obrazky_mazlicek, obrazky)
        cely_obrazek = pygame.image.load(obrazek_mazlicek).convert_alpha()
        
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

#Přidání obrázků mazlíčka 
vsichni_spritove = pygame.sprite.Group()
kocka = mazlicek("kocka.png")
vsichni_spritove.add(kocka)

#Specifika Tlačítka 
tlacitka_list = []
class Button():
    def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, cooldown = 0):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclickFunction = onclickFunction
        self.cooldown = cooldown
        self.lastClickTime = 0
        self.alreadyPressed = False
        self.aktivni = True

        self.fillColors = {
            'normal': "#ffffff",
            'hover': '#666666',
            'pressed': '#333333',
            'cooldown': "#fd0303"
        }
        
        self.buttonSurface = pygame.Surface((self.width, self.height))
        self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.buttonText = buttonText
        tlacitka_list.append(self)

    #Animace tlačítka 
    def process(self):
        if self.aktivni:
            mousePos = pygame.mouse.get_pos()
            currentTime = pygame.time.get_ticks()
            isOnCooldown = (currentTime - self.lastClickTime) < self.cooldown
            if isOnCooldown:
                self.buttonSurface.fill(self.fillColors['cooldown'])
            else:
                self.buttonSurface.fill(self.fillColors['normal'])
                if self.buttonRect.collidepoint(mousePos):
                    self.buttonSurface.fill(self.fillColors['hover'])
                    if pygame.mouse.get_pressed(num_buttons=3)[0]:
                        self.buttonSurface.fill(self.fillColors['pressed'])
                        if not self.alreadyPressed:
                            if self.onclickFunction:
                                self.onclickFunction()
                            self.alreadyPressed = True
                            self.lastClickTime = currentTime
                        else:
                            self.alreadyPressed = False
                    else:
                        self.alreadyPressed = False

            self.buttonSurf = font_button.render(self.buttonText, True, (20,20,20))
            self.buttonSurface.blit(self.buttonSurf, [
                self.buttonRect.width/2 - self.buttonSurf.get_rect().width/2,
                self.buttonRect.height/2 - self.buttonSurf.get_rect().height/2
            ])
            obrazovka.blit(self.buttonSurface, self.buttonRect)

#Přidání jidla
def jidlo():
    global counter_hlad
    counter_hlad += 10
    pridat_odpad()

#Přidání vody 
def voda():
    global counter_voda
    counter_voda += 10

#Uklizení 
def uklidit():
    global counter_spina 
    if counter_spina > 30 and counter_spina < 100:
        counter_spina -= 30
    elif counter_spina <= 30:
        counter_spina = 0
            
#Přepnutí na minihry
Minihry = False
def play_minigame() -> None:
    """
    Opens minigame menu
    """
    global lastMinigameReturnValue, counter_zabava, obrazovka
    save_state()
    minigame_menu_module_spec = importlib.util.spec_from_file_location("minigame_menu", os.path.join(CESTA_K_KODU, "minigame_menu.py"))
    minigame_menu_module = importlib.util.module_from_spec(minigame_menu_module_spec)
    minigame_menu_module_spec.loader.exec_module(minigame_menu_module)
    lastMinigameReturnValue = minigame_menu_module.main(rootdir=CESTA_K_KODU)
    if lastMinigameReturnValue == True:
        if counter_zabava < 80: counter_zabava += 20
        else: counter_zabava = 100
    obrazovka = pygame.display.set_mode((defaultXSize, defaultYSize))


# def stop():
#     global popnuty_tlacitko_minihry
#     global Minihry
#     Minihry = not Minihry
#     hlad_tlacitko.aktivni = not hlad_tlacitko.aktivni
#     voda_tlacitko.aktivni = not voda_tlacitko.aktivni
#     uklidit_tlacitko.aktivni = not uklidit_tlacitko.aktivni
#     if Minihry:
#         obrazovka = pygame.display.set_mode((500,500))
#         popnuty_tlacitko_minihry = tlacitka_list.pop()
#         minihry_tlacitko = Button(200, 450, 120, 30, "MINIHRY", stop, cooldown = 1000)
#     else:
#         obrazovka = pygame.display.set_mode((300,420))
#         tlacitka_list.append(popnuty_tlacitko_minihry)

#Přidání zábavy
def zabava():
    global counter_zabava
    if counter_zabava < 99:
        counter_zabava += 2


#Tlačítka pro interakci se staty mazlíčka 
hlad_tlacitko = Button(55, 80, 80, 30, "Hlad", jidlo, cooldown = 1000)
voda_tlacitko = Button(160, 80, 80, 30, "Voda", voda, cooldown = 1000)
uklidit_tlacitko = Button(30, 285, 120, 30, "Uklidit", uklidit, cooldown = 1000)

#Tlačítko pro přepnutí na minihry
minihry_tlacitko = Button(160, 285, 120, 30, "MINIHRY", play_minigame, cooldown = 1000)


run = True
load_state()
while run:
    obrazovka.fill ((255,255,255))
    for action in pygame.event.get():
        if action.type == pygame.QUIT:
            run = False

    #Obrazovka s mazlíčkem 
        elif not Minihry:
            if action.type == pygame.USEREVENT:
                if random.randint(1,50) == 1:
                    pridat_odpad()
                
                counter_hlad -=1
                text_hlad_cislo = str(counter_hlad)
                if counter_hlad <= 0:
                    text_hlad_cislo = "umřel"
                    run = False
                    death = "vyhladověl"
                if counter_hlad > 100:
                    text_hlad_cislo = "překrmen"
                    run = False
                    death = "překrmen"
                
                counter_voda -=1
                text_voda_cislo = str(counter_voda)
                if counter_voda <= 0:
                    text_voda_cislo = "umřel"
                    run = False
                    death = "dehydratace"
                if counter_voda > 100:
                    text_voda_cislo = "prasknul"
                    run = False
                    death = "prasknul"

                counter_spina += 1
                if counter_spina > 100:
                    run = False
                    death = "zardousen špínou"

                counter_zabava -= 1
                text_zabava_cislo = str(counter_zabava)
                if counter_zabava < 0:
                    run = False
                    death = "unuděn k smrti"

            #Interakce s bobkem
                text_spina_cislo = str(counter_spina)
            elif action.type == pygame.MOUSEBUTTONDOWN:
                if action.button == 1:
                    kliknuti_odpad = False
                    for odpad, odpad_rect in odpadky[::-1]:
                        if odpad_rect.collidepoint(action.pos):
                            counter_spina += 10                  
                            odpadky.remove((odpad, odpad_rect))
                            break

                #Interakce s mazlíčkem 
                if not kliknuti_odpad:
                        for sprite in vsichni_spritove.sprites()[:: -1]:
                            if sprite.rect.collidepoint(action.pos):
                                zabava()
                                interakce_kocka()
                                break
#limit bobků na obrazovce 
    if len(odpadky) > 10:
        print ("moc odpadků")
        run = False
        death = "zadušen odpadem"

    if not Minihry:
        play_time += 1
    #Reakce mazlíčka po kliknutí 
        for odpoved_kocky, pos in interakce_list:
            obrazovka.blit(odpoved_kocky, pos) 
            if len(interakce_list) > 1:
                interakce_list.pop(0)
  
    #Tvoření bobků na obrazovce 
        for odpad, odpad_rect in odpadky:
            obrazovka.blit(odpad, odpad_rect)
        
    #Tvoření animace mazlíčka 
        vsichni_spritove.update()
        vsichni_spritove.draw(obrazovka)

    #Měnění obrázků dle množství statu
        #hlad
        index_hlad = min(counter_hlad // 20, 4)
        obrazovka.blit(hunger_stav[index_hlad], (80,0))

        #žízeň
        index_voda = min(counter_voda // 20, 4)
        obrazovka.blit(voda_stav[index_voda], (180,0))

        #špína
        index_spina = min(counter_spina // 20, 4)
        obrazovka.blit(spina_stav[index_spina], (72, 355))

        #zábava
        index_zabava = min(counter_zabava // 20, 4)
        obrazovka.blit(zabava_stav[index_zabava], (180, 355))

    #text čísla pro jídlo, vodu, špínu, zábavu
        obrazovka.blit(font.render(text_hlad_cislo, True,(0,0,0)), (85,60))
        obrazovka.blit(font.render(text_voda_cislo, True,(0,0,0)), (185,60))
        obrazovka.blit(font.render(text_spina_cislo, True,(0,0,0)), (80,315))
        obrazovka.blit(font.render(text_zabava_cislo, True,(0,0,0)), (190,315))
        
    #text jídla, vody, špíny, zábavy
        obrazovka.blit(hlad_text, (75,40))
        obrazovka.blit(voda_text, (175,40))
        obrazovka.blit(spina_text,(62,335))
        obrazovka.blit(zabava_text,(175,335))

    # if Minihry:
    #     obrazovka.fill((255,255,255))

    #Aktivace tlačítka 
    for tlacitka in tlacitka_list:
        tlacitka.process()
        
#Obecné nastavení hry
    pygame.display.flip()
    cas.tick(60)
    pygame.display.set_caption(f"Tamogatchi | FPS: {int(cas.get_fps())}")

#Deathscreen
if death != "":
    obrazovka.fill((255,20,20))
    obrazovka.blit(font.render("MAZLÍK UMŘEL", True,(0,0,0)), (80,50))
    obrazovka.blit(font.render(f"Důvod: {death}", True,(0,0,0)), (15,80))
    pygame.display.flip() 
    pygame.time.wait(3000)
    pygame.mixer.music.pause()

save_state()
pygame.quit()
sys.exit() 
