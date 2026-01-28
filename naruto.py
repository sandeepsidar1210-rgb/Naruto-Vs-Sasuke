import pygame
pygame.init()

win =pygame.display.set_mode((945,500))
pygame.display.set_caption("Naruto vs Sasuke")

walkRight = [pygame.image.load('pics\\NR2.png'),pygame.image.load('pics\\NR3.png'),pygame.image.load('pics\\NR1.png')]
walkLeft = [pygame.image.load('pics\\NL2.png'),pygame.image.load('pics\\NL3.png'),pygame.image.load('pics\\NL1.png')]

bg = pygame.image.load('pics\\bg.webp')
stan = pygame.image.load('pics\\Nstanding.png')

Nh = pygame.image.load('pics\\Nh.png')
Sh = pygame.image.load('pics\\Sh.png')



Clock = pygame.time.Clock()

class player():
    def __init__(self,x,y,width,height):
        self.x =x
        self.y =y
        self.width =width
        self.height =height
        self.speed = 10
        self.isjump = False
        self.jumpheight = 10
        self.left = False
        self.right = False
        self.walkCount = 0
        self.standing = True
        self.hitbox = (self.x+10, self.y+5 ,80,80)
        self.health = 200
        self.hit_cooldown = 0

        

    def draw(self,win):

        if self.health >0:

            if self.walkCount +1 > 6:
                self.walkCount = 0

            if not(self.standing):


                if self.left :
                    win.blit(walkLeft[self.walkCount//2] , (self.x,self.y) )
                    self.walkCount +=1

                elif self.right :
                    win.blit(walkRight[self.walkCount//2] , (self.x,self.y) )
                    self.walkCount +=1

            else:
                if self.right:
                    win.blit(pygame.image.load('pics\\NR1.png'),(self.x,self.y))
                if self.left:
                    win.blit(pygame.image.load('pics\\NL1.png'),(self.x , self.y))

            self.hitbox = (self.x +10, self.y +5 ,80 , 80)
            Nbar2 = pygame.draw.rect(win,(255,0,0),(80,50,200,18)) 
            Nbar = pygame.draw.rect(win,(255,255,0),(80, 50, self.health, 14))



        else:
            win.blit(pygame.image.load('pics\\Nd.png'),(self.x,self.y)) 
        # pygame.draw.rect(win,(255,0,0),self.hitbox,2)                

        # elif self.right and self.isjump:
        #     win.blit(walkRight[2],(self.x,self.y))

        # elif self.left and self.isjump:
        #     win.blit(walkLeft[2],(self.x,self.y))

        # elif not(self.isjump):
        #     win.blit(stan,(self.x,self.y))

    

    def hit(self):
        if self.health > 0 and self.hit_cooldown == 0:
            self.health -= 10
            self.hit_cooldown = 20
            if self.health < 0:  
                self.health = 0   
        else:
            print("Naruto Died !!")      


class weapons():
    def __init__(self,x,y,width,height,facing):
        self.x =x
        self.y =y
        self.width = width
        self.height = height
        self.facing = facing
        self.vel = 8 * facing
        self.hitbox = (self.x , self.y  ,40 , 40)
        


    def draw(self,win):
        win.blit(pygame.image.load('pics\\shur.png'),(self.x,self.y)) 
        self.hitbox = (self.x , self.y  ,40 , 40)
        # pygame.draw.rect(win,(255,0,0),self.hitbox,2)  

class enemy():
    walkRightS = [pygame.image.load('pics\\SR2.png'),pygame.image.load('pics\\SR3.png'),pygame.image.load('pics\\SR1.png')]
    walkLeftS = [pygame.image.load('pics\\SL2.png'),pygame.image.load('pics\\SL3.png'),pygame.image.load('pics\\SL1.png')]





    def __init__(self,x,y,width,height,end):
        self.x =x
        self.y =y
        self.width =width
        self.height =height
        self.end = end
        self.path = [ self.x , self.end]
        self.speed = 8
        self.walkCount = 0
        self.hitbox = (self.x+10 , self.y+5  ,80 , 80)
        self.health = 200
        self.hit_cooldown = 0      

    def draw(self,win):
        self.move()

    

        if self.health >0:


            if self.walkCount +1 >= 6:
                self.walkCount = 0

            if self.speed >0:
                win.blit(self.walkRightS[self.walkCount //2 ],(self.x,self.y))
                self.walkCount +=1

            else:
                win.blit(self.walkLeftS[self.walkCount //2 ],(self.x,self.y))
                self.walkCount += 1


            self.hitbox = (self.x+10 , self.y+5  ,80 , 80)
            # pygame.draw.rect(win,(255,0,0),self.hitbox,2)
            Sbar2 = pygame.draw.rect(win,(255,0,0),(640,50,200,20)) 
            Sbar = pygame.draw.rect(win, (255,255,0), (650 + (200 - self.health), 50, self.health, 15)) 

        else:
            self.speed = 0
            win.blit(pygame.image.load('pics\\Sd.png'),(self.x,self.y))
           

    def move(self):
        if self.speed >0:

            if self.x + self.speed < self.end:
                self.x += self.speed 

            else:
                self.speed = self.speed * -1
                self.walkCount = 0
        else:

            if self.x - self.speed > self.path[0]:
                self.x += self.speed


            else:
                self.speed = self.speed * -1
                self.walkCount = 0  


    def hit(self):
        if self.health > 0 and self.hit_cooldown == 0:
            self.health -= 20
            self.hit_cooldown = 20
            if self.health < 0:  
                self.health = 0   
        else:
            print("sasuke died !!")    


        
run = True

def redrawgamewindow():
    win.blit(bg,(0,0))
    naruto.draw(win)
    sasuke.draw(win)
    win.blit(Nh,(10,10))
    win.blit(Sh,(840,10))

    for shuriken in shurikens:
        shuriken.draw(win)
    pygame.display.update()

naruto = player(50,400,100,100)
sasuke = enemy(30,400,100,100,870)
shurikens = []
throwspeed = 0


while run:
    
    #frameRate
    pygame.time.delay(50) 

    if throwspeed>0:
        throwspeed += 1
    if throwspeed >3:
        throwspeed =0 
    
    # Update cooldown timers
    if naruto.hit_cooldown > 0:
        naruto.hit_cooldown -= 1
    if sasuke.hit_cooldown > 0:
        sasuke.hit_cooldown -= 1 
            
   

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False 

    # Move collision detection OUTSIDE the event loop
    if naruto.health > 0 and sasuke.health > 0:
        if naruto.hitbox[1] < sasuke.hitbox[1] + sasuke.hitbox[3] and naruto.hitbox[1] + naruto.hitbox[3] > sasuke.hitbox[1]:
            if naruto.hitbox[0] + naruto.hitbox[2] > sasuke.hitbox[0] and naruto.hitbox[0] < sasuke.hitbox[0] + sasuke.hitbox[2]:
                naruto.hit()

    # Stop Sasuke when Naruto dies
    # if naruto.health <= 0:
    #     sasuke.speed = 0

    # Shuriken collision and movement
    for shuriken in shurikens:
        if sasuke.health > 0:
            if shuriken.hitbox[1] + shuriken.hitbox[3]/2 > sasuke.hitbox[1] and shuriken.hitbox[1] + shuriken.hitbox[3]/2 < sasuke.hitbox[1] + sasuke.hitbox[3]:
                if shuriken.hitbox[0] + shuriken.hitbox[2] > sasuke.hitbox[0] and shuriken.hitbox[0] + shuriken.hitbox[2] < sasuke.hitbox[0] + sasuke.hitbox[2]:
                    sasuke.hit()
                    shurikens.pop(shurikens.index(shuriken))
        else:
            sasuke.speed = 0

        if shuriken.x < 950 and shuriken.x > 0:
            shuriken.x += shuriken.vel
        else:
            shurikens.pop(shurikens.index(shuriken))    
            
    # Keys
    keys = pygame.key.get_pressed()

    # Only allow movement and actions if Naruto is alive
    if naruto.health > 0:
        if keys[pygame.K_SPACE] and throwspeed == 0:
            if naruto.left == True:
                facing = -1
            else:    
                facing = 1

            if len(shurikens) < 5:
                shurikens.append(weapons(round(naruto.x + naruto.width//2), round(naruto.y + naruto.height//2), 40, 40, facing))
            throwspeed = 1        

        # Left
        if keys[pygame.K_LEFT] and naruto.x > naruto.speed:
            naruto.x -= naruto.speed
            naruto.left = True
            naruto.right = False
            naruto.standing = False

        # Right 
        elif keys[pygame.K_RIGHT] and naruto.x < 940 - naruto.width - naruto.speed:
            naruto.x += naruto.speed
            naruto.left = False
            naruto.right = True
            naruto.standing = False

        else:
            naruto.walkCount = 0
            naruto.standing = True    

        # Jump 
        if not naruto.isjump:
            if keys[pygame.K_UP]:
                naruto.isjump = True
                naruto.left = False
                naruto.right = False
                naruto.walkCount = 0
        
        # Execute Jump Physics
        else:
            if naruto.jumpheight >= -10:
                neg = 1
                if naruto.jumpheight < 0:
                    neg = -1
                naruto.y -= (naruto.jumpheight ** 2) * 0.5 * neg
                naruto.jumpheight -= 1
            else:
                naruto.isjump = False
                naruto.jumpheight = 10

    redrawgamewindow()


pygame.quit()