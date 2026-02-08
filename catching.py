import pgzrun, random, pyautogui
print (pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
mario=Actor("mario.png")
mario.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
star=Actor("star.png")
star.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
message="shoot mario and star!"
score= 0
gameover=False
def draw():
    screen.clear()
    screen.blit("bg.jpg",(0,0))
    mario.draw()
    star.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text(f"score={score}",(50,80))
def update():
    global message
    if not gameover:

        if keyboard.up:
            mario.y-=10
        elif keyboard.down:
            mario.y+=10
    
def on_key_down(key):
    global message
    global score
    print (key)
    if not gameover:
        if key==keys.LEFT:
            mario.x-=50
        elif key==keys.RIGHT:
            mario.x+=50

        if mario.colliderect(star):
            score=score+10
            mario.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
            star.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)  
            message="yay you caught the star!"                  
        else:
            message= "catch the star."


def gameend():
    global gameover, message
    gameover=True
    if score>=100:
        message="you did a great job"    
    elif score>=50:
        message="it was a good game"
    else:
        message="better luck next time"

clock.schedule(gameend,30.0)
pgzrun.go()