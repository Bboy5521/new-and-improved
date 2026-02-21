import pygame, random,pyautogui, time
pygame.init()

WIDTH,HEIGHT=pyautogui.size()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("fly the rocket")

Bg1=pygame.image.load("space.jpg")
Bg1=pygame.transform.scale(Bg1,(WIDTH,HEIGHT))

rocket=pygame.image.load("rocket.png")
astronaut=pygame.image.load("astro.png")
rocket=pygame.transform.scale(rocket,(200,200))
astronaut=pygame.transform.scale(astronaut,(200,200))
print(rocket)
border=pygame.Rect(WIDTH//2,0,20,HEIGHT)
rx,ry=300,HEIGHT/2
ax,ay=WIDTH-500,HEIGHT/2
def display(left,right,leftbullets,rightbullets,rocketscore,astronautscore):
    screen.blit(Bg1,(0,0))
    screen.blit(rocket,(left.x,left.y))
    screen.blit(astronaut,(right.x,right.y)) 
    pygame.draw.rect(screen,"black",border)
def main():
    global rx,ry,ax,ay
    left=pygame.Rect(300,HEIGHT/2,200,200)
    right=pygame.Rect(WIDTH-500,HEIGHT/2,200,200)
    leftbullets=[]
    rightbullets=[]
    rocketscore=0
    astronautscore=0
    while True:
        display(left,right,leftbullets,rightbullets,rocketscore,astronautscore)
        for i in pygame.event.get():
            print(i)
            if i.type==pygame.QUIT:
                pygame.quit()
            if i.type==pygame.KEYDOWN:
                if i.key==pygame.K_UP and left.y>0:
                    left.y-=10
                if i.key==pygame.K_DOWN and left.bottom<HEIGHT:
                    left.y+=10
                if i.key==pygame.K_LEFT and left.x>0:
                    left.x-=10
                if i.key==pygame.K_RIGHT and left.right<border.x:
                    left.x-=10
                if i.key==pygame.K_w and right.top>0:
                  right.y-=10
                if i.key==pygame.K_s and right.bottom<HEIGHT:
                    right.y+=10
                if i.key==pygame.K_a and right.x>border.x+border.width :
                    right.x-=10
                if i.key==pygame.K_d and right.right>WIDTH:
                    right.x-=10
        pygame.display.update()
main()  