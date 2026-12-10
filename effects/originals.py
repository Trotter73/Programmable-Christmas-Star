"""
The patterns from the original example scripts, rewritten so they stop promptly when asked to.

Credits: the ModMyPi examples (steady, in_out, random_glow, twinkle, slow_walk, breathe), pezholio
(track), philrandal (track_back_and_forth and the star2 patterns: ripple_fill, arm_fill,
group_flash, grow_shrink) and ajgbarnes (snake, marching).
"""
import math
import random

from xmasstar.anim import smooth
from xmasstar.layout import ALL, ARMS, CENTRE, INNER_PAIRS, OUTER_PAIRS, RING, RINGS, TIPS


def steady(star, stop):
    """Everything on, glowing very gently."""
    for t in stop.frames(20):
        star.fill(0.85 + 0.15 * math.sin(2 * math.pi * t / 6))


def track(star, stop):
    """Fill the outline one LED at a time, flash the centre, then empty it again."""
    for p in RING:
        star.set(p, 1)
        if not stop.sleep(0.2):
            return
    for _ in range(5):
        star.set(CENTRE, 1)
        if not stop.sleep(0.2):
            return
        star.set(CENTRE, 0)
        if not stop.sleep(0.2):
            return
    for p in RING:
        star.set(p, 0)
        if not stop.sleep(0.2):
            return


def track_back_and_forth(star, stop):
    """Fill and empty the outline clockwise, then again anticlockwise."""
    for order in (RING, RING[::-1]):
        for level in (1, 0):
            for p in order:
                star.set(p, level)
                if not stop.sleep(0.1):
                    return
        if not stop.sleep(0.4):
            return


def snake(star, stop):
    """A snake of five LEDs chases round the outline while the centre pulses."""
    pos = 0
    n = len(RING)
    next_step = 0.0
    for t in stop.frames(30):
        if t >= next_step:
            next_step = t + 0.2
            pos = (pos + 1) % n
            for p in RING:
                star.set(p, 0.6 if (pos - p) % n < 5 else 0)
        star.set(CENTRE, 0.5 + 0.5 * math.sin(2 * math.pi * t / 2))


def marching(star, stop):
    """Every fifth LED lit, marching round the outline."""
    step = 0
    while True:
        for p in RING:
            star.set(p, 0.8 if (p - step) % 5 == 0 else 0)
        star.set(CENTRE, 0.8 if step % 2 == 0 else 0)
        step += 1
        if not stop.sleep(0.2):
            return


def slow_walk(star, stop):
    """One LED walks round the outline, getting faster and faster, then the centre blinks."""
    while True:
        step, p = 0.5, 0
        while step > 0.01:
            star.set_many(RING, 0)
            star.set(p, 1)
            if not stop.sleep(step):
                return
            p = (p + 1) % len(RING)
            step *= 0.95
        star.set_many(RING, 0)
        for _ in range(5):
            star.set(CENTRE, 1)
            if not stop.sleep(0.15):
                return
            star.set(CENTRE, 0)
            if not stop.sleep(0.15):
                return


def random_glow(star, stop):
    """Every LED drifts randomly between dim and bright."""
    level = {p: random.random() for p in ALL}
    target = dict(level)
    for _ in stop.frames(30):
        for p in ALL:
            if random.random() < 0.03:
                target[p] = random.choice((0.0, 0.25, 0.5, 0.75, 1.0))
            level[p] += (target[p] - level[p]) * 0.15
            star.set(p, level[p])


def twinkle(star, stop):
    """Each LED softly fades up and down on its own, at random."""
    start = {p: random.uniform(0, 3) for p in ALL}
    length = {p: random.uniform(1.2, 2.5) for p in ALL}
    for t in stop.frames(30):
        for p in ALL:
            x = (t - start[p]) / length[p]
            if x < 0:
                star.set(p, 0)
            elif x < 1:
                star.set(p, math.sin(math.pi * x))
            else:
                star.set(p, 0)
                start[p] = t + random.uniform(0.2, 3)
                length[p] = random.uniform(1.2, 2.5)


def in_out(star, stop):
    """The centre and the outline take turns, fading in and out."""
    for t in stop.frames(30):
        x = 0.5 + 0.5 * math.sin(2 * math.pi * t / 3)
        star.set(CENTRE, x)
        star.set_many(RING, 1 - x)


def breathe(star, stop):
    """The whole star slowly breathes in and out."""
    for t in stop.frames(30):
        star.fill(0.5 - 0.5 * math.cos(2 * math.pi * t / 4))


def ripple_fill(star, stop):
    """Rings of light spread out from the centre and stay lit, then switch off from the middle outwards."""
    for level in (1, 0):
        for ring in RINGS:
            star.set_many(ring, level)
            if not stop.sleep(0.35):
                return
        if not stop.sleep(0.6):
            return
    for level in (1, 0):
        for ring in reversed(RINGS):
            star.set_many(ring, level)
            if not stop.sleep(0.35):
                return
        if not stop.sleep(0.6):
            return


def arm_fill(star, stop):
    """The five arms light up one after another clockwise, then switch off the same way."""
    for level in (1, 0):
        for arm in ARMS:
            star.set_many(arm, level)
            if not stop.sleep(0.4):
                return
        star.set(CENTRE, 1 - level)
        if not stop.sleep(0.6):
            return


def group_flash(star, stop):
    """Groups of LEDs flash in turn: the tips, the outer pairs, the inner pairs, then the centre."""
    for group in (TIPS, OUTER_PAIRS, INNER_PAIRS, [CENTRE]):
        for _ in range(4):
            star.set_many(group, 1)
            if not stop.sleep(0.15):
                return
            star.set_many(group, 0)
            if not stop.sleep(0.15):
                return
        if not stop.sleep(0.2):
            return


def grow_shrink(star, stop):
    """The star smoothly grows from the centre out to the tips and shrinks back."""
    for t in stop.frames(30):
        phase = 0.5 - 0.5 * math.cos(2 * math.pi * t / 5)   # 0 to 1 and back
        for i, ring in enumerate(RINGS):
            star.set_many(ring, smooth(phase * (len(RINGS) + 0.5) - i))
