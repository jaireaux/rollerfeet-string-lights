from pathlib import Path
import sys,json,math
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parent
V=A.Vector
def box(x,y,z,dx,dy,dz):return Part.makeBox(dx,dy,dz,V(x,y,z))
def cyl(r,h,x,y,z):return Part.makeCylinder(r,h,V(x,y,z))
def clean(s):
 s=s.removeSplitter();assert s.isValid() and len(s.Solids)==1;return s
W,L,H=159.,79.5,49.
board_z=45.;floor_z=3.
carrier_holes=[(x,y) for x in [6.5,90.5] for y in [6.5,73.]]
perf_holes=[(x,y) for x in [107.5,153.5] for y in [6.75,72.75]]
tray=box(0,0,0,W,L,H).cut(box(2,2,3,W-4,L-4,H))
# D1356 PCB90x72.5 at3.5,3.5; only corner pads support its underside.
for x,y in carrier_holes:
 tray=tray.fuse(cyl(2.8,42,x,y,3)).fuse(cyl(1.3,6.0,x,y,45))
# Perfboard50x70 at105.5,4.75. Perimeter ledge/ribs retained from earlier tray.
for x in [105.5,153.]:tray=tray.fuse(box(x,4.75,3,2.5,70,42))
for y in [4.75,72.25]:tray=tray.fuse(box(105.5,y,3,50,2.5,42))
for x,y in perf_holes:tray=tray.fuse(cyl(1.1,6.0,x,y,45))
# Compartment divider; generous open-top wire corridor through divider AND perfboard support.
tray=tray.fuse(box(98,2,3,2,L-4,42))
tray=tray.cut(box(96,19,31,14,41,22))
# External wire exit, USB-facing front access, rear antenna keep-clear notch.
tray=tray.cut(box(155,28,30,6,16,22))
tray=tray.cut(box(9,-1,34,34,6,20))
tray=tray.cut(box(9,74,39,34,7,15))
# Finger access under each board; four holes. Keep floor webs intact.
for x in [48.5,130.5]:
 for y in [24.25,55.25]:tray=tray.cut(cyl(11,5,x,y,-1))
# Inline branch-fuse holder: reserved envelope x67..92, y15..65, z3..27.
# Four through-floor zip-tie slots lie either side; no new support touches the PCB.
for x in [63.,94.]:
 for y in [26.,55.]:tray=tray.cut(box(x,y,-1,3,5,5))
tray=clean(tray)
fuse_envelope=box(67,15,3.01,25,50,24)
assert tray.common(fuse_envelope).Volume<1e-6
# Holder keepout and floor slots must not obstruct finger openings or corner posts.
for x,y in carrier_holes:assert fuse_envelope.common(cyl(2.8,42,x,y,3)).Volume<1e-6
# Mechanical envelope/collision checks, dimensions from manufacturer bare-board page4.
carrier=box(3.5,3.5,45,90,72.5,1.6)
for x,y in carrier_holes:carrier=carrier.cut(cyl(1.6,4,x,y,44))
perf=box(105.5,4.75,45,50,70,1.6)
for x,y in perf_holes:perf=perf.cut(cyl(1.5,4,x,y,44))
assert tray.common(carrier).Volume<1e-6
assert tray.common(perf).Volume<1e-6
assert tray.common(box(97,19.1,31.1,12,40.8,16)).Volume<1e-6
# Stand-off fit tester keeps backside solder joints above base; same board locations and pegs.
test=box(0,0,0,W,L,2)
for args in [(12,12,73,55),(114,13,33,53)]:test=test.cut(box(args[0],args[1],-1,args[2],args[3],4))
for holes,pr in [(carrier_holes,1.3),(perf_holes,1.1)]:
 for x,y in holes:test=test.fuse(cyl(2.8,4,x,y,2)).fuse(cyl(pr,6.0,x,y,6))
test=clean(test)
shapes={'d1356-mounting-tray':tray,'d1356-perfboard-fit-test':test}
doc=A.newDocument('Neighbor_D1356_tray_v3')
report={}
for name,shape in shapes.items():
 obj=doc.addObject('PartDesign::Feature',name.replace('-','_'));obj.Shape=shape
 shape.exportStep(str(R/'parts'/f'{name}.step'))
 mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.04,AngularDeflection=.15,Relative=False)
 assert mesh.isSolid(),name
 mesh.write(str(R/'parts'/f'{name}.stl'))
 points,faces=mesh.Topology
 report[name]={'solid':True,'volume_mm3':shape.Volume,'bounds_mm':[shape.BoundBox.XLength,shape.BoundBox.YLength,shape.BoundBox.ZLength],'vertices':len(points),'triangles':len(faces)}
 # Write plain XML 3MF components; archive packaging separately by Portable Compression.
 d=R/'3mf-source'/name;(d/'3D').mkdir(parents=True,exist_ok=True);(d/'_rels').mkdir(exist_ok=True)
 vertices=''.join(f'<vertex x="{p.x:.6f}" y="{p.y:.6f}" z="{p.z:.6f}"/>' for p in points)
 triangles=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in faces)
 # Center each part on X1C 256mm plate. Preserve print orientation and z=0.
 tx=128-(shape.BoundBox.XMin+shape.BoundBox.XMax)/2;ty=128-(shape.BoundBox.YMin+shape.BoundBox.YMax)/2
 model=f'''<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Neighbor tray {name} v2</metadata><resources><object id="1" type="model" name="{name}"><mesh><vertices>{vertices}</vertices><triangles>{triangles}</triangles></mesh></object></resources><build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 {tx:.6f} {ty:.6f} 0"/></build></model>'''
 (d/'3D/3dmodel.model').write_text(model)
 (d/'[Content_Types].xml').write_text('''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>''')
 (d/'_rels/.rels').write_text('''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>''')


report['design']={'version':'neighbor-d1356-tray-v3','outer_mm':[W,L,H],'carrier_board_mm':[90,72.5,1.6],'carrier_hole_centers_mm':[84,66.5],'carrier_mount_hole_diameter_mm':3.2,'carrier_peg_diameter_mm':2.6,'carrier_pad_diameter_mm':5.6,'perf_board_mm':[50,70],'perf_hole_centers_trial_mm':[46,66],'perf_peg_diameter_mm':2.2,'board_underside_z_mm':45,'floor_top_mm':3,'bare_underside_clearance_mm':42,'wire_notch_width_mm':41,'wire_notch_depth_below_boards_mm':14,'finger_holes_diameter_mm':22,'fit_test_pad_top_mm':6,'peg_height_mm':6,'retainer_status':'Prototype split caps; choose fit before generating final tray','clearance_checks':'PASS: carrier+perfboard envelopes do not intersect tray; interboard passage unobstructed','fuse_holder_reserved_mm':[50,25,24],'fuse_holder_origin_mm':[67,15,3],'fuse_tie_slots_mm':[3,5],'fuse_mount':'Two ties through four floor slots; insulated inline holder model not yet selected; leads need routing clearance','limits':'Manufacturer carrier drawing verified, actual printed fit and perfboard46x66 pattern pending. Corner pads avoid broad underside solder fields; actual solder clearance still requires dry-fit. No lid/weather sealing; no firmware port or live testing.'}
(R/'validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
