# Removable XIAO holder — v1, 2026-11-07

Mechanical holder for the photographed header-equipped XIAO ESP32-S3/Sense on 2.54mm perfboard. Printed plastic does not replace the electrical female sockets. This first physical-fit prototype uses an adjustable retaining gate rather than the fixed bar in the earlier concept illustration. No hardware has been physically fitted yet.

## Print files

- fit-check.3mf: optional 46×34×2mm coupon; test 14 socket tails at 15.24mm row spacing, M2 holes, M3 clearance and four mounting positions before printing holder.
- cradle.3mf: 46×34×30mm, flat base down.
- retaining-bar.3mf: 29.2×8×7mm, upside-down with broad beam on plate; flip for assembly.

Each standard geometry-only 3MF is centered on a 256mm X1C plate. Use your own printer/filament profile; no machine or filament configuration embedded. Start PETG, 0.2mm layers, 4 walls, 5 top/bottom layers, 35–40% infill, supports off. A small brim is optional for cradle adhesion. Print the two main parts separately or import both as independent objects and arrange on one plate. Do not rescale.

## Hardware from photographed screw kit

- 4×M2×10 bolts, 4×M2 nuts, flat washers for cradle-to-perfboard mounting. M2×12 can be used if additional insulating spacers demand it.
- 2×M3×12 bolts, 2×M3 nuts, 4×M3 flat washers for adjustable retaining gate.
- 2×1×7 female headers, 2.54mm pitch, accepting existing XIAO square pins. Kit's 40-position female headers can be shortened carefully (sacrifice one position at each cut).

Plastic holes are clearance holes, not printed threads. Nuts secure bolts. No heat-set inserts needed. Do not use split lock washers against printed plastic.

## Assembly

1. Power disconnected. Dry-fit XIAO into two socket strips, then place tails into perfboard rows 15.24mm center-to-center (six 2.54mm grid intervals). The holder's 23×24mm opening surrounds the socket assembly. Keep USB end facing the clear edge; posts sit toward the opposite half.
2. Check USB plug, antenna cable, camera daughterboard and removal access before soldering. Do not drill the XIAO. Two separately soldered header rows carry signals; pull all external wiring to fixed terminals and strain-relieve antenna lead independently.
3. Place cradle over socket area. Four M2 mounting centers form a 40.64×25.40mm rectangle: 16×10 grid intervals. Mark/enlarge four perfboard holes to 2.4mm only where no traces/components are present. Use appropriate insulating washers under nuts so metal cannot bridge live copper pads. Cradle base is 3mm thick; support perfboard separately on insulated standoffs.
4. Bolt cradle down with M2 hardware. Solder sockets underneath after confirming alignment; mount XIAO by plugging it into sockets. Make sure all 14 pins engage evenly.
5. Turn the retaining bar from its print orientation so its two short ears hang down. Fit ears INSIDE the two tall slotted posts, with horizontal M3 bolts through the slots and bar-ear holes, washers under heads/nuts. Bar slides vertically; nuts remain outside for access. Side clearance is 0.4mm per side.
6. Set bar underside about 0.5–1mm ABOVE the highest component beneath it. It is an escape stop, not a clamp: do not press on the camera, shield, connectors or circuit board. Adjust until it prevents the module pulling out of its sockets, then snug the side nuts. Available underside height is 9–26mm above perfboard. If actual stack needs more clearance or cannot be captured before pins disengage, stop and revise dimensions.
7. To swap controller, loosen/remove the two M3 bolts, lift off bar and gently lift XIAO evenly from both socket strips. Cradle and electrical sockets stay fixed.

## Checks completed

FreeCAD solid validity and watertight mesh checks passed for all three parts. Cradle/bar collision checks passed at underside heights 9,18,26mm; socket envelopes clear cradle. Bambu Studio 2.8 imported all three 3MFs and exported plate previews successfully. Physical tolerances, bolt stock dimensions, print fit, daughterboard clearance and sliced toolpaths require operator review. 3MF archives created/round-trip verified by Portable Compression; native STEP/STL and generator retained for adjustment.

No firmware or wiring change in this mechanical design. Existing lighting/data fault remains unresolved.
