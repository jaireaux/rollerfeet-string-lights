# Graves Christmas installation

Current version `graves-1.1.0` (direct HTTPS, December 5, 2026). First OTA deployment December 3, 2026.

## Controller

Separate sketch: `Graves_Christmas/Graves_Christmas.ino`. ESP32 Dev Module / WROOM-32D, `esp32:esp32:esp32` core 3.3.12. Three 50-pixel WS2811 RGB strings, 150 addresses. GPIO18 data through 74AHCT125 and 330Ω; GPIO32 momentary MODE; GPIO33 active-low latching LIGHTS; GPIO25 yellow heartbeat. GPIO32/33 use internal pull-ups and 40ms debounce. LIGHTS is a physical master gate; switching it on also clears a software-off setting. Web power cannot override a physically off switch. MODE advances the current playlist. Wi-Fi/OTA status does not overwrite any string pixel.

Default: all six effects, 180 seconds each, web brightness 100% with FastLED output capped at 200/255 (the original animation cap). No blackout or original installation spatial map is applied. Button, web and animation servicing are nonblocking except actual OTA flash transfer. Settings reset at reboot.

Effects in API order: Christmas Glow (red/green breathing), Winter Tide (blue/white waves), Peppermint (red/white bands), Shooting Stars (gold trails on blue), Twinkling Tree (evergreen with white twinkles and red ornaments), Golden Glow (warm gold shimmer). Preview playlist contains Twinkling Tree and Golden Glow.

Hostname remains `neighbor-pixels.local`; bench address initially `192.168.68.90`, changed by DHCP to `192.168.68.87` on December 4. Original installation remains `holiday-lights` at a different address. Private Wi-Fi and OTA headers are ignored; never retain firmware binaries or those headers in public repositories.

Build: `python3 tools/embed_web.py --graves`, then Arduino CLI compile with FQBN above. Upload application binary over authenticated ArduinoOTA to the confirmed neighbor hostname/address. Do not upload the original XIAO build or use its partition configuration.

## Website and former LNM relay

Requested destination: `https://graves.rollerfeet.com/`. **Active and verified over HTTPS on December 3, 2026.** Use the existing IONOS webspace directory `/homepages/10/d87402808/htdocs/graves`; do not point it to the original `/lights` directory.

Working interim URL: `https://rollerfeet.com/graves/`. Source `web/graves/index.html`; embedded local page is generated into the neighbor sketch. The UI detects the Graves hostname or the `/graves` path.

IONOS: independent `graves/api.php`, `.htaccess`, and protected `graves/private/` with unique bridge token and separate admin password. API is shared source `remote/api.php`. Public visitors may select an animation or Next; power, brightness and scheduling require admin login. Private config and state URLs returned HTTP403. Local controller APIs require its OTA password.

Historical LNM bridge (replaced by the direct connection below): separate user service `graves-lights-bridge.service`, enabled at boot, script `~/.local/share/graves-lights/bridge.py`, private mode600 config `~/.config/graves-lights/bridge-config.json`. It previously polled `https://graves.rollerfeet.com/api.php` and controller `http://neighbor-pixels.local` (changed from a fixed IP on December 4 after DHCP reassignment caused an offline report). The separate service was restarted after the new HTTPS address was verified. `remote/bridge.py` allows HTTPS only on the two exact Rollerfeet hosts. No new inbound home-network ports were opened. The original service/site/device were not redeployed.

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


## Direct HTTPS firmware (1.1.0)

Prepared December 4 and uploaded successfully December 5, 2026. The live ESP32 reported `graves-1.1.0`, cloud_enabled=true, cloud_online=true, cloud_http=200 and OTA ready with the LNM Graves service stopped. HTTPS certificate validation succeeded on hardware.

The Graves ESP32 reports directly to `https://graves.rollerfeet.com/api.php?action=bridge`; LNM is no longer needed once deployed and verified. The existing PHP protocol and separate Graves token are reused. Outbound HTTPS polls run in a FreeRTOS worker every two seconds after a successful request, five seconds after a failed request. Immutable snapshots and bounded command/ack queues keep firmware state and FastLED calls on the main loop. Web latency does not block animations or buttons. State older than two seconds is not sent; commands delayed on the device more than ten seconds are rejected. The cloud still claims commands once and expires unconfirmed requests. A repeated command ID returns its previous result without applying it twice.

`relay_secrets.h` is a private, ignored header containing `SECRET_RELAY_TOKEN`. The example has an empty token and disables direct reporting. The firmware validates the server hostname and certificate chain against the USERTrust RSA root from the local trusted CA store (expires2038), and waits for asynchronous SNTP time before HTTPS. It does not follow redirects or permit insecure TLS. Responses are capped at2047 bytes. `/status` adds cloud_enabled, cloud_online, cloud_http and free_heap for diagnosis. Local HTTP controls and ArduinoOTA remain available on the LAN.

Cutover: confirm neighbor identity and old firmware; stop only graves-lights-bridge.service; upload 1.1.0; check device cloud_http200/cloud_online and a fresh website report; test a real website command with that service stopped; then disable that service at boot. Keep its private configuration for rollback. The house controller/service are separate and unchanged.

Wi-Fi onboarding choice: add neighbors’ network details before installation (completed December 5). Existing primary and optional secondary profiles remain supported. Provision a2.4GHz SSID/password in the private headers; no new phone setup portal is included. Do not publish credential headers or compiled binaries.

December 5 cutover verification: all six website animation selections were acknowledged and matched the live 150-pixel controller with the Graves LNM service stopped. Restored Christmas Glow and the full three-minute rotation. The obsolete Graves service is inactive and disabled at boot; its private configuration remains available for rollback. The house service remains active. Both local and hosted HTML matched the 1.1.0 direct Wi-Fi page; protected config/state returned403. Controller uptime advanced without reset during testing; reported free heap was approximately177–179KB between requests. Neighbors’ Wi-Fi credentials were subsequently added to the private secondary profile on December 5.

December 5 dual-network update: validated both quoted private Wi-Fi profiles; the primary workshop header remained identical to the existing house profile. Rebuilt and uploaded the Graves application successfully. Fresh reboot, OTA availability, cloud_http200, cloud_online and the public website online state were verified on the workshop network. Association with the neighbors’ network still needs verification at their installation. Credential headers remain ignored and were not committed or copied to public hosting.
