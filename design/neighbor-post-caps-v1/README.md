# Removable PCB post caps — fit test v1

Print cap-fit-tester.3mf in PETG, 0.16 mm layers, 0.4 mm nozzle, 3 walls, 100% infill, no supports, no scaling. Keep all parts in the supplied orientation. Caps print closed end on bed and open flanged end up. Use standard slicer settings for small details; keep cap slits open. A brim may help adhesion but remove it fully before fitting. 3MF contains eight separate objects and no printer/material profile.

## Identify and test

Two strips, each with three 6 mm tall locating posts above 4 mm standoffs. Row nearest the front of the build plate is 2.2 mm posts for perfboard; rear row is 2.6 mm posts for the carrier. Corresponding three loose caps sit immediately behind each strip. In each row left to right: A tight, B medium, C loose. One, two and three small raised marks beside each post identify A/B/C. Slicer object names include type, letter and bore diameter.

Start with C, then B, then A. Turn a cap over so its open end faces the post. Try it without a PCB first, then with the appropriate board over one post. Other board holes may not line up: this is a single-corner retention test, not a full board-spacing template. Hold the board clear of unused posts. Do not force a tight cap over a board. Push on squarely and remove by gripping the cap; do not lever against PCB components.

Carrier cap bores A/B/C: 2.45 / 2.55 / 2.65 mm on 2.6 mm post; max flange diameter 5.6 mm. Perfboard cap bores: 2.05 / 2.15 / 2.25 mm on 2.2 mm post; outer diameter 3.8 mm stays within the nominal 2 mm corner-hole edge distance. Two flexible legs are split by a 0.8 mm slot and joined at the closed end.

Closed cap cavity is 4.4 mm deep. With the 6 mm post fully seated, cap flange underside is nominally 1.6 mm above support: board may be lightly contacted, depending on printer tolerance. For a 1.6 mm board, back off about 0.2 mm to leave clearance; choose friction that holds that position. Do not clamp the PCB or press near solder joints. This is a friction retainer prototype, not a snap-lock or rated fastener. Report which letter fits for EACH post diameter and whether it holds securely with easy removal. PETG creep, repeated cycles and installed vertical/vibration retention remain untested.

## Matching tray change

tray-v3-proposed.py stages the existing v2 tray source with both types of locating post extended from 2.6 to 6 mm, preserving proven x/y positions, ledges, fuse slots and wire passage. No final full-tray 3MF is supplied yet: select cap fit first. Intended installation uses two removable caps at opposite corners of each board, all four pegs still locate. Existing printed plate cannot gain post height without a reprint.

User confirmed the full board fitting plate fits perfectly on 2026-11-29. User also ordered larger VEVOR 17×13×7 inch local-warehouse enclosure; listed inside 384×284×160 mm. No production/electrical modifications made.

## Verification

All eight FreeCAD objects are valid single solids with closed meshes. Bambu Studio import/render verified. Physical cap fit/holding force remains to test. Preserve previous tray versions. 3MF packaged only with the Portable Compression helper.
