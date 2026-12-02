# Neighbor kit — corrected five-band wiring guide

2026-11-30. Current guide rebuilt with precise vector components so all four blue-body resistors have exactly five bands. Replaces the generated illustration whose small bands remained unreliable.

![Corrected wiring guide](visual-wiring-guide.png)

Read1 power,2 buffer,3 controls. Terminal positions and footprints are simplified; use actual labels. Chip is74AHCT125N. Unused-channel wires omitted visually and listed explicitly. Crossings without dots are separate insulated wires. Perfboard holes are not internally connected. See [exact wiring reference](wiring-reference.md).

Resistors:330Ω orange-orange-black-black-brown;1kΩ brown-black-black-brown-brown (two);10kΩ brown-black-black-red-brown. Brown fifth bands illustrate1% tolerance, not owner-confirmed tolerance. Body color alone does not establish tolerance. Enlarged legend uses the identical resistor drawing routine as in-circuit components.

LIGHTS is maintained, software off with ESP32 powered; use marked3–4 NO pair after continuity check; lamp polarity follows actual+/− markings.12V ring separate/pending. MODE momentary. Firmware support pending. No mains wiring or hole-by-hole solder plan.

Editable source:precise-wiring-guide.svg. Regenerate using build_precise_guide.py then rsvg-convert. Check actual parts, polarity, contacts and measured5V before assembly. No new tray geometry.

Photo update: section4 adds the upper3-position pixel output and lower2-position12V input blocks. Positions match photo IMG_7185.HEIC; signal assignments proposed, hidden wiring not verified. Insulated current-rated underside wires carry pixel power; terminal ratings still pending.

2026-12-01 close-up correction: switch pair3–4 replaces generic COM/NO labels in current diagram;1–2 unused. Confirm3–4 closes only when latched.
