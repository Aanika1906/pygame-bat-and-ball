import pgzrun

TITLE="~~~* DON'T DROP THE BALL:)*~~~"
WIDTH=500  
HEIGHT=500
balls=Actor("ball.png")
balls.pos=(250,25)
speedx=2
speedy=2


bat=Rect((350,390),(40,40))




def draw():
    screen.clear()
    screen.fill("black")
    balls.draw()
    screen.draw.filled_rect(bat,color="purple")

def update():
    global speedx , speedy ,score
    balls.x += speedx
    balls.y += speedy
    if keyboard.right:
        bat.x += 2
    if keyboard.left:
        bat.x -= 2    
    if balls.right>WIDTH:
        speedx= -speedx
    if balls.left<0:
        speedx=-speedx
    if balls.bottom>HEIGHT:
        speedy=-speedy
    if balls.top<0:
        speedy=-speedy
    if balls.colliderect(bat):
        speedy=-speedy
       
      
 


pgzrun.go()
