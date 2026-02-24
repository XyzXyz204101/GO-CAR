import pygame,random
from sys import exit


icon=pygame.image.load("tyre.png")
road=pygame.image.load("road.png")
player=pygame.image.load("player.png")
bcar=pygame.image.load("bcar.png")
rcar=pygame.image.load("rcar.png")



prect= player.get_rect()
rrect= rcar.get_rect()
brect= bcar.get_rect()
pygame.init()
w= 360
h = 560

screen=pygame.display.set_mode((w,h))
pygame.display.set_icon(icon)
pygame.display.set_caption("Go Car")

fonttype1=pygame.font.Font(None,30)
fonttype2=pygame.font.Font(None,53)
clock= pygame.time.Clock()
roady=0
rx = 110
ry =0
bx =210
by =250
px=160
speed = 4
playing = False
i=0
score =0
while True:
  
  for event in pygame.event.get():
    if event.type==pygame.QUIT:
      pygame.quit()
      exit()
      
    if event.type ==pygame.MOUSEBUTTONDOWN:
      ipos=pygame.mouse.get_pos()
    if event.type==pygame.MOUSEBUTTONUP:
        fpos=pygame.mouse.get_pos()
        if ipos[0]-fpos[0]>2 and playing:
          px-=50
        if fpos[0]-ipos[0]>2 and playing:
          px+=50
        if not playing and ipos==fpos:
          playing =True 
          roady=0
          h = 560
          rx =110
          ry=0
          bx= 210
          by = 250
          px =160
          speed=4
          score =0

  prect.x,prect.y= px,400
  rrect.x,rrect.y = rx,ry
  brect.x,brect.y = bx,by
  
  text = fonttype1.render("Score "+str(score),False,(1,2,3))
  
    
  screen.blit(road,(0,roady))
  screen.blit(road,(0,-h))
  screen.blit(rcar,(rx,ry))
  screen.blit(bcar,(bx,by))
  screen.blit(player,(px,400))
  screen.blit(text,(10,10))
  
  if playing:
    roady+= speed
    h -=speed
    ry +=speed-1
    by+=speed -1
  if roady>560:
    roady=0
  if h <0 :
    h = 560
  if ry > 560 :
    rx= random.choice([110,160,210])
    ry=-90
    score+=1
  if by > 560:
    bx= random.choice([110,160,210])
    by=-90
    score+=1
  if px <110:
    px=110
  elif px >210:
    px =210


  if score%3==0 and score!=0:
    speed +=0.025


  if prect.colliderect(rrect)or prect.colliderect(brect):
    
    playing= False
    
    i +=1
  if not playing and i ==0:
    text2=fonttype2.render("Tap to Start",False,(51,25,0))
    screen.blit(text2,(80,200))
  if not playing and i > 0:
    text1= fonttype2.render("GAME OVER",False,(51,25,0))
    screen.blit(text1,(70,200))
  clock.tick(32)
  pygame.display.update()
      