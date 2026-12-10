"""
Where everything is on the star.

LEDs are numbered by *position*, not by GPIO pin. Positions 0 to 24 run clockwise round the
outline of the star, starting at the top tip. Position 25 is the LED in the centre.
"""

# GPIO (BCM) pin for each position. Position 25 (the centre) is GPIO 2.
PINS = [8, 7, 12, 21, 20, 16, 26, 19, 13, 6, 5, 11, 9, 10, 22, 27, 17, 4, 3, 14, 23, 18, 15, 24, 25, 2]

RING = list(range(25))         # the outline, clockwise from the top tip
CENTRE = 25
ALL = RING + [CENTRE]

# Each of the five arms has five LEDs, with the tip in the middle. Arms run clockwise from the top.
TIPS = [0, 5, 10, 15, 20]
ARMS = [[(tip + d) % 25 for d in (-2, -1, 0, 1, 2)] for tip in TIPS]

# The LEDs either side of each tip are the "outer pair"; the next two, nearest the inner corners of
# the star, are the "inner pair".
OUTER_PAIRS = sorted((tip + d) % 25 for tip in TIPS for d in (-1, 1))
INNER_PAIRS = sorted((tip + d) % 25 for tip in TIPS for d in (-2, 2))

# From the middle outwards: centre, inner pairs, outer pairs, tips.
RINGS = [[CENTRE], INNER_PAIRS, OUTER_PAIRS, TIPS]
