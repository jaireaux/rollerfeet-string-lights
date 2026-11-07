from pathlib import Path
import sys,json,math
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parent
V=A.Vector

def box(x,y,z,dx,dy,dz):return Part.makeBox(dx,dy,dz,V(x,y,z))
def cyl(r,h,x,y,z,axis=V(0,0,1)):return Part.makeCylinder(r,h,V(x,y,z),axis)
def slot_x(x,y,z1,z2,r,length):
 return cyl(r,length,x,y,z1,V(1,0,0)).fuse(cyl(r,length,x,y,z2,V(1,0,0))).fuse(box(x,y-r,z1,length,2*r,z2-z1))
def clean(shape):
 shape=shape.removeSplitter();assert shape.isValid() and len(shape.Solids)==1
 return shape
base=box(-23,-17,0,46,34,3).cut(box(-11.5,-12,-1,23,24,5))
for x in [-20.32,20.32]:
 for y in [-12.7,12.7]:base=base.cut(cyl(1.2,5,x,y,-1))
for x in [-19,15]:
 post=box(x,4,3,4,8,27).cut(slot_x(x-1,8,8,25,1.7,6))
 base=base.fuse(post)
base=clean(base)
# Beam underside at z=0; inward legs hang down 4mm. In assembly underside adjusts9..26mm above perfboard.
bar=box(-14.6,4,0,29.2,8,3)
for x in [-14.6,11.6]:
 leg=box(x,4,-4,3,8,7).cut(cyl(1.7,5,x-1,8,-1,V(1,0,0)))
 bar=bar.fuse(leg)
bar=clean(bar)
# Print upside-down: beam on bed, short legs upward. y origin shifted for plate arrangement later.
bar_print=bar.copy();bar_print.rotate(V(0,0,0),V(1,0,0),180);bar_print.translate(V(0,16,3))
assert abs(bar_print.BoundBox.ZMin)<1e-6
coupon=box(-23,-17,0,46,34,2)
for x in [-7.62,7.62]:
 for j in range(7):coupon=coupon.cut(cyl(.65,4,x,(j-3)*2.54,-1))
for x in [-20.32,20.32]:
 for y in [-12.7,12.7]:coupon=coupon.cut(cyl(1.2,4,x,y,-1))
coupon=coupon.cut(cyl(1.7,4,0,0,-1));coupon=clean(coupon)
shapes={'cradle':base,'retaining-bar':bar_print,'fit-check':coupon}
doc=A.newDocument('XIAO_holder_v1')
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
 model=f'''<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">XIAO {name} v1</metadata><resources><object id="1" type="model" name="{name}"><mesh><vertices>{vertices}</vertices><triangles>{triangles}</triangles></mesh></object></resources><build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 {tx:.6f} {ty:.6f} 0"/></build></model>'''
 (d/'3D/3dmodel.model').write_text(model)
 (d/'[Content_Types].xml').write_text('''<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>''')
 (d/'_rels/.rels').write_text('''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>''')
# Mechanical collision checks at low and high bar positions, maintaining 0.4mm side running clearance.
for h in [9,18,26]:
 assembled=bar.copy();assembled.translate(V(0,0,h));assert base.common(assembled).Volume<1e-6
# Socket bodies and 21x17.8 PCB have free space inside frame.
for x in [-8.89,6.35]:assert base.common(box(x,-8.9,0,2.54,17.8,8.5)).Volume<1e-6
report['assembly']={'bar_underside_height_mm':[9,26],'mount_holes_mm':2.4,'mount_centers_mm':[40.64,25.4],'retainer_bolt_holes_mm':3.4,'slider_clearance_mm':.4,'collision_checks':'PASS at 9,18,26mm','note':'Physical printed fit, socket grip and actual XIAO clearance require operator check.'}
(R/'validation.json').write_text(json.dumps(report,indent=2))
doc.recompute() # Editable source and STEP files retained; 3MF packaging uses Portable Compression.
print(json.dumps(report,indent=2))
