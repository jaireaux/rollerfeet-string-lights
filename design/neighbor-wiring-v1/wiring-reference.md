# Neighbor kit — wiring reference

2026-11-30. Companion to the illustrated wiring guide. Actual terminal labels take precedence over simplified component positions. No mains wiring is shown.

## Wiring destinations

| Part | Wiring | Behavior |
|---|---|---|
| MODE button | GPIO32 → switch → GND | Short: next animation/local override; hold: rejoin show |
| Illuminated latching LIGHTS button | GPIO33 → terminal4; terminal3 → GND; marked1–2 pair unused; confirm3–4 continuity | Maintained pressed: lights enabled; released: software off. ESP32 stays powered. |
| RESET button | EN → switch → GND | Duplicates onboard reset |
| BOOT button | GPIO0, terminal **0** → switch → GND | Duplicates onboard boot; terminal D0 is different |
| Green POWER LED | Regulated 5V → 1kΩ → anode; cathode → GND | 5V rail present, not proof firmware is running |
| Yellow STATUS LED | GPIO25 → 1kΩ → anode; cathode → GND | Proposed steady: coordinated; slow blink: override; fast blink: disconnected |
| Pixel data | GPIO18 → buffer pin 2; pin 3 → 330Ω → pixel DATA | 10kΩ from pin 2 to GND |

MODE/LIGHTS need internal pull-ups and software debounce; LIGHTS is a maintained input read at startup and on changes, not a toggle-on-each-edge action; no extra resistors for short internal button wiring. RESET/BOOT work in hardware. Hold BOOT, press/release RESET, then release BOOT to enter download mode. GPIO25/32/33 are planned free assignments; firmware changes remain pending.

All LED legs must be insulated. On common four-leg tactile switches, two legs on each side may already be connected: use a continuity check to choose contacts that join only while pressed. Test LED polarity rather than relying only on lead length of old parts. 1kΩ is a starting brightness value (roughly a few mA); verify visibility with the selected LEDs.

Buffer: pin 14 = 5V, pin 7 = GND, 100nF directly between these pins; channel 1 pin 1 (/OE) = GND. Disable unused channels by taking /OE pins 4,10,13 to 5V; unused input pins 5,9,12 to GND, unused output pins 6,8,11 left unconnected. Fixed-enabled channel may show startup transitions; no glitch-free startup guarantee. This is a wiring reference, not a hole-level solder map; verify package orientation before soldering.

Pixel +12V and its high-current return use insulated wires/distribution that bypass perfboard pads and carrier traces. Only low-current electronics power goes through appropriately rated board terminals. Protect reduced-gauge branches for their wire/connector ratings. Do not feed 12V into 5V/3V3/GPIO pins. Disconnect external 5V before powering from ordinary USB unless power isolation has been verified.


The picture is an illustrated overview; use the numbered chip connections above for soldering. First verify component orientation, button contacts, polarity and buck output with power disconnected from the controller. The diagram does not define exact perfboard hole positions.

## Latching LIGHTS update — owner confirmed 2026-11-30

The illuminated D3 button replaces the momentary LIGHTS button, not a main power disconnect. It never interrupts supply power in this design. Use marked3–4 NO pair, continuity-check first; lamp polarity follows actual+/− markings; harness colors and physical terminal positions are not established. The illustration shows functional destinations only. The12V ring is a separate, pending lamp circuit; do not connect it toGPIO33 or drive it directly from anyGPIO. Existing green5V POWER and yellowSTATUS indicators remain. No hold-LIGHTS-to-dim gesture; brightness remains in web controls. Maintained physical-switch/web-command precedence still requires firmware design. Smart switch can shut down the whole kit separately; its mains wiring is not shown.

## Five-band resistor colors — 2026-11-30 correction

Owner confirms blue-body five-band resistors. Body color does not set value or tolerance. The diagram uses brown fifth bands as **assumed 1% examples**; verify actual tolerance bands. Read first three digits, multiplier, tolerance, from the end opposite the spaced tolerance band.

| Value | Digit 1 | Digit 2 | Digit 3 | Multiplier | Tolerance example |
|---|---|---|---|---|---|
|330Ω|Orange (3)|Orange (3)|Black (0)|Black (×1)|Brown (1%)|
|1kΩ (two)|Brown (1)|Black (0)|Black (0)|Brown (×10)|Brown (1%)|
|10kΩ|Brown (1)|Black (0)|Black (0)|Red (×100)|Brown (1%)|

330×1=330Ω;100×10=1000Ω;100×100=10000Ω. This replaces inaccurate decorative resistor bands in earlier generated guide versions. Confirm actual parts with a meter before soldering.

## Blue screw-terminal blocks — photo IMG_7185.HEIC, 2026-11-30

Owner photo shows3-position block above2-position block beside the indicator LEDs. Proposed assignment with screws facing you as photographed, top to bottom:

| Block | Position | Signal | Connections |
|---|---|---|---|
|3-position (upper)|Top|+12V|Protected distribution to pixel +12V|
|3-position (upper)|Middle|GND|Common ground to pixel GND|
|3-position (upper)|Bottom|DATA|Buffer pin3 through330Ω to pixel DATA input|
|2-position (lower)|Top|+12V IN|PSU through appropriate fuse, to distribution and buck IN+|
|2-position (lower)|Bottom|GND IN|PSU GND, to common ground and buck IN−|

Assignment is proposed, not inferred from hidden underside joints. Confirm what is already soldered before attaching power. Link protected+12V andGND input/output and buck branch using suitably rated insulated wires underneath; high-current pixel path must bypass perfboard copper pads. Terminal current/voltage/wire-size ratings are not established from photo. Match fuse and wiring to weakest relevant rating; add suitably sized buck-branch protection if reduced-gauge wiring needs it. Do not assume these small terminals can carry20A or30A. Screw clamp entries accept stripped conductor, not insulation; leave no exposed copper. Existing image shows no bufferIC installed; no claim electrical assembly is complete or tested.

## Close-up correction — 2026-12-01

IMG_7194/7195/7196 show labeled contact pairs1–2 NC and3–4 NO. Use3→GND,4→GPIO33 (either order electrically equivalent). Verify3–4 open released/closed latched. Do not search for aCOM terminal based on earlier generic SPDT assumption. Any earlier COM/NO wording is superseded. LED+/− are separately marked; wire positions/colors and complete harness mapping still not established. Lamp12V only, neverGPIO. Exact terminal grouping remains subject to meter verification, not a completed test.
