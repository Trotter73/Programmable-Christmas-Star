#!/usr/bin/env python3
"""
Check the star's wiring and layout by lighting LEDs in a known order.

    python3 identify.py --order     walk round the outline clockwise from the top tip, then the centre
    python3 identify.py --arms      light the five arms one at a time (clockwise from the top)
    python3 identify.py --rings     light the rings from the centre out: centre, inner pairs, outer pairs, tips
    python3 identify.py --pins      print the position to GPIO pin table
    python3 identify.py --all       light everything

Press Ctrl+C to stop.
"""
import argparse
import sys

from xmasstar.control import Control, Shutdown
from xmasstar.layout import ALL, ARMS, CENTRE, PINS, RING, RINGS
from xmasstar.star import Star


def main(argv=None, pin_factory=None):
    parser = argparse.ArgumentParser(description="Identify the star's LEDs")
    group = parser.add_mutually_exclusive_group(required=True)
    for name in ("order", "arms", "rings", "pins", "all"):
        group.add_argument("--" + name, action="store_true")
    parser.add_argument("--delay", type=float, default=0.6, help="seconds per step (default 0.6)")
    args = parser.parse_args(argv)

    if args.pins:
        for pos in ALL:
            print("position %2d%s  GPIO %d" % (pos, " (centre)" if pos == CENTRE else "         ", PINS[pos]))
        return 0

    shutdown = Shutdown()
    shutdown.install_signal_handlers()
    stop = Control(shutdown)
    try:
        star = Star(pin_factory)
    except Exception as e:
        print("Could not set up the GPIO pins: %s" % e, file=sys.stderr)
        return 1
    try:
        if args.all:
            star.fill(1)
            while stop.sleep(0.5):
                pass
        else:
            groups = ([[p] for p in RING] + [[CENTRE]] if args.order
                      else ARMS if args.arms else RINGS)
            while not stop():
                for g in groups:
                    star.off()
                    star.set_many(g, 1)
                    print("lit positions", g, flush=True)
                    if not stop.sleep(args.delay):
                        break
                star.off()
                stop.sleep(1.0)
    except KeyboardInterrupt:
        pass
    finally:
        star.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
