from pathlib import Path
import sys,json
sys.path.append('/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as A,Part,MeshPart
R=Path(__file__).resolve().parent
V=A.Vector
def b(x,y,z,dx,dy,dz):return Part.makeBox(dx,dy,dz,V(x,y,z))
def cy(r,h,x,y,z):return Part.makeCylinder(r,h,V(x,y,z))
objects=[]
# Two 3-step coupon strips. Shallow ribs label A/B/C without tiny text.
for row,post in enumerate([2.2,2.6]):
 y=row*24
 strip=b(0,y,0,58,10,2)
 for j in range(3):
  x=10+j*18
  strip=strip.fuse(cy(2.8,4,x,y+5,2)).fuse(cy(post/2,6,x,y+5,6))
  for k in range(j+1):strip=strip.fuse(b(x-2+k*1.5,y+.5,2,.7,1, .5))
 objects.append((('perf-2.2' if row==0 else 'carrier-2.6')+'-posts',strip.removeSplitter()))
 for j,delta in enumerate([-.15,-.05,.05]):
  x=10+j*18;capy=y+17;hole=post+delta
  # Print closed roof down, open flanged end up: no supports/bridging.
  od=3.8 if row==0 else 4.8;flange=3.8 if row==0 else 5.6
  cap=cy(od/2,5.2,x,capy,0).fuse(cy(flange/2,1,x,capy,4.2))
  cap=cap.cut(cy(hole/2,5,x,capy,.8))
  cap=cap.cut(b(x-4,capy-.4,1.2,8,.8,5))
  cap=cap.removeSplitter();objects.append((f'{"perf" if row==0 else "carrier"}-cap-{chr(65+j)}-bore-{hole:.2f}',cap))
report={};verts=[];tris=[];resources=[];items=[]
for i,(name,shape) in enumerate(objects,1):
 assert shape.isValid() and len(shape.Solids)==1,name
 mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.02,AngularDeflection=.12,Relative=False)
 assert mesh.isSolid(),name
 mesh.write(str(R/'parts'/f'{name}.stl'));shape.exportStep(str(R/'parts'/f'{name}.step'))
 ps,fs=mesh.Topology
 vs=''.join(f'<vertex x="{p.x:.6f}" y="{p.y:.6f}" z="{p.z:.6f}"/>' for p in ps)
 ts=''.join(f'<triangle v1="{a}" v2="{bb}" v3="{c}"/>' for a,bb,c in fs)
 resources.append(f'<object id="{i}" type="model" name="{name}"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>')
 items.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 99 104 0"/>')
 report[name]={'valid_solid':True,'closed_mesh':True,'volume_mm3':shape.Volume}
d=R/'3mf-source';(d/'3D').mkdir(parents=True);(d/'_rels').mkdir()
(d/'3D/3dmodel.model').write_text('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Neighbor removable split caps fit test v1</metadata><resources>'+''.join(resources)+'</resources><build>'+''.join(items)+'</build></model>')
(d/'[Content_Types].xml').write_text('<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
(d/'_rels/.rels').write_text('<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
(R/'validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
