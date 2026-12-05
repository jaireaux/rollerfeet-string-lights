# Graves Christmas installation

Version `graves-1.0.0`, first OTA deployment December 3, 2026.

## Controller

Separate sketch: `Graves_Christmas/Graves_Christmas.ino`. ESP32 Dev Module / WROOM-32D, `esp32:esp32:esp32` core 3.3.12. Three 50-pixel WS2811 RGB strings, 150 addresses. GPIO18 data through 74AHCT125 and 330Ω; GPIO32 momentary MODE; GPIO33 active-low latching LIGHTS; GPIO25 yellow heartbeat. GPIO32/33 use internal pull-ups and 40ms debounce. LIGHTS is a physical master gate; switching it on also clears a software-off setting. Web power cannot override a physically off switch. MODE advances the current playlist. Wi-Fi/OTA status does not overwrite any string pixel.

Default: all six effects, 180 seconds each, web brightness 100% with FastLED output capped at 200/255 (the original animation cap). No blackout or original installation spatial map is applied. Button, web and animation servicing are nonblocking except actual OTA flash transfer. Settings reset at reboot.

Effects in API order: Christmas Glow (red/green breathing), Winter Tide (blue/white waves), Peppermint (red/white bands), Shooting Stars (gold trails on blue), Twinkling Tree (evergreen with white twinkles and red ornaments), Golden Glow (warm gold shimmer). Preview playlist contains Twinkling Tree and Golden Glow.

Hostname remains `neighbor-pixels.local`; bench address initially `192.168.68.90`, changed by DHCP to `192.168.68.87` on December 4. Original installation remains `holiday-lights` at a different address. Private Wi-Fi and OTA headers are ignored; never retain firmware binaries or those headers in public repositories.

Build: `python3 tools/embed_web.py --graves`, then Arduino CLI compile with FQBN above. Upload application binary over authenticated ArduinoOTA to the confirmed neighbor hostname/address. Do not upload the original XIAO build or use its partition configuration.

## Website and relay

Requested destination: `https://graves.rollerfeet.com/`. **Active and verified over HTTPS on December 3, 2026.** Use the existing IONOS webspace directory `/homepages/10/d87402808/htdocs/graves`; do not point it to the original `/lights` directory.

Working interim URL: `https://rollerfeet.com/graves/`. Source `web/graves/index.html`; embedded local page is generated into the neighbor sketch. The UI detects the Graves hostname or the `/graves` path.

IONOS: independent `graves/api.php`, `.htaccess`, and protected `graves/private/` with unique bridge token and separate admin password. API is shared source `remote/api.php`. Public visitors may select an animation or Next; power, brightness and scheduling require admin login. Private config and state URLs returned HTTP403. Local controller APIs require its OTA password.

LNM: separate user service `graves-lights-bridge.service`, enabled at boot, script `~/.local/share/graves-lights/bridge.py`, private mode600 config `~/.config/graves-lights/bridge-config.json`. It polls `https://graves.rollerfeet.com/api.php` and controller `http://neighbor-pixels.local` (changed from a fixed IP on December 4 after DHCP reassignment caused an offline report). The separate service was restarted after the new HTTPS address was verified. `remote/bridge.py` allows HTTPS only on the two exact Rollerfeet hosts. No new inbound home-network ports were opened. The original service/site/device were not redeployed.

Local private admin access note: repository `runtime/graves/web-access.txt` (mode600, ignored). Keep this outside published files. Never copy `runtime`, private config, or credential headers as part of a public deployment. When moving the controller to a different network, provision Wi-Fi and confirm the relay can reach it; present verification covers the bench network.

## Verification

- ESP32 compile: approximately 1.06MB / 1.31MB app slot, 54.7KB static RAM.
- OTA uploader succeeded; live `/status` reported `graves-1.0.0`, hostname `neighbor-pixels`, OTA ready after reboot.
- Controller authenticated state reported 150 pixels, physical power on, full playlist and 180-second duration.
- Each of six public website animation selections acknowledged `done`, then matched the actual controller's animation ID. Restored Christmas Glow afterward.
- Original and Graves web behavior tests passed (login, setting requests, acknowledgements, offline/reconnect, logout).
- PHP8.3 relay tests passed: authentication, bounded controls, offline/update protection, claim-once, expiry, acknowledgement and public-state filtering.
- Live interim HTTPS page returned matching Christmas page; private configuration/state returned403; separate relay service active and enabled.
- Browser inspection: Christmas page online with six effects; visual confirmation of physical LED colors remains with the installer.

Physical power injection bench results before animation deployment: end voltage at 25/50/100% full-white test was 11.90/11.52/11.29V with injection between strings2 and3. The injection connection was described as temporary; these measurements do not establish permanent connector sealing or branch-fuse sizing.
