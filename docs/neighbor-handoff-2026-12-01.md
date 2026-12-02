# Neighbor kit — session handoff — 2026-12-01 (Eastern)

Current hardware work is saved; no firmware change, deployment or powered electrical acceptance test was performed. Workshop photos show assembly in progress, not a verified complete circuit. Existing home-light fault remains unresolved.

## Continue here

1. Print/dry-fit the three PETG gland-hole plugs and their matching nuts. One-plate file: `../design/gland-blanking-plugs-v1/gland-plugs-one-plate.3mf`.1 notchPG7,2PG13.5,3NPT3/8. Six pieces. Plain through-hole use, not tappedPG/NPT threads. Hand-tight only; silicone sealing/cure and empty-box leak test still required.
2. Before connecting power, review actual underside solder joints and terminal assignments against `../design/neighbor-wiring-v1/visual-wiring-guide.png` and wiring-reference.md. Verify resistor values, no supply shorts, buffer orientation/pins/unused-channel ties, LED polarity and isolated12V lamp wiring. Set/measure buck5.0V before controller connection. Terminal proposed order is not a claim about existing hidden wiring.
3. Confirm metal LIGHTS button marked3–4 closes only while latched. Connect3→GND,4→GPIO33, leave marked1–2 unused. Prior genericCOM/NO assumption is superseded by close-up labels. Lamp has separately marked+/− for12V; neverGPIO. Harness color mapping remains unverified.
4. Choose jacketed external cable and size fuses/wires/terminals for measured load. No confirmed3-conductor jacketed cable in inventoried stock. PG7 grips3–6.5mmOD. Heatshrink over a loose wire is not a dependable gland seal/strain relief. Internal tie and slack loop protect solder joints.
5. Then bench-test controller/buffer with one known-good12V pixel string; firmware port fromXIAOS3 to originalESP32, maintained LIGHTS behavior, MODE/status and coordinated show software remain pending. Do not assume existing firmware implements proposed controls.

## Hardware decisions

- ESP32-WROOM-32D onCZH-LABS D-1356 carrier, LM2596 buck at5V,74AHCT125N/DIP14 socket,100nF104 ceramic,1×330Ω,1×10kΩ,2×1kΩ resistors. Blue five-band diagrams now deterministic with enlarged legend; brown tolerance band is assumed1%, not verified actual tolerance.
- GPIO18 pixel DATA through buffer/330Ω; GPIO32 momentaryMODE; GPIO33 maintained illuminatedLIGHTS; GPIO25 yellowSTATUS. SmallRESET/BOOT onperfboard:EN/GND and0/GND. LIGHTS software-off leavesESP32 powered. Brightness inweb control, no holdLIGHTS gesture. Physical/web precedence still to design.
- GreenPOWER at5V through1kΩ; yellowSTATUS fromGPIO25 through1kΩ. Metal ring separately12V, wiring pending. GenericH1 Wi-Fi smart switch candidate for totalAC shutdown, label90–250VAC16A; model/inrush/app/localAPI and certified installation suitability unverified. No mains wiring guide/installation.
- Pixel+12V/GND distribution bypasses perfboard traces using insulated rated wiring. Upper3-position terminal proposed+12V/GND/DATA; lower2-position input+12V/GND. Power injection may branch from onePSU pair: common feeder carries sum current, protect each branch appropriately, feed both+12V/GND. Existing20A fuse not automatically suitable.
- PG7 practical mounting hole1/2in12.7mm; threaded diameter12.5mm. MODE CylewetCYT1092/B075VBWFM6 specifies12mm mounting thread, correcting earlier7mm advice. MetalLIGHTS likely22mm WerFamily ring+symbol version; measure actual barrel, do not infer16/22mm solely from links. Weatherproof seller claims qualified splash/no-submersion; seal/gasket remains to verify.
- Tray v3 stays current,46×66mm perfboard fit owner-confirmed; retaining caps selected. Full installed retention/temperature not accepted. Fuse body reserve50×25×24mm pending physical fit.

## Current files and retention

- `design/neighbor-wiring-v1/`: current precise guide, exact reference and blue terminal detail.
- `design/neighbor-hardware-v2/collection-list.md`: collection list; appended later corrections supersede older momentaryLIGHTS/COM prose.
- `design/neighbor-d1356-tray-v3/tray-and-caps-one-plate.3mf`: tray plus fourcaps.
- `design/gland-blanking-plugs-v1/gland-plugs-one-plate.3mf`: threeplugs plus threenuts, closed meshes/positive volumes/18mmplug heights and analytic0.30mmthread clearance passed; Bambuimport/render passed; physicalfit/seal untested. Before wrap-up retention:15files Mac/LNM match,15Drive downloaded-byte matches,zero differences at2026-12-01 23:41:31EST.
- PublicGitHub repo jaireaux/rollerfeet-string-lights. Latest plugs commit3571a83 before wrap-up correction. Existing unrelated untracked older design folders preserved, not included automatically.
- Mac root `/Users/jaireaux/Documents/Codex/rollerfeet-string-lights/`; LNM `/media/jaireaux/backup/projects/holiday-lights/`; Drive `gdrive-jaireaux:LNM/Projects/holiday-lights/`.
- Inventory source LNM `/home/jaireaux/projects/Electronics/Spare-Electronics-Inventory/Inventory/Spare-electronics-inventory.txt`, Drive underLNM/Projects/Electronics/Spare-Electronics-Inventory. H1 added,D3refined(no duplicate),109active groups at lastrecord. B3 has330/1K/10K labels,counts verify; G1capacitors,G3LEDs,G5tactiles. No new stock counted from assembly photos.
- Notion authoritative planning:neighbor checklist https://app.notion.com/p/40976785d9198190a180c992c24d58b5 . FullDSHS retained; AFFiNE follows project mirror.
- Chat ID01a107a8-deab-79f2-bdb1-32434a8a103a; private conversationURL not captured. Historical cumulative project/AI-wait baseline unagreed; no invented total.
