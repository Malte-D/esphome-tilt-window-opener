---
description: >-
  Motorise an ordinary tilt-and-turn window with two 3D-printed units, two 12 V servos and an
  ESP8266 running ESPHome. It tilts the window open and closed from Home Assistant.
image: /docs/images/social-preview.png
---

<!-- Built by tools/site/build_site.py: each "readme:" line below is replaced with the
     matching "site:" section of README.md, and repository links point to GitHub. -->

<!-- readme:intro -->

## Install the firmware

Connect the Wemos D1 mini via USB and click the button below to install the pre-built firmware
directly from the browser (Chrome or Edge). After flashing, enter your Wi-Fi credentials; Home
Assistant will then discover the device. Calibrate the servo positions as described in the
[README](README.md#calibration).

<esp-web-install-button manifest="./manifest.json"></esp-web-install-button>

<script type="module" src="https://unpkg.com/esp-web-tools@9/dist/web/install-button.js?module"></script>

<!-- readme:features -->

<!-- readme:how-it-works -->

## Build your own

- [Parts list](README.md#what-you-need): window requirements, printed parts, electronics and hardware
- [Assembly guide](docs/assembly.md) with exploded views, wiring and calibration
- [Printed parts](print-files) as STEP and 3MF files
- [PCB](pcb/README.md): Gerber files, schematic and board
- [ESPHome configuration](window-actuator-template-esp8266.yaml) of the firmware
