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

# Exact geometry selected in the printed cap tester: perf B, carrier A.
shapes=[('tray-v3',tray)]
for label,hole,od,flange,xs in [('perf-B',2.15,3.8,3.8,[15.,30.]),('carrier-A',2.45,4.8,5.6,[50.,65.])]:
 for n,x in enumerate(xs,1):
  y=92.
  cap=cyl(od/2,5.2,x,y,0).fuse(cyl(flange/2,1,x,y,4.2))
  cap=cap.cut(cyl(hole/2,5,x,y,.8)).cut(box(x-4,y-.4,1.2,8,.8,5));cap=clean(cap)
  shapes.append((f'{label}-cap-{n}',cap))
# Objects are separate and all lie on the same 256mm build plate.
resources=[];items=[];report={}
for i,(name,shape) in enumerate(shapes,1):
 assert shape.isValid() and len(shape.Solids)==1
 for priorname,prior in shapes[:i-1]:assert shape.common(prior).Volume<1e-6
 shape.exportStep(str(R/'parts'/f'{name}.step'))
 mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.02,AngularDeflection=.12,Relative=False);assert mesh.isSolid()
 mesh.write(str(R/'parts'/f'{name}.stl'));ps,fs=mesh.Topology
 vs=''.join(f'<vertex x="{p.x:.6f}" y="{p.y:.6f}" z="{p.z:.6f}"/>' for p in ps)
 ts=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in fs)
 resources.append(f'<object id="{i}" type="model" name="{name}"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>')
 items.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 48.5 80 0"/>')
 assert shape.BoundBox.ZMin==0
 assert shape.BoundBox.XMin+48.5>=0 and shape.BoundBox.XMax+48.5<=256
 assert shape.BoundBox.YMin+80>=0 and shape.BoundBox.YMax+80<=256
 report[name]={'valid_single_solid':True,'closed_mesh':True,'bounds_mm':[shape.BoundBox.XLength,shape.BoundBox.YLength,shape.BoundBox.ZLength]}
d=R/'3mf-source';(d/'3D').mkdir(parents=True);(d/'_rels').mkdir()
(d/'3D/3dmodel.model').write_text('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Neighbor tray v3 with selected retaining caps — one plate</metadata><resources>'+''.join(resources)+'</resources><build>'+''.join(items)+'</build></model>')
(d/'[Content_Types].xml').write_text('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
(d/'_rels/.rels').write_text('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
report['design']={'version':'v3','peg_height_mm':6,'board_underside_height_mm':45,'carrier_hole_spacing_mm':[84,66.5],'perf_hole_spacing_mm':[46,66],'selected_caps':{'perf_B':{'bore_mm':2.15,'quantity':2},'carrier_A':{'bore_mm':2.45,'quantity':2}},'board_xy_fit':'Owner confirms fitting plate perfect','retention_fit':'Owner selects perf medium B and carrier smallest A','layout':'5 separate parts on one256x256mm plate; no overlap, all z0','clearance':'42mm floor-to-bare-board clearance, wire notch/finger holes/fuse tie slots retained','limits':'Full-height tray and installed retention not physically tested; cap friction confirmed on tester only; avoid clamping PCB'}
(R/'validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
