# Three gland-hole blanking plugs — PETG — 2026-12-01

Print **gland-plugs-one-plate.3mf**: three solid plugs and three matching hex retaining nuts, six separate objects on one256×256mm plate. Geometry only; select your printer/material settings in slicer. Closed-edge manifold meshes, positive volumes, bed bounds and analytic matching-thread clearance verified. Bambu Studio import/render passed. Physical thread fit, weather seal and aging remain untested.

## Identify the pairs

On supplied plate, left to right along X:PG7, PG13.5, NPT3/8. Plugs atY110; matching nuts atY160. Small edge notches on BOTH plug flange and nut identify the pair if shuffled:1 notch=PG7;2=PG13.5;3=NPT3/8. Slicer object names also identify each piece. No raised lettering to compromise flange sealing face.

| Hole family | Plug locating-neck diameter | Flange diameter | Nut across flats |
|---|---:|---:|---:|
|PG7|12.1mm|24mm|20mm|
|PG13.5|20.0mm|32mm|28mm|
|NPT3/8|16.5mm|29mm|25mm|

Nominal existing hole assumptions:PG7≈12.5–12.8mm;PG13.5≈20.4–20.7mm;3/8NPT gland plain hole≈17mm, manufacturer-dependent. Measure the actual holes; these plugs intentionally have clearance. **3/8NPT is a trade thread name, not a3/8-inch hole.**

These are **pass-through plugs for unthreaded enclosure holes** with their OWN coarse matched hand nuts. They do NOT carry standardPG or taperedNPT threads and are not intended to screw into tapped ports or reuse old gland nuts. Access to both sides is required. Nominal case-wall range1–8mm, stem15mm above3mm flange; six-mm nuts; radial thread clearance0.30mm with widened internal thread profile. Actual print tolerances unverified.

## Print

PETG,0.4mm nozzle,0.12–0.16mm layers,4 walls,100% infill, no supports, no scaling. Supplied orientation: broad closed flange down, stem up; nuts flat. Print by layer, not sequential objects. Allow to cool; remove brim/elephant-foot edges from threads carefully. Start the nut by hand and back off if it binds; do not force it with a wrench.

## Install and seal

Dry-fit before sealant. Place the broad flange OUTSIDE and the nut INSIDE the case. Apply a thin continuous bead of compatible outdoor neutral-cure silicone beneath the flange around the hole. Smooth/clean the surface and tighten by hand only enough to seat the flange; avoid bowing the case or squeezing out all sealant. Follow sealant material compatibility/cure instructions. Do not claim an IP rating or pressure seal. Check the empty, unpowered enclosure for rain ingress after curing, then dry and inspect before reinstalling electronics.

Source **build_mesh_plugs.py** deterministically generates six STLs plus plain3MF XML. Package only using Portable Compression helper. NoSTEP/CAD solids delivered; the final validated printable meshes are generated from explicit radial thread surfaces rather than unstable swept-thread booleans. Thread geometry checks are design checks, not physical fit tests.

References: [LAPP gland thread/hole table](https://e.lapp.com/apac/amfile/file/download/file/LAPP_2022_full_catalog_low_res_28SEP2022.pdf), [RS PROPG mounting-hole table](https://docs.rs-online.com/5a6a/A700000007247762.pdf), [Essentra gland catalog](https://app.mectronic.com/dsheet/SPN16_Essentra-Components.pdf). Final custom thread dimensions belong only to these matching printed pairs.
