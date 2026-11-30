# Visual wiring guide — neighbor kit

2026-11-30. Illustrated companion to the exact terminal/pin reference in [wiring-reference.md](wiring-reference.md).

![Visual wiring guide](visual-wiring-guide.png)

Read in order: 1 power, 2 buffer, 3 buttons and indicators. Terminal positions and footprints are simplified; read actual component labels rather than copying positions. The selected buffer is **74AHCT125N** (the rendered chip marking is imperfect). Buffer unused-channel wires are omitted from the picture and must be connected as listed. Colored wires that cross without a marked junction are separate insulated wires. Perfboard holes are not connected internally: make every required connection with insulated wires or deliberate solder links. The small-button drawing illustrates function, not guaranteed leg pairing; check the actual switches.

The sheet shows DC wiring only, not AC mains connections or a hole-by-hole soldering plan. Firmware controls/status are still pending. Use the existing hardware-v2 collection list for quantities and inventory locations. New drawing does not change the tray.

Revision: LIGHTS is now the metal illuminated latching button, with verified COM/NO contacts toGND/GPIO33 respectively. Pressed enables lights; released requests software off with ESP32 still powered. Ring-lamp circuit and actual terminal/harness mapping remain pending; dashed leads in revised picture are not completed wiring instructions. MODE remains momentary.
