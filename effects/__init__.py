"""
Every effect is a function `effect(star, stop)`. It should run until `stop()` is true (or `stop.sleep()`
returns False) and then return. Add new ones to EFFECTS below: the name is what shows on the web page
and in schedule.json, and the first line of the docstring is shown by `python3 main.py --list`.
"""
from effects.new import (arms_sweep, candlelight, heartbeat, pulse_rings, radar, shooting_star, sparkle,
                         spin_up)
from effects.originals import (arm_fill, breathe, group_flash, grow_shrink, in_out, marching, random_glow,
                               ripple_fill, slow_walk, snake, steady, track, track_back_and_forth, twinkle)

EFFECTS = {f.__name__: f for f in [
    # from the original examples
    steady, track, track_back_and_forth, snake, marching, slow_walk, random_glow, twinkle, in_out,
    breathe, ripple_fill, arm_fill, group_flash, grow_shrink,
    # new
    shooting_star, radar, arms_sweep, heartbeat, candlelight, sparkle, pulse_rings, spin_up,
]}
