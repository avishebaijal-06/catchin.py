import pgzrun, random, pyautogui
print (pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
mario=Actor("mario.png")
mario.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
star=Actor("star.png")
star.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
message="shoot mario and star!"
def draw():
    screen.clear()
    mario.draw()
    star.draw()
    screen.draw.text(message,(50,50))


def on_mouse_down(pos):
    global message 
    print (pos)
    if mario.collidepoint(pos):
        mario.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
        message="Yay you shot mario!"
    elif star.collidepoint(pos):
        star.pos=random.randint(0,WIDTH-70),random.randint(0,HEIGHT-70)
        message="Yay you shot star!"    
    else:
        message="keep trying to shoot mario and star." 


pgzrun.go() 