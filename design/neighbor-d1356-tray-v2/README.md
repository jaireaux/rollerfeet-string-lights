# Neighbor ESP32 carrier tray v2 — 2026-11-29

Selected controller: existing ESP32-WROOM-32D development board on CZH-LABS D-1356 v1.0 screw-terminal carrier. This replaces the XIAO in the neighbor kit only. Firmware port and first USB installation remain pending.

## Branch-fuse addition

Reserved a 50 × 25 × 24 mm holder-body envelope on the floor beneath the controller, at x=67..92, y=15..65 mm. Four 3 × 5 mm floor slots accept two cable ties around an insulated inline blade-fuse holder. Holder body only: allow extra room for leads and opening the cover; lift the removable controller carrier to service the fuse. No fuse-holder model has been selected or dimensionally confirmed. Do not treat this as a guaranteed fit for every inline holder. Envelope collision checks against tray and corner posts passed. Finger holes and board positions are unchanged; the v1 fit tester still applies. Use the new v2 full tray instead of v1.

The full retained 77-entry component inventory was checked on 2026-11-29: no identified fuse holder or blade-fuse stock. Unidentified parts may still conceal one. A9 is the existing ESP32/carrier, E10 a legacy USB cable (small connector/data capability to verify); A7/A13 cable ties are available with dimensions unconfirmed.

The ESP32-WROOM-32D has an integrated PCB antenna and no antenna extension connector. An external-antenna solution needs a development board with an antenna-connector module such as WROOM-32U/32UE, verified against this carrier's pin layout, plus the matching 2.4 GHz antenna/pigtail. No antenna swap or trace modification has been performed. Reference: https://documentation.espressif.com/esp32-wroom-32d_esp32-wroom-32u_datasheet_en.html .

## Print first

Print `d1356-perfboard-fit-test.3mf` first, flat face down, PETG, 0.20 mm layers, 4 walls, 20–25% infill, no supports. Confirm both boards drop onto their pegs without force and solder joints clear the pads. Then print `d1356-mounting-tray.3mf` with the same settings. 3MF contains geometry, not a saved printer/material profile. STEP and STL alternatives are in `parts`.

Full tray: 159 × 79.5 × 49 mm. Floor 3 mm; board underside at 45 mm gives 42 mm (1.65 inches) clearance before protruding solder leads. Open-top wire passage is 41 mm wide and 14 mm deep below the boards. Four 22 mm finger-access holes. USB/front and antenna/rear notches. Open internal mounting tray, not a weatherproof enclosure; verify internal enclosure dimensions and ventilation.

## Mount geometry

Manufacturer bare carrier: 90 × 72.5 × 1.6 mm, four 3.2 mm holes at 84 × 66.5 mm centers, 3 mm edge offsets. Four 5.6 mm diameter corner pads with 2.6 mm locating pegs support only clear corner areas. No broad support under the solder fields in the supplied underside photo. Pegs locate but do not lock the board down; external cable strain relief remains necessary.

Right perfboard: 50 × 70 mm, retained 46 × 66 mm trial peg spacing from the user's last request; 2.2 mm pegs. This pattern is not a universal perfboard standard and has not yet been physically confirmed. Perimeter support interrupted for the interboard wire passage.

Source: [CZH-LABS carrier](https://czh-labs.com/products/screw-terminal-block-breakout-module-board-for-esp32-devkitc), [manufacturer D-1356 drawing](https://www.czh-labs.com/tmp/madeimg/datasheet/d-1356.pdf), bare-board page 4; distinguish from the larger DIN-rail variant on page 3.

## Remaining perfboard parts

- LM2596 buck on insulating spacers; 12 V input, measured 5.0 V output.
- 74AHCT125N in DIP-14 socket; 100 nF ceramic decoupling capacitor.
- 10 kΩ input pull-down and 330 Ω series data resistor.
- Two-way power input and three-way pixel output terminals with verified wire/current ratings.
- Common ground; proposed GPIO18 feeds buffer input. Wire output enable and unused buffer inputs deliberately; placement illustration is not a pin-level soldering guide.

Pixel +12 V distribution uses fused, insulated wire bypasses, not controller traces or perfboard pads. Only regulated 5 V powers the controller and buffer. Fuse and cable sizes must follow measured string load and component ratings; the illustration's fuse example is not a selected fuse value. Keep the ESP32 antenna clear. The earlier v1 illustration is a functional placement concept; the fuse now sits inside beneath the carrier. See fuse-placement.svg for the new floor layout; terminal label positions and decorative tray details are not manufacturing coordinates. CAD/STEP/3MF defines the actual tray.

## Validation

FreeCAD: one valid solid per part, closed meshes, board-envelope and interboard wire-passage collision checks passed. The revised full-tray 3MF imported and rendered successfully in Bambu Studio; fit-test geometry is unchanged from v1. Physical fit, strength, temperatures and electrical function remain to test. No production firmware or installation changed.

`build_tray.py` regenerates STEP/STL and plain XML sources; package 3MF only with the Portable Compression helper. `validation.json` records dimensions and geometric checks.
