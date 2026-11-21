"""Teacher-provided Pygame support for the Sky Islands platformer (lessons 05–07).
Readable source; not a separate game engine or physics library.
Owns window, events, elapsed time, image loading and drawing.
Learners own the game rules, including gravity and landing, in starter.py.
Missing artwork is drawn as a labelled placeholder box, so the game always runs.
"""
from pathlib import Path
import os
import pygame

WIDTH, HEIGHT = 800, 600
screen = None
_keys = set()
_cache = {}
_fonts = {}
ROOT = Path(__file__).resolve().parent
KEYS = [('left', pygame.K_LEFT), ('right', pygame.K_RIGHT), ('up', pygame.K_UP),
        ('down', pygame.K_DOWN), ('space', pygame.K_SPACE)]


def held(name):
    """True while that key is held down: 'left', 'right', 'up', 'down' or 'space'."""
    return name in _keys


def _load(name):
    path = ROOT / 'images' / (name + '.png')
    if not path.exists():
        return None
    return pygame.image.load(path).convert_alpha()


def background():
    """Draw the sky-islands backdrop (images/background.png), or a plain sky."""
    key = ('background',)
    if key not in _cache:
        image = _load('background')
        _cache[key] = pygame.transform.smoothscale(image, (WIDTH, HEIGHT)) if image else None
    if _cache[key]:
        screen.blit(_cache[key], (0, 0))
    else:
        screen.fill('#8fd3ff')


def picture(name, x, y, size=64, flip=False):
    """Center a sprite at (x,y). Fit its visible artwork inside size pixels. flip=True mirrors it left–right."""
    key = (name, size, flip)
    if key not in _cache:
        original = _load(name)
        if original is None:
            _cache[key] = None
        else:
            visible = original.subsurface(original.get_bounding_rect())  # runtime view; PNG unchanged
            factor = size / max(visible.get_size())
            scaled = pygame.transform.smoothscale(visible, (max(1, round(visible.get_width()*factor)), max(1, round(visible.get_height()*factor))))
            _cache[key] = pygame.transform.flip(scaled, True, False) if flip else scaled
    image = _cache[key]
    if image is None:
        box = pygame.Rect(0, 0, size, size)
        box.center = (round(x), round(y))
        pygame.draw.rect(screen, '#e8533d', box, 2)
        text(name, box.x + 2, box.y + 2, 12, '#e8533d')
        return
    screen.blit(image, image.get_rect(center=(round(x), round(y))))


def platform(left, top, width):
    """Draw a grassy platform whose walkable top edge is at y=top, from x=left to x=left+width."""
    key = ('platform', width)
    if key not in _cache:
        image = _load('platform')
        if image:
            visible = image.subsurface(image.get_bounding_rect())
            height = round(visible.get_height() * width / visible.get_width())
            _cache[key] = pygame.transform.smoothscale(visible, (width, max(16, height)))
        else:
            _cache[key] = None
    if _cache[key]:
        screen.blit(_cache[key], (round(left), round(top)))
    else:
        pygame.draw.rect(screen, '#5b8c3a', (round(left), round(top), width, 24), border_radius=6)


def text(message, x, y, size=24, color='white'):
    if size not in _fonts:
        _fonts[size] = pygame.font.Font(str(ROOT / 'fonts' / 'LINESeedSans_Rg.ttf'), size)
    font = _fonts[size]
    shadow = font.render(str(message), True, '#20242d')
    screen.blit(shadow, (x + 2, y + 2))
    screen.blit(font.render(str(message), True, color), (x, y))


def touching(ax, ay, bx, by):
    """A deliberately simple, visible 48×48 rectangular hitbox per object (centres)."""
    return abs(ax-bx) < 48 and abs(ay-by) < 48


def hitbox(x, y):
    pygame.draw.rect(screen, '#f8d348', (x-24, y-24, 48, 48), 1)


def run(namespace):
    global screen, _keys
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Spark · Game Designer · Sky Islands')
    clock = pygame.time.Clock()
    frames = 0
    limit = int(os.environ.get('SPARK_SMOKE_FRAMES', '0'))
    alive = True
    while alive:
        dt = min(clock.tick(60) / 1000, 0.05)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                alive = False
            elif event.type == pygame.KEYDOWN:
                name = pygame.key.name(event.key)
                if name == 'escape':
                    alive = False
                if 'on_key' in namespace:
                    namespace['on_key'](name)
        pressed = pygame.key.get_pressed()
        _keys = {name for name, key in KEYS if pressed[key]}
        if 'update' in namespace:
            namespace['update'](dt)
        namespace['draw']()
        if pressed[pygame.K_h] and 'player_centre' in namespace:
            hitbox(*namespace['player_centre']())
        pygame.display.flip()
        frames += 1
        if limit and frames >= limit:
            alive = False
    pygame.quit()
