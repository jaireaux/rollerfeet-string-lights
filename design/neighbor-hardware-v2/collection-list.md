# Neighbor kit collection list — 2026-11-30

Current design: ESP32-WROOM-32D on CZH-LABS D-1356 v1.0 carrier, one 50×70mm perfboard, tray v3 with four selected retaining caps, four buttons and two LEDs. This supersedes older XIAO and 20A-power-supply collection plans for this kit. Inventory presence does not mean packed, reserved or tested.

![Hardware layout](hardware-layout.png)

## Collect from existing stock

| Qty | Part | Inventory / notes |
|---|---|---|
| 1 | ESP32-WROOM-32D + D-1356 carrier | A9; built-in PCB antenna |
| 1 | 50×70mm perfboard | B1; owner-confirmed 46×66mm mounting-hole spacing |
| 1 | LM2596 buck converter | C10; set and measure 5.0V before connecting electronics |
| 1 | 100nF ceramic capacitor, marked 104 | G1, G-A top compartment 2; five seen; voltage rating unrecorded, verify suitable for 5V |
| 4 | Normally-open momentary buttons | G5, G-A top 4; stock present, remaining count pending. A1/A2/C3 panel alternatives: confirm momentary contacts. No latching switches. |
| 1 each | Green and yellow discrete LEDs | G3, G-A top 1; colors and remaining counts to verify. Yellow substitutes for suggested amber. |
| 1 | 12V/30A supply, owner model YK-360-12 | Existing SJHPRMXF supply, Amazon B09V7XF3Y6; actual dimensions still to verify |
| 1 | Insulated inline blade-fuse holder | Owner-confirmed, presently 20A fuse; dimensions/current/wire ratings to verify |
| 1 | VEVOR 17×13×7-inch enclosure | Ordered; listed interior 384×284×160mm; arrival / actual clearance pending |
| As needed | Power wire, signal wire, terminals, pigtails, glands, ties | B4/F6, B1 terminals, E6 glands, A7/A13 ties; select ratings/sizes and confirm quantities |

## Locate in the kit or obtain

- [ ] 1 × **74AHCT125N** DIP-14 buffer (not 74HC595 or a generic HC substitute).
- [ ] 1 × DIP-14 socket, 7.62mm row spacing.
- [ ] **1 × 330Ω** fixed resistor, pixel data series resistor.
- [ ] **1 × 10kΩ** fixed resistor, buffer input pull-down.
- [ ] **2 × 1kΩ** fixed resistors, one per indicator LED. Ordinary 1/4W resistors are sufficient.
- [ ] Confirm **four** working momentary switches and **one green + one yellow LED** in G5/G3. Factory pack quantities are not current stock counts.
- [ ] Internal panel / mounting brackets, LED bezels, insulated detachable leads and labels. G5 tactiles need mechanical support; outdoor-accessible parts require suitable weather sealing. No new panel CAD yet.
- [ ] Buck insulating spacers/fasteners, insulated terminal distribution, heat-shrink, cable ties and strain relief.
- [ ] Correctly sized main/branch fuses and spares; additional holders as required by distribution design. Existing 20A fuse is not automatically suitable.
- [ ] Micro-USB **data** cable; connector/data capability of existing E10 cable unconfirmed.
- [ ] Print tray v3 and its four selected caps from `../neighbor-d1356-tray-v3/tray-and-caps-one-plate.3mf` in PETG. Two perfboard B caps, two carrier A caps. Panel additions do not change this tray file.
- [ ] 12V pixel strings: one known-good 50-pixel string for bench work; three 50-pixel strings initial target, ownership/current measurements pending.
- [ ] Appropriate AC cord/strain relief, protective earth connection, terminal covers and mounting hardware; final mains assembly by a competent person.
- [ ] Suitable external power cable, connector pairs, sealed splices/gel boxes, end termination and mounting clips. Ratings and lengths depend on installation.

ELEGOO manifest lists 120 resistors, but no fixed values or remaining quantities are positively inventoried. Do not check off the four resistors above until identified. G4's 10k trimmer is not the fixed 10k resistor on this list.

## Wiring destinations

| Part | Wiring | Behavior |
|---|---|---|
| MODE button | GPIO32 → switch → GND | Short: next animation/local override; hold: rejoin show |
| LIGHTS button | GPIO33 → switch → GND | Short: logical off/on; hold: cycle brightness |
| RESET button | EN → switch → GND | Duplicates onboard reset |
| BOOT button | GPIO0, terminal **0** → switch → GND | Duplicates onboard boot; terminal D0 is different |
| Green POWER LED | Regulated 5V → 1kΩ → anode; cathode → GND | 5V rail present, not proof firmware is running |
| Yellow STATUS LED | GPIO25 → 1kΩ → anode; cathode → GND | Proposed steady: coordinated; slow blink: override; fast blink: disconnected |
| Pixel data | GPIO18 → buffer pin 2; pin 3 → 330Ω → pixel DATA | 10kΩ from pin 2 to GND |

MODE/LIGHTS need internal pull-ups and software debounce; no extra resistors for short internal button wiring. RESET/BOOT work in hardware. Hold BOOT, press/release RESET, then release BOOT to enter download mode. GPIO25/32/33 are planned free assignments; firmware changes remain pending.

All LED legs must be insulated. On common four-leg tactile switches, two legs on each side may already be connected: use a continuity check to choose contacts that join only while pressed. Test LED polarity rather than relying only on lead length of old parts. 1kΩ is a starting brightness value (roughly a few mA); verify visibility with the selected LEDs.

Buffer: pin 14 = 5V, pin 7 = GND, 100nF directly between these pins; channel 1 pin 1 (/OE) = GND. Disable unused channels by taking /OE pins 4,10,13 to 5V; unused input pins 5,9,12 to GND, unused output pins 6,8,11 left unconnected. Fixed-enabled channel may show startup transitions; no glitch-free startup guarantee. This is a wiring reference, not a hole-level solder map; verify package orientation before soldering.

Pixel +12V and its high-current return use insulated wires/distribution that bypass perfboard pads and carrier traces. Only low-current electronics power goes through appropriately rated board terminals. Protect reduced-gauge branches for their wire/connector ratings. Do not feed 12V into 5V/3V3/GPIO pins. Disconnect external 5V before powering from ordinary USB unless power isolation has been verified.

## Layout and validation limits

Perfboard holds buck, socketed buffer, bypass capacitor, four resistors and low-current terminals. Buttons and LED bodies mount on a separate internal panel, away from antenna, USB, retaining caps and fuse service access. The existing 50×25×24mm fuse-body reserve below the carrier is unchanged; actual fuse holder fit is pending. Arrangement is conceptual and must be dry-fitted with actual module and terminal footprints before soldering. No firmware, electrical bench test, physical panel design or new tray geometry is delivered by this revision.

Sources: [Espressif ESP32-DevKitC guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), [TI SN74AHCT125 datasheet](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf), [D-1356 carrier drawing](https://www.czh-labs.com/tmp/madeimg/datasheet/d-1356.pdf). Inventory read 2026-11-30 from retained Spare-Electronics-Inventory text.
