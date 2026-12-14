import pygame as pg

def setup():
    global clock, FPS
    clock = pg.time.Clock()
    FPS = 60
    pg.init()
    print("debug: init")
    print("debug: clock.setup")
    print(f"debug: FPS={FPS}")


def get_display_proportions():
    ls = pg.display.get_desktop_sizes()
    x, y = ls[0]
    while y > 0:
        r = x % y
        x = y
        y = r
    a, b = ls[0]
    propX = a//x
    propY = b//x
    return(propX, propY)

def is_event_quit():
    quit_event = "debug: event.quit"
    quit = False
    for event in pg.event.get():
        if event.type == pg.QUIT:
            quit = True
            print(quit_event)
            break
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                quit = True
                print(quit_event)
                break
    return(quit)

def calc_display_size(size_scalar):
    if size_scalar < 10:
        size_scalar = 10
    if size_scalar > 90:
        size_scalar = 90
    x, y = get_display_proportions()
    size = (x*size_scalar, y*size_scalar)
    return(size)

def init_display(size_scalar, caption):
    global window
    global loop
    loop = True
    window = pg.display.set_mode(calc_display_size(size_scalar))
    pg.display.set_caption(caption)
    print("debug: display_size:", calc_display_size(size_scalar))
    print("debug: display_caption:", caption)

def tick_display():
    pg.display.update()
    clock.tick(FPS)

def keyboard_input():
    global keyX, keyY, arrowX, arrowY, space, shift
    keys = pg.key.get_pressed()
    keyX = (keys[pg.K_d] - keys[pg.K_a])*1
    keyY = (keys[pg.K_w] - keys[pg.K_s])*1
    arrowX = (keys[pg.K_RIGHT] - keys[pg.K_LEFT])*1
    arrowY = (keys[pg.K_UP] - keys[pg.K_DOWN])*1
    space = (keys[pg.K_SPACE])*1
    shift = (keys[pg.K_LSHIFT])*1

def erase_all():
    window.fill((255, 255, 255))


setup()
init_display(80, "Game")
while loop:
    loop = not is_event_quit()
    erase_all()


    tick_display()