# Game Designer · Lesson 06 · Gem Run
# STUDENT VERSION: finish TODO 1-3, then run check_work.py.
# Read before running. Left/Right run; Space or Up jumps; R resets; Esc quits.
# studio.py handles the window and graphics; this file owns the game rules.
import studio as g

speed = 200          # pixels per second, left/right
GRAVITY = 1200       # vy grows by this much every second
JUMP_SPEED = -600    # negative = upwards (y grows downwards on screen)
BOUNCE_SPEED = -900  # the mushroom pad launches much higher than a jump
TIME_LIMIT = 40.0    # seconds to collect every gem

FLOOR = 540
PAD_X = 720          # bounce pad sits on the floor here
FLAG = (40, 500)


def reset():
    global x, y, vy, on_ground, facing, run_time, score, state, time_left, platforms, gems
    x, y = 110, FLOOR    # (x, y) is the fox's FEET
    vy = 0
    on_ground = True
    facing = 'right'
    run_time = 0
    score = 0
    state = 'play'
    time_left = TIME_LIMIT
    # Each platform is (left, top, width). The floor is just a very wide platform.
    platforms = [(0, FLOOR, 800), (100, 440, 150), (300, 350, 150),
                 (500, 260, 150), (260, 170, 160), (620, 430, 120)]
    # Each gem is (x, y), the centre of the gem.
    gems = [(175, 400), (375, 310), (575, 220), (300, 130),
            (380, 130), (680, 390), (720, 200), (470, 500)]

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


def update(dt):
    global x, y, vy, on_ground, facing, run_time, score, state, time_left
    if state != 'play':
        return
    # TODO 3 · Countdown: take the elapsed time dt off time_left (never below 0).
    #          When it reaches 0 the state becomes 'lose' and nothing else happens.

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
    # TODO 1 · One rule, every platform: loop over the platforms list and
    #          call land_on for each one with its left, top and width.

    if on_ground and y == FLOOR and abs(x - PAD_X) < 30:
        vy = BOUNCE_SPEED               # boing!
        on_ground = False

    if g.held('left') or g.held('right'):
        run_time += dt

    fx, fy = player_centre()
    # TODO 2 · Collect: every gem the fox touches leaves the list and scores 10.
    #          Careful: removing from a list while looping over that same list
    #          can skip an item. How can you loop safely?
    if len(gems) == 0 and g.touching(fx, fy, FLAG[0], FLAG[1]):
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
    g.picture('bounce_pad', PAD_X, FLOOR - 18, 48)
    for gem in gems:
        g.picture('gem', gem[0], gem[1], 36)
    if len(gems) == 0:
        g.picture('flag', FLAG[0], FLAG[1], 80)
    g.picture(fox_picture(), x, y - 32, 64, flip=(facing == 'left'))
    g.text('Score: ' + str(score) + ' | Gems left: ' + str(len(gems)) + ' | ' + state + ' | R resets', 24, 20)
    g.text('Time: ' + str(round(time_left, 1)), 24, 50, 20)
    if state == 'win':
        g.text('All gems home!', 320, 200, 32, '#f8d348')
    if state == 'lose':
        g.text('Out of time, press R', 280, 200, 32, '#f8d348')


if __name__ == '__main__':
    g.run(globals())
