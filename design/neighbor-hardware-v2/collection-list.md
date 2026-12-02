# Neighbor kit collection list — 2026-11-30

Current design: ESP32-WROOM-32D on CZH-LABS D-1356 v1.0 carrier, one 50×70mm perfboard, tray v3 with four selected retaining caps, four buttons and two LEDs. Layout revision: two large side-mounted buttons, two small perfboard service buttons. This supersedes older XIAO and 20A-power-supply collection plans for this kit. Inventory presence does not mean packed, reserved or tested.

![Hardware layout](hardware-layout.png)

## Collect from existing stock

| Qty | Part | Inventory / notes |
|---|---|---|
| 1 | ESP32-WROOM-32D + D-1356 carrier | A9; built-in PCB antenna |
| 1 | 50×70mm perfboard | B1; owner-confirmed 46×66mm mounting-hole spacing |
| 1 | LM2596 buck converter | C10; set and measure 5.0V before connecting electronics |
| 1 | 100nF ceramic capacitor, marked 104 | G1, G-A top compartment 2; five seen; voltage rating unrecorded, verify suitable for 5V |
| 2 | Large normally-open momentary buttons for MODE / LIGHTS | C3, existing stock. Test the two selected switches individually; only two samples confirmed NO, the whole group is not classified. |
| 2 | Small tactile buttons for RESET / BOOT | G5, G-A top 4; quantity to confirm. Solder to perfboard with room to operate both together. |
| 1 each | Green and yellow discrete LEDs | G3, G-A top 1; colors and remaining counts to verify. Yellow substitutes for suggested amber. |
| 1 | 12V/30A supply, owner model YK-360-12 | Existing SJHPRMXF supply, Amazon B09V7XF3Y6; actual dimensions still to verify |
| 1 | Insulated inline blade-fuse holder | Owner-confirmed, presently 20A fuse; dimensions/current/wire ratings to verify |
| 1 | VEVOR 17×13×7-inch enclosure | Ordered; listed interior 384×284×160mm; arrival / actual clearance pending |
| As needed | Power wire, signal wire, terminals, pigtails, glands, ties | B4/F6, B1 terminals, E6 glands, A7/A13 ties; select ratings/sizes and confirm quantities |

## Locate in the kit or obtain

- [ ] 1 × **74AHCT125N** DIP-14 buffer (not 74HC595 or a generic HC substitute).
- [ ] 1 × DIP-14 socket, 7.62mm row spacing.
- [ ] **1 × 330Ω** fixed resistor, pixel data series resistor — B3 label seen; collect and verify.
- [ ] **1 × 10kΩ** fixed resistor, buffer input pull-down — B3 label seen; collect and verify.
- [ ] **2 × 1kΩ** fixed resistors, one per indicator LED — B3 label seen; confirm at least two remain. Ordinary 1/4W resistors are sufficient.
- [ ] Collect **two C3 large buttons**, **two G5 small buttons**, and **one green + one yellow LED** from G3. Verify contact behavior and remaining counts.
- [ ] Side-wall button adapters if gland holes are oversized: rigid PETG face washer and backing washer with a compressed TPU gasket (sheet EPDM/silicone preferred for dependable sealing). Confirm hole diameter, wall thickness, button barrel diameter/thread length and bezel dimensions before CAD. LED bezels, insulated detachable leads and labels also needed. No adapter CAD yet.
- [ ] Buck insulating spacers/fasteners, insulated terminal distribution, heat-shrink, cable ties and strain relief.
- [ ] Correctly sized main/branch fuses and spares; additional holders as required by distribution design. Existing 20A fuse is not automatically suitable.
- [ ] Micro-USB **data** cable; connector/data capability of existing E10 cable unconfirmed.
- [ ] Print tray v3 and its four selected caps from `../neighbor-d1356-tray-v3/tray-and-caps-one-plate.3mf` in PETG. Two perfboard B caps, two carrier A caps. Panel additions do not change this tray file.
- [ ] 12V pixel strings: one known-good 50-pixel string for bench work; three 50-pixel strings initial target, ownership/current measurements pending.
- [ ] Appropriate AC cord/strain relief, protective earth connection, terminal covers and mounting hardware; final mains assembly by a competent person.
- [ ] Suitable external power cable, connector pairs, sealed splices/gel boxes, end termination and mounting clips. Ratings and lengths depend on installation.

B3 is now confirmed as a repurposed resistor/passives box. Labels include 330, 1K and 10K; needed values are present in the photographed assortment, but individual resistance, count and condition remain to verify. The old connector-box manifest is not its current contents. G4's 10k trimmer is not the fixed 10k resistor.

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

Perfboard holds buck, socketed buffer, bypass capacitor, four resistors and low-current terminals. Large MODE and LIGHTS buttons mount on the case side, potentially using existing gland holes. Small RESET and BOOT tactiles mount on the perfboard near an accessible edge so both can be operated together; final component footprints must be dry-fitted. LED mounting positions remain to choose. Keep all controls clear of antenna, USB, retaining caps and fuse service access. The existing 50×25×24mm fuse-body reserve below the carrier is unchanged; actual fuse holder fit is pending. Arrangement is conceptual and must be dry-fitted with actual module and terminal footprints before soldering. No firmware, electrical bench test, physical panel design or new tray geometry is delivered by this revision.

Sources: [Espressif ESP32-DevKitC guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), [TI SN74AHCT125 datasheet](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf), [D-1356 carrier drawing](https://www.czh-labs.com/tmp/madeimg/datasheet/d-1356.pdf). Inventory read 2026-11-30 from retained Spare-Electronics-Inventory text.


## Oversized gland-hole sealing concept — 2026-11-30

Outside → rigid face washer / adapter → compressed gasket → case wall → rigid backing washer → button retaining nut. Center the button barrel through this stack; its bezel and supplied seal must seal against the adapter too. The adapter spans the oversized hole, the backing washer supports pressing loads, and a locating shoulder can keep the assembly centered. Preserve enough button thread engagement and stay within its specified mounting thickness. TPU alone is not the preferred load-bearing flange.

A dense, smooth TPU gasket is a reasonable prototype, but printed seams/pores and long-term compression may leak; do not claim an IP rating. Prefer a continuous sheet EPDM/silicone gasket for the final weather seal. Compatible neutral-cure outdoor silicone can be supplementary at fixed seams; do not glue the actuator or rely on sealant as the fastener. Follow the sealant maker's material-compatibility and cure instructions. An unsealed button still admits water through its actuator even if its mounting hole is sealed; use a verified sealed button or suitable boot. Test empty, unpowered enclosure for rain ingress, then dry and inspect before electronics installation. Keep unused holes plugged and necessary cable glands installed.

Weather-sealing sources: [Prusa watertight-print guidance](https://help.prusa3d.com/article/watertight-prints_112324), [APEM sealed momentary pushbuttons](https://www.apem.com/panel-switches/pushbutton-switches/ip-momentary). Adapter construction above is a design recommendation, not a manufacturer-certified assembly.


## Selected power-control additions — 2026-11-30

Collect H1 generic Wi-Fi smart switch (AC90–250V50/60Hz,16A label); proposed upstream AC supply control, exact model/inrush compatibility and app/local protocol unverified. No mains wiring shown in existing visual guide.

Collect D3 metal ring/power-symbol button with five-wire harness, markedLED12V. Owner confirms **latching**. Preferred LIGHTS selector replaces the C3 momentary LIGHTS button: maintained pressed=enabled/released=software off after contact verification. MODE remains one momentary C3; RESET/BOOT remain two G5. Delete the old hold-LIGHTS-to-dim action; use web brightness. Firmware must handle maintained input/startup and define web-control precedence.

Owner listings checked in LNM Chrome: B07FVQ2RNN is16mm blue-symbol type; B01L4EAM44 and B01L4EAMYY are WerFamily22mm red/blue ring+symbol types. Photo likely22mm, exact variant not confirmed.22mm specs list25mm head and12V15mA lamp; seller IP67 claim qualified by explicit splash-resistant/not-submersible warning. Verify barrel size, O-ring and actual contacts. Keep rear dry. Lamp separate from3.3V GPIO; never directly connect12V toGPIO. Ring could indicate12V present after lamp verification; green5V and yellowSTATUS remain. Existing visual diagram predates these additions: its momentary LIGHTS illustration is superseded; no smart-switch or12V-ring pinout provided yet.

## Final close-up/hole notes — 2026-12-01

Metal LIGHTS button photo labels indicate1–2 NC and3–4 NO: use3→GND,4→GPIO33 after continuity confirmation; prior genericCOM/NO assumption superseded. Lamp+/− separately marked12V; do not connect toGPIO. MODE listing B075VBWFM6 identifies CylewetCYT1092 with12mm mounting thread; earlier7mm recommendation was wrong for this model. Start12mm hole/test fit (15/32in≈11.91mm is slightly undersize;1/2in=12.7mm looser). E6 gland label smallestPG7,3–6.5mm cableOD;1/2in≈12.7mm practical clearance hole. No confirmed3-conductor jacketed cable in current inventory. Do not rely on heatshrink build-up over a loose wire for gland sealing/grip. Cable tie/slack loop protects internal solder joints.
