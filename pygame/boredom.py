import sys
 
import pygame
from pygame.locals import *
import math
 
pygame.init()


fps = 60
fpsClock = pygame.time.Clock()

width, height = 640, 480
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("boredomquest.......... 3!")
pygame.mixer.init()
pygame.mixer.set_soundfont("midi.sf2")

girlnormal = pygame.image.load("png/girl0001.png")

rooms = [
  {
    "name": "your room",
    "bg": pygame.image.load("png/room.png"),
    "buttons": [
      "go to living room",
      "pet cat",
      "play game",
      "sleep"
    ],
    "goto": [
      1,0,0,0
    ],
    "textboxes":[
      "you go to the living room",
      "you pet the cat",
      "you play a pointless game about doing\n nothing",
      "awawa"
    ],
    "time":[
        [0,20],
        [3,0],
        [0,1],
        [0,0]
    ],
    "spr":[
        pygame.image.load("png/girl0001.png"),
        pygame.image.load("png/girl0003.png"),
        pygame.image.load("png/girl0006.png"),
        pygame.image.load("png/girl0001.png"),
    ]
  },
  {
      "name": "living room",
      "bg": pygame.image.load("png/living.png"),
      "buttons": [
        "go to your room",
        "go to kitchen",
        "scream",
        "go outside"
      ],
      "goto": [
        0,1,1,1
      ],
      "textboxes":[
        "you go to your room",
        "you go to the kitchen",
        "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\nAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
        "you go outside"
      ],
      "time":[
          [0,20],
          [0,20],
          [10,0],
          [0,20]
      ],
      "spr":[
          pygame.image.load("png/girl0001.png"),
          pygame.image.load("png/girl0001.png"),
          pygame.image.load("png/girl0004.png"),
          pygame.image.load("png/girl0001.png"),
      ]
    }
]
room=0
select = 0
pygame.font.init()
text = pygame.Font("ipam.ttf",40)
sext = pygame.Font("ipam.ttf",30)
hour = 9
minute = 30
hunger = 0
estrogentoday = False
flav = ""


cosmetic_nightfade = 0

surf = pygame.Surface((640,480))

txc = (0,0,0)

awawasong = pygame.mixer.music.load("girlp.mid")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.2)

# Game loop.
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_UP:
                select-=1
                select %=len(rooms[room]["buttons"])
            if event.key == K_DOWN:
                select+=1
                select %=len(rooms[room]["buttons"])
            if event.key == K_z:
                flav=rooms[room]["textboxes"][select]
                hour += rooms[room]["time"][select][0]
                minute += rooms[room]["time"][select][1]
                room=rooms[room]["goto"][select]
                girlnormal= rooms[room]["spr"][select]
                if room == 0 and select==3:
                    if (hour >= 20 or hour <= 4):
                        if estrogentoday:
                            flav= "you sleep."
                            estrogentoday=0
                            hunger+=2
                        else: 
                            flav= "take your estrogen first!!"
                    else: 
                        flav= "it is not yet your bedtime"



    screen.fill((100, 120, 180))
    screen.blit(rooms[room]["bg"], (140,50))
    screen.blit(girlnormal,(240,0))
    pygame.draw.circle(screen,(255,255,255),(110,300),100,0)
    for opt in range( len(rooms[room]["buttons"]) ):
            if opt == select:
                screen.blit ( sext.render("- "+rooms[room]["buttons"][opt],False,(100, 120, 180),(100, 120, 180)), (30+10*opt,70+30*opt) )
            else:
                screen.blit ( sext.render(rooms[room]["buttons"][opt],False,(100, 120, 180),(100, 120, 180)), (30+10*opt,70+30*opt) )
    
    screen.blit ( sext.render(flav,False,(100, 120, 180),(100, 120, 180)), (30,400) )
    pygame.draw.rect(surf,(0, 0, 0),(0,0,640,480))
    s2 = surf.copy()
    s2.set_alpha(cosmetic_nightfade)
    screen.blit(s2)

    if hour >= 20 or hour <= 4:
        cosmetic_nightfade+=4
        if cosmetic_nightfade>140:
            cosmetic_nightfade=140
    else:
        cosmetic_nightfade-=4
        if cosmetic_nightfade<0:
            cosmetic_nightfade=0

    if cosmetic_nightfade>100:
        txc = (255,255,255)
    else:
        txc = (0,0,0)
  
    
    screen.blit ( text.render(rooms[room]["name"],False,txc), (0,0) )

    for opt in range( len(rooms[room]["buttons"]) ):
        if opt == select:
            screen.blit ( sext.render("- "+rooms[room]["buttons"][opt],False,(255,255,0)), (30+10*opt,70+30*opt) )
        else:
            screen.blit ( sext.render(rooms[room]["buttons"][opt],False,txc), (30+10*opt,70+30*opt) )


    for line in range(60):
        timesine = math.sin( ( line )/60 * math.pi * 2 )
        timecos = math.cos( ( line )/60 * math.pi * 2 )
        pygame.draw.line(screen,(110,110,110),(110+timesine*85,300-timecos*85),(110+timesine*99,300-timecos*99),2)

    for line in range(12):
        timesine = math.sin( ( line )/12 * math.pi * 2 )
        timecos = math.cos( ( line )/12 * math.pi * 2 )
        pygame.draw.line(screen,(0,0,0),(110+timesine*70,300-timecos*70),(110+timesine*99,300-timecos*99),3)
        
    timesine = math.sin( ( hour+(minute/60) )/12 * math.pi * 2 )
    timecos = math.cos( ( hour+(minute/60) )/12 * math.pi * 2 )
    pygame.draw.line(screen,(0,0,155),(110,300),(110+timesine*60,300-timecos*60),4)

    timesine = math.sin( ( minute/60 ) * math.pi * 2 )
    timecos = math.cos( ( minute/60 ) * math.pi * 2 )
    pygame.draw.line(screen,(155,0,0),(110,300),(110+timesine*80,300-timecos*80),4)

    pygame.draw.circle(screen,(0,0,0),(110,300),100,4)

    if hour>=10:
        if minute<10:
            screen.blit ( sext.render(str( math.floor( hour ) )+":0"+str( math.floor( minute ) ),False,(0,0,0)), (70,250) )
        else: 
            screen.blit ( sext.render(str( math.floor( hour ) )+":"+str( math.floor( minute ) ),False,(0,0,0)), (70,250) )
    else:
        if minute<10:
            screen.blit ( sext.render("0"+ str( math.floor( hour ) )+":0"+str( math.floor( minute ) ),False,(0,0,0)), (70,250) )
        else: 
            screen.blit ( sext.render("0"+ str( math.floor( hour ) )+":"+str( math.floor( minute ) ),False,(0,0,0)), (70,250) )


    hour += math.floor( minute/60 )
    minute %= 60
    hour %= 24

    screen.blit ( sext.render(flav,False,txc), (30,400) )

    pygame.display.flip()
    fpsClock.tick(fps)