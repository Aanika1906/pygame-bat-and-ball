import pgzrun

TITLE="~~~* DON'T DROP THE BALL:)*~~~"
WIDTH=500  
HEIGHT=500
balls=Actor("ball.png")
balls.pos=(250,25)
speedx=2
speedy=2
score=0
message=""
gameover=False


bat=Rect((350,390),(40,40))




def draw():
    screen.clear()
    screen.fill("black")
    balls.draw()
    screen.draw.text(message,(10,10),color="purple",fontsize=30)
    screen.draw.filled_rect(bat,color="purple")
    if gameover:
        screen.fill("black")
        screen.draw.text("GAME OVER",(250,250),color="purple",fontsize=30)

def timer():
    global gameover
    gameover=True




def update():
    global speedx , speedy ,score , message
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
        score -= 2
        message="Your score is "+str(score)
    if balls.top<0:
        speedy=-speedy
    if balls.colliderect(bat):
        score += 1
        speedy=-speedy
        message="Your score is "+str(score)
    

clock.schedule(timer,60)
pgzrun.go()
