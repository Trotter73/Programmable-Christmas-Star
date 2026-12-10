"""New patterns."""
import math
import random

from xmasstar.anim import smooth, trail
from xmasstar.layout import ALL, ARMS, CENTRE, RING, RINGS


def shooting_star(star, stop):
    """A comet with a long tail races round the outline, speeding up and slowing down."""
    pos, last = 0.0, 0.0
    for t in stop.frames(40):
        pos += (t - last) * (9 + 6 * math.sin(t * 0.5))
        last = t
        trail(star, pos, 9)
        star.set(CENTRE, 0.3 + 0.2 * math.sin(t * 3))


def radar(star, stop):
    """A bright beam sweeps round the star like a radar, leaving a fading glow behind it."""
    n = len(RING)
    for t in stop.frames(40):
        pos = (t * 6) % n
        for p in RING:
            d = (pos - p) % n
            star.set(p, (1 - d / 14) ** 2 if d < 14 else 0)
        star.set(CENTRE, 1 if pos < 1.5 else 0.25)


def arms_sweep(star, stop):
    """The five arms glow in turn, clockwise, each fading as the next one lights."""
    for t in stop.frames(30):
        phase = (t * 1.2) % 5
        for i, arm in enumerate(ARMS):
            d = (phase - i) % 5
            star.set_many(arm, max(0.0, 1 - d / 1.8) ** 1.5)
        star.set(CENTRE, 0.6 + 0.4 * math.sin(t * 2.4 * math.pi))


def heartbeat(star, stop):
    """The whole star beats like a heart: lub-dub, then a rest."""
    def pulse(x, width):
        return math.exp(-((x / width) ** 2))

    for t in stop.frames(40):
        x = t % 1.5
        level = max(pulse(x - 0.15, 0.07), 0.7 * pulse(x - 0.45, 0.08))
        star.set_many(RING, 0.08 + 0.92 * level)
        star.set(CENTRE, 0.2 + 0.8 * level)


def candlelight(star, stop):
    """Every LED flickers like a candle flame."""
    level = {p: 0.7 for p in ALL}
    target = dict(level)
    for _ in stop.frames(30):
        for p in ALL:
            if random.random() < 0.25:
                target[p] = random.uniform(0.35, 1.0)
            level[p] += (target[p] - level[p]) * 0.3
            star.set(p, level[p])


def sparkle(star, stop):
    """Random LEDs flash brightly and fade away over a dim glow."""
    level = {p: 0.0 for p in ALL}
    for _ in stop.frames(40):
        for _ in range(random.choice((0, 1, 1, 2))):
            level[random.choice(ALL)] = 1.0
        for p in ALL:
            level[p] *= 0.88
            star.set(p, max(0.08, level[p]))


def pulse_rings(star, stop):
    """Pulses of light travel from the centre out to the tips, again and again."""
    for t in stop.frames(40):
        phase = (t * 1.6) % (len(RINGS) + 1.5) - 0.5
        for i, ring in enumerate(RINGS):
            star.set_many(ring, max(0.0, 1 - abs(phase - i) / 1.0) ** 1.5)


def spin_up(star, stop):
    """Five spinning comets, one per arm, speed up, hold, then slow right down."""
    pos = 0.0
    last = 0.0
    n = len(RING)
    for t in stop.frames(40):
        cycle = (t % 16) / 16
        speed = 1 + 17 * math.sin(math.pi * cycle) ** 2
        pos += (t - last) * speed
        last = t
        for p in RING:
            d = min(((pos + k * 5) - p) % n for k in range(5))
            star.set(p, (1 - d / 3) ** 1.5 if d < 3 else 0)
        star.set(CENTRE, smooth(speed / 18))
