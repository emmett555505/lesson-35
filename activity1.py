import pygame
import math
import random

screenw = 800
screenh = 500
playersx = 370
playersy = 380
enemysymin = 50
enemysymax = 150
enemyspeedx = 4
enemyspeedy = 30
bulletspeed = 10
collidedist = 27
scoreval = 0

pygame.init()

screen = pygame.display.set_mode((screenw, screenh))

background = pygame.image.load('background.png')

pygame.display.set_caption("space invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerimg = pygame.image.load('player.png')
playerx = playersx
playery = playersy
playerxchange = 0

enemyimg = []
enemyx = []
enemyy = []
enemyxchange = []
enemyychange = []
numofenemey = 6
for i in range(numofenemey):
    enemyimg.append(pygame.image.load('enemy.png'))
    enemyx.append(random.randint(0,screenw-64))
    enemyy.append(random.randint(enemysymin, enemysymax))
    enemyxchange.append(enemyspeedx)
    enemyychange.append(enemyspeedy)

bulletimg = pygame.image.load('bullet.png')
bulletx = 0
bullety = playersy
bulletxchange = 0
bulletychange = bulletspeed
bullets = "ready"

font = pygame.font.Font('freesansbold.ttf',32)
textx = 10
texty = 10

overf = pygame.font.Font('freesansbold.ttf',64)
def showscore(x,y):
    score = font.render("score :" + str(scoreval),True,(255,255,255))
    screen.blit(score,(x,y))
def overt():
    overtext = overf.render("GAME OVER",True,(255,255,255))
    screen.blit(overtext,(200,250))

def player(x,y):
    screen.blit(playerimg,(x,y))

def enemy(x,y,i):
    screen.blit(enemyimg[i],(x,y))

def fire(x,y):
    global bullets
    bullets = "fire"
    screen.blit(bulletimg,(x + 16,y + 10))
def iscollision(enemyx,enemyy,bulletx,bullety):
    distance = math.sqrt((enemyx-bulletx)**2 + (enemyy-bullety)**2)
    return distance < collidedist

running = True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT or pygame.K_d:
                playerxchange = -5
            if event.key == pygame.K_RIGHT or pygame.K_a:
                playerxchange = -5
            if event.key == pygame.K_SPACE and bullets == "ready":
                bulletx = playerx
                fire(bulletx,bullety)
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            playerxchange = 0
    playerx += playerxchange
    playerx = max(0,min(playerx,screenw - 64))
    for i in range(numofenemey):
        if enemyy[i] > 340:
            for j in range(numofenemey):
                enemyy[j] = 2000
            overt()
            break
        enemyx[i] += enemyxchange[i]
        if enemyx[i] <= 0 or enemyx[i] >= screenw - 64:
            enemyxchange[i] *= -1
            enemyy[i] += enemyychange[i]
        if iscollision(enemyx[i], enemyy[i], bulletx, bullety):
            bullety = playersy
            bullets = "ready"
            scoreval += 1
            enemyx[i] = random.randint(0,screenw - 64)
            enemyy[i] = random.randint(enemysymin, enemysymax)
        enemy(enemyx[i],enemyy[i],i)
    if bullety <= 0:
        bullety = playersy
        bullets = "ready"
    elif bullets == "fire":
        fire(bulletx,(bullety))
        bullety -= bulletychange
    player(playerx,playery)
    showscore(textx,texty)
    pygame.display.update()