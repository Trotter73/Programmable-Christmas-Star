# Programmable Christmas Tree Star

![banner](github_star.png)

Bring some Raspberry Pi based festive cheer to your Christmas with the ModMyPi
[Christmas Star](https://www.modmypi.com/raspberry-pi-christmas-tree-star).

This program runs a shuffled show of 22 patterns on the star's 26 LEDs. A small web page lets you choose
when the star is lit, how bright it is, and which patterns are in the shuffle. It starts at boot as a
service and shuts down cleanly (LEDs off, GPIO pins released) when it is stopped.

## Install

```
sudo apt install python3-gpiozero
git clone https://github.com/philrandal/Programmable-Christmas-Star
cd Programmable-Christmas-Star
python3 main.py
```

Your user needs to be in the `gpio` group (the default `pi` user is). Press Ctrl+C to stop.

The star is wired to GPIO pins 2 to 27, so nothing else should be using them.

## Running it

```
python3 main.py                  the full thing: schedule, shuffle and web page on port 8080
python3 main.py --effect radar   run one pattern until you press Ctrl+C (no schedule, no web page)
python3 main.py --list           list the patterns
python3 main.py --no-web         no web page (the schedule still applies)
python3 main.py --port 8000      use a different port
```

### The web page

Open `http://<the Pi's address>:8080/` from a phone or computer on your network. You can set:

* **When**: follow the active periods, always on, or always off.
* **Active periods**: up to four start and end times a day (for example 07:00 to 08:30 and 17:00 to 23:00).
  A period may run past midnight. Outside them the star is dark.
* **Brightness**, and an optional gentle dim over the last few minutes of each period.
* **Patterns**: shuffle them, show just one, choose which ones are in the shuffle, and how long each one runs.
* **Skip to next pattern**.

Changes apply immediately and are saved to `schedule.json`, so they survive a reboot. The page has no
password, so only use it on your home network and don't expose the port to the internet.
`http://<address>:8080/api/status` shows the current state as JSON.

## Starting at boot

Run the installer from the folder you cloned, as your normal user (it uses `sudo` itself):

```bash
./install-service.sh
```

It fills in your username and the folder path in `star.service`, installs it as a systemd service and starts it, so it
also runs at every boot. Nothing else needs editing. The user must be in the `gpio` group (the default Raspberry Pi OS
user is).

Check on it with `systemctl status star` or `journalctl -u star -f`, restart it with `sudo systemctl restart star`
and stop it with `sudo systemctl stop star` (the LEDs go off and the pins are released).

If you already start it another way (a crontab `@reboot` line, `rc.local`, or a service you set up by hand), remove that
first so two copies don't fight over the pins. The installer stops with a message if it finds another service that runs
the same `main.py`.

You don't need cron or `rc.local`: use the active periods on the web page to choose when it is lit.

To install it by hand instead, edit `User=`, `WorkingDirectory=` and `ExecStart=` in `star.service`, copy it to
`/etc/systemd/system/`, then run `sudo systemctl daemon-reload` and `sudo systemctl enable --now star`.

### Flickering?

The LEDs are dimmed with software PWM, which can flicker slightly when the Pi is busy. If you see this,
install and start the pigpio daemon, then uncomment the `GPIOZERO_PIN_FACTORY=pigpio` line (and the two
`pigpiod` lines) in `star.service`:

```
sudo apt install pigpio python3-pigpio
sudo systemctl enable --now pigpiod
```

Only do this if `pigpiod` is installed and running, otherwise the service won't start. pigpio is not
available on the Pi 5.

## The patterns

Run `python3 main.py --list` for the full list with descriptions. The ones from the original examples
(rewritten so they stop promptly) are `steady`, `track`, `track_back_and_forth`, `snake`, `marching`,
`slow_walk`, `random_glow`, `twinkle`, `in_out`, `breathe`, `ripple_fill`, `arm_fill`, `group_flash` and
`grow_shrink`. New ones are `shooting_star`, `radar`, `arms_sweep`, `heartbeat`, `candlelight`, `sparkle`,
`pulse_rings` and `spin_up`.

### Adding your own

Every pattern is a function in `effects/`. It is given the star and a `stop` helper:

```python
import math
from xmasstar.layout import RING, CENTRE

def my_pattern(star, stop):
    """One line describing it (shown by --list)."""
    for t in stop.frames(30):                 # 30 times a second, until it is time to stop
        star.set_many(RING, 0.5 + 0.5 * math.sin(t))
        star.set(CENTRE, 1)
```

Then add it to the list in `effects/__init__.py`. Use `stop.sleep(seconds)` instead of `time.sleep`
(it returns `False` when the pattern should finish), and brightness values are from 0 to 1.

## Checking the wiring

`identify.py` lights LEDs in a known order, which is handy for checking the layout:

```
python3 identify.py --order    walk clockwise round the outline from the top tip, then the centre
python3 identify.py --arms     the five arms, clockwise from the top
python3 identify.py --rings    centre, inner pairs, outer pairs, tips
python3 identify.py --pins     the table of position numbers and GPIO pins
python3 identify.py --all
```

LEDs are numbered by position: 0 to 24 run clockwise round the outline starting at the top tip, and 25
is the centre LED (GPIO 2). `xmasstar/layout.py` has the full map, and the arms, tips and rings.

## Files

| Path | What it is |
| --- | --- |
| `main.py` | the program |
| `identify.py` | wiring check |
| `effects/` | the patterns |
| `xmasstar/` | driver, layout, schedule, web page and the loop that runs the patterns |
| `star.service` | systemd service |

The older scripts (`star.py`, `star2.py`, the `track`, `chasing`, `twinkle` and similar example scripts,
and Star Commander) have been replaced by the above: their patterns are now selectable on the web page.
The Cheerlights examples and the advent calendar pattern have been removed.

## Credits

Original star library and examples by [ModMyPi](https://www.modmypi.com/). Patterns by pezholio
(`track`), philrandal (`track_back_and_forth` and the patterns from `star2.py`: `ripple_fill`, `arm_fill`,
`group_flash`, `grow_shrink`) and ajgbarnes (`snake`, `marching`). Merry Christmas!

Phil Randal
