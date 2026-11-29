# Neighbor tray v3 with selected retaining caps — one plate

`tray-and-caps-one-plate.3mf` contains five separate objects on one 256×256mm plate: one revised tray, two perfboard B caps (2.15mm bore), and two carrier A caps (2.45mm bore). These are the exact cap dimensions chosen by Johnny after printing the fit tester. Larger flanged caps go on the ESP32 carrier; smaller straight caps go on the perfboard. All four post diameters and proven XY positions per board retained; locating-post height increased from 2.6 to 6mm. Footprint159×79.5mm; tallest post51mm above floor bottom. Wall49mm, board underside45mm, floor3mm,42mm under-board wire clearance. Fuse-holder allowance/tie slots, wire passage, USB/antenna notches and four finger holes retained.

## Print and assemble

PETG, 0.16mm layers, 0.4mm nozzle, 4 walls, 100% infill for caps; 20–25% for tray. Set per-object cap infill or use100% for all if preferred. No supports. Keep supplied orientations, placement and scale; print by layer, not sequentially by object. Caps print roof-down/open-end-up next to tray. These are geometry-only3MF objects, not a printer/material preset. Use the same cap settings/material as the successful tester when possible.

Flip caps open-end down for assembly. Fit two caps to opposite corners of each board. Push only until a tiny clearance remains above PCB (about0.2mm), not hard against the board. Six-mm posts and4.4mm-deep cavities nominally bottom at1.6mm gap; do not bottom caps if that squeezes the actual board. Pull caps themselves to remove; do not pry against components. Posts locate, friction caps retain. Physical holding force/creep/repeated use on the full tray remains untested.

## Validation and history

All five parts valid single solids and closed meshes, pairwise no overlap, Z0, within256mm bed. Board-envelope, interboard passage and fuse-envelope checks passed. Bambu Studio import/render passed with all five parts on one plate. Physical tray fit still to verify. User reported the full fitting plate perfect; perf46×66mm spacing is now owner-fit-confirmed, not a universal standard. Carrier84×66.5mm preserved. Original manufacturer carrier90×72.5mm. No firmware or electrical installation changes.

User ordered larger VEVOR17×13×7inch enclosure, listed internal384×284×160mm. Retain earlier versions. STEP/STL in parts; regeneration source in build_tray_caps.py.3MF archive packaged with Portable Compression only. No agreed historical development/AI-wait baseline exists; no cumulative total invented.
