---
description: >-
  Motorise an ordinary tilt-and-turn window with two 3D-printed units, two 12 V servos and an
  ESP8266 running ESPHome. It tilts the window open and closed from Home Assistant.
image: /docs/images/social-preview.png
---

<!-- Built by tools/site/build_site.py: each "readme:" line below is replaced with the
     matching "site:" section of README.md, and repository links point to GitHub. -->

{% raw %}
Motorise an ordinary **tilt-and-turn window** (German: *Dreh-Kipp-Fenster*) with two
3D-printed units, two 12 V servos (DSSERVO DS51150, 150 kg·cm) and an ESP8266 running [ESPHome](https://esphome.io).
The window shows up in Home Assistant as a `cover` and can be tilted open and closed
again, including turning the handle. No drilling: the handle unit uses the original
handle screws and the top unit is hot-glued.

<p align="center">
  <img src="docs/media/demo.webp" width="540" alt="Animation: the handle servo turns the handle to tilt, then the arm servo pushes the sash open" />
  <br/>
  <sub>Rendered animation. The inset shows the handle unit cut open, then the linkage at the top of the sash.
  <a href="docs/media/demo.mp4">Full resolution video</a></sub>
</p>
{% endraw %}

## Install the firmware

Connect the Wemos D1 mini via USB and click the button below to install the pre-built firmware
directly from the browser (Chrome or Edge). After flashing, enter your Wi-Fi credentials; Home
Assistant will then discover the device. Calibrate the servo positions as described in the
[README](https://github.com/Malte-D/esphome-tilt-window-opener#calibration).

<esp-web-install-button manifest="./manifest.json"></esp-web-install-button>

<script type="module" src="https://unpkg.com/esp-web-tools@9/dist/web/install-button.js?module"></script>

{% raw %}
## Features

- Tilts the window open and closes it again from Home Assistant (`cover` entity, device class `window`)
- Turns the handle by itself: closed ↔ tilt, plus a "fully open" (turn) position
- Servo power is switched by a relay only while something moves: no humming or holding current when idle
- Maintenance mode to calibrate every end position from Home Assistant; values are stored on the device
- Bayonet quick release in the linkage, so the window can still be opened completely by hand
- Hot glue on the top unit doubles as a breakaway point if something jams
- Firmware can be flashed from the browser (ESP Web Tools) and adopted in the ESPHome dashboard
{% endraw %}

{% raw %}
## How it works

The opener consists of two units on the sash, connected by a servo cable:

| | Handle unit | Top unit |
|---|---|---|
| Replaces / sits on | the window handle | the top rail of the sash |
| Servo | DS51150, 150 kg·cm, 12 V, **270° version** | DS51150, 150 kg·cm, 12 V, 180° or 270° version |
| Moves | the 7 mm square spindle of the window gear | an 80 mm arm, linked to a pivot glued into the corner between frame and lintel |
| Also contains | the [PCB](https://github.com/Malte-D/esphome-tilt-window-opener/blob/main/pcb/README.md) (Wemos D1 mini, relay, 5 V step-down converter) | – |

The original handle is removed. A short 7 mm square spindle goes from the window gear into
the **ServoHornAdapter**, which is screwed onto the servo horn on the same axis, so the servo
turns the spindle directly, like a hand on the handle. The handle servo is the 270° version of the DS51150:
the handle only needs 180°, the rest is margin for adjusting the end positions in software.

At the top, the servo arm and a short coupler with two rod ends (uniball joints) form a linkage
to a fixed pivot. When the arm swings round, it pushes the top of the sash into the room, and the
window tilts. The coupler is a printed bayonet, so the window can be disconnected from the arm
and opened completely by hand.

Sequence (see [`window-actuator-template-esp8266.yaml`](https://github.com/Malte-D/esphome-tilt-window-opener/blob/main/window-actuator-template-esp8266.yaml)):

| Open | Close |
|---|---|
| 1. Relay on (servo power) | 1. Relay on |
| 2. Handle servo → tilt position (3 s) | 2. Arm servo → closed position (2 s) |
| 3. Arm servo → open position (2 s) | 3. Handle servo → closed position (3 s) |
| 4. Relay off | 4. Relay off |
{% endraw %}

## Build your own

- [Parts list](https://github.com/Malte-D/esphome-tilt-window-opener#what-you-need): window requirements, printed parts, electronics and hardware
- [Assembly guide](https://github.com/Malte-D/esphome-tilt-window-opener/blob/main/docs/assembly.md) with exploded views, wiring and calibration
- [Printed parts](https://github.com/Malte-D/esphome-tilt-window-opener/tree/main/print-files) as STEP and 3MF files
- [PCB](https://github.com/Malte-D/esphome-tilt-window-opener/blob/main/pcb/README.md): Gerber files, schematic and board
- [ESPHome configuration](https://github.com/Malte-D/esphome-tilt-window-opener/blob/main/window-actuator-template-esp8266.yaml) of the firmware
