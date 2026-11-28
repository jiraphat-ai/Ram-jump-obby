# Ram's Jump Obby · Sky Islands (Lessons 05–07 + 20-second timer)
# Game Designer · Lesson 07 · Beetle Patrol, plus the head-bump fix and a 20 s countdown
# Read before running. Left/Right run; Space or Up jumps; R resets; Esc quits.
# studio.py handles the window and graphics; this file owns the game rules.
import studio as g

speed = 200          # pixels per second, left/right
GRAVITY = 1200       # vy grows by this much every second
JUMP_SPEED = -600    # negative = upwards (y grows downwards on screen)
STOMP_BOUNCE = -450  # a stomp bounces the fox back up
FOX_HEIGHT = 64      # head-bump fix: feet are at y, the head is at y - 64
PLATFORM_THICK = 20  # head-bump fix: a platform is about 20 px thick
TIME_LIMIT = 20.0    # seconds to collect every gem and reach the flag

FLOOR = 540
FLAG = (40, 500)


def reset():
    global x, y, vy, on_ground, facing, run_time, score, state, platforms, gems, beetles, time_left
    x, y = 110, FLOOR    # (x, y) is the fox's FEET
    vy = 0
    on_ground = True
    facing = 'right'
    run_time = 0
    score = 0
    state = 'play'
    time_left = TIME_LIMIT
    platforms = [(0, FLOOR, 800), (100, 440, 150), (320, 350, 180),
                 (560, 260, 160), (300, 170, 160)]
    gems = [(175, 400), (410, 310), (640, 220), (380, 130), (760, 500)]
    # Each beetle is a LIST (not a tuple) because its x and speed change:
    #          [x,   y,   speed, left edge, right edge]
    beetles = [[400, 518, 100,   250,       700],    # on the floor
               [430, 328, 60,    370,       490],    # on the middle platform
               [600, 238, 80,    570,       710]]    # on the high platform

reset()


def player_centre():
    return x, y - 32


def on_key(key):
    global vy, on_ground
    if key == 'r':
        reset()
    if key in ('space', 'up') and on_ground and state == 'play':
        vy = JUMP_SPEED
        on_ground = False


def land_on(left, top, width, old_y):
    """Same numbers as g.platform(left, top, width). If the fox was above this
    top edge and is now at or below it, stand on it."""
    global y, vy, on_ground
    if vy >= 0 and left <= x <= left + width and old_y <= top <= y:
        y = top
        vy = 0
        on_ground = True


def bump_head(left, top, width, old_y):
    """Head-bump fix (from Lesson 06): land_on in a mirror.
    Going UP (vy < 0) and the HEAD crossed the platform's BOTTOM edge:
    stop rising, so the fox cannot jump up through a platform."""
    global y, vy
    bottom = top + PLATFORM_THICK
    old_head = old_y - FOX_HEIGHT
    head = y - FOX_HEIGHT
    if vy < 0 and left <= x <= left + width and old_head >= bottom >= head:
        y = bottom + FOX_HEIGHT
        vy = 0


def patrol(beetle, dt):
    """Walk at a steady speed; at either edge, stop exactly on it and turn around."""
    beetle[0] = beetle[0] + beetle[2] * dt
    if beetle[0] > beetle[4]:
        beetle[0] = beetle[4]
        beetle[2] = -abs(beetle[2])
    elif beetle[0] < beetle[3]:
        beetle[0] = beetle[3]
        beetle[2] = abs(beetle[2])


def update(dt):
    global x, y, vy, on_ground, facing, run_time, score, state, time_left
    if state != 'play':
        return
    # Countdown (from Lesson 06): take dt off the clock, never below 0.
    time_left = max(0, time_left - dt)
    if time_left <= 0:
        state = 'lose'
        return
    if g.held('left'):
        x -= speed * dt
        facing = 'left'
    if g.held('right'):
        x += speed * dt
        facing = 'right'
    x = max(24, min(776, x))

    vy = vy + GRAVITY * dt
    old_y = y
    y = y + vy * dt
    on_ground = False
    for platform in platforms:
        land_on(platform[0], platform[1], platform[2], old_y)
        bump_head(platform[0], platform[1], platform[2], old_y)   # head-bump fix

    if g.held('left') or g.held('right'):
        run_time += dt

    for beetle in beetles:
        patrol(beetle, dt)

    fx, fy = player_centre()
    for beetle in beetles[:]:
        if g.touching(fx, fy, beetle[0], beetle[1]):
            # Falling, with feet above the beetle's middle: a stomp!
            if vy > 0 and y < beetle[1]:
                beetles.remove(beetle)
                score += 20
                vy = STOMP_BOUNCE
            else:
                state = 'lose'
    for gem in gems[:]:
        if g.touching(fx, fy, gem[0], gem[1]):
            gems.remove(gem)
            score += 10
    if len(gems) == 0 and state == 'play' and g.touching(fx, fy, FLAG[0], FLAG[1]):
        state = 'win'


def fox_picture():
    if not on_ground:
        return 'fox_jump'
    if g.held('left') or g.held('right'):
        return 'fox_run1' if int(run_time * 8) % 2 == 0 else 'fox_run2'
    return 'fox_idle'


def draw():
    g.background()
    for platform in platforms:
        g.platform(platform[0], platform[1], platform[2])
    for gem in gems:
        g.picture('gem', gem[0], gem[1], 36)
    for beetle in beetles:
        g.picture('beetle', beetle[0], beetle[1], 48, flip=(beetle[2] < 0))
    if len(gems) == 0:
        g.picture('flag', FLAG[0], FLAG[1], 80)
    g.picture(fox_picture(), x, y - 32, 64, flip=(facing == 'left'))
    g.text('Score: ' + str(score) + ' | Gems left: ' + str(len(gems)) + ' | ' + state + ' | R resets', 24, 20)
    g.text('Time: ' + str(round(time_left, 1)), 24, 50, 20, '#f8d348' if time_left < 5 else 'white')
    if state == 'win':
        g.text('Patrol cleared!', 320, 200, 32, '#f8d348')
    if state == 'lose' and time_left <= 0:
        g.text('Out of time, press R', 280, 200, 32, '#f8d348')
    elif state == 'lose':
        g.text('Ouch! Press R', 320, 200, 32, '#f8d348')


if __name__ == '__main__':
    g.run(globals())
