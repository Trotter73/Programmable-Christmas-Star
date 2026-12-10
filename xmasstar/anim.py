from xmasstar.layout import RING


def trail(star, pos, length, direction=1, peak=1.0):
    """
    Light a comet on the outline: its head at (fractional) position `pos` with a fading tail of
    `length` LEDs behind it. direction=1 moves clockwise, -1 anticlockwise. Leaves the centre alone.
    """
    n = len(RING)
    for p in RING:
        d = ((pos - p) * direction) % n
        star.set(p, peak * (1 - d / length) ** 1.5 if d < length else 0)


def smooth(x):
    """Ease a number from 0 to 1 (values outside are clamped)."""
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)
