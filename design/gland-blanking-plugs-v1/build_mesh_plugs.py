from pathlib import Path
from math import sin,cos,pi,sqrt,ceil
from collections import Counter
import json,shutil
R=Path(__file__).resolve().parent
N=144;pitch=2.;depth=.8
specs=[('PG7',12.1,10.,24.,20.,55.,1),('PG13.5',20.,18.,32.,28.,110.,2),('NPT-3-8',16.5,14.5,29.,25.,170.,3)]
def ridge(z,theta,wide=0):
 d=abs((z-theta*pitch/(2*pi)+pitch/2)%pitch-pitch/2)
 return max(0,min(1,(.65+wide-d)/.43))
def notch(theta,count):
 # Wide easy-count V grooves on one edge identify1/2/3; no lettering support.
 return max([max(0,1-abs(theta-(.22+k*.16))/.045)*.65 for k in range(count)]+[0])
def circlemesh(levels,rfunc,cx,cy,closed=True,innerfunc=None):
 pts=[];faces=[]
 for z,kind in levels:
  for j in range(N):
   a=2*pi*j/N;r=rfunc(z,a,kind);pts.append((cx+r*cos(a),cy+r*sin(a),z))
 def join(offset,reverse=False):
  for k in range(len(levels)-1):
   for j in range(N):
    a=offset+k*N+j;b=offset+k*N+(j+1)%N;c=offset+(k+1)*N+(j+1)%N;d=offset+(k+1)*N+j
    faces.extend([(a,c,b),(a,d,c)] if reverse else [(a,b,c),(a,c,d)])
 join(0)
 if innerfunc:
  off=len(pts)
  for z,_ in levels:
   for j in range(N):
    a=2*pi*j/N;r=innerfunc(z,a);pts.append((cx+r*cos(a),cy+r*sin(a),z))
  join(off,True)
  for k,rev in [(0,True),(len(levels)-1,False)]:
   for j in range(N):
    a=k*N+j;b=k*N+(j+1)%N;c=off+k*N+(j+1)%N;d=off+k*N+j
    faces.extend([(a,c,b),(a,d,c)] if rev else [(a,b,c),(a,c,d)])
 else:
  for k,rev in [(0,True),(len(levels)-1,False)]:
   c=len(pts);pts.append((cx,cy,levels[k][0]))
   for j in range(N):
    a=k*N+j;b=k*N+(j+1)%N;faces.append((c,b,a) if rev else (c,a,b))
 return pts,faces
objects=[];report={}
for name,neck,major,flange,af,x,ticks in specs:
 root=major/2-depth
 levels=[(0,'flange'),(3,'flange'),(3,'neck'),(4,'neck'),(4,'thread')]+[(4+14*k/120,'thread') for k in range(1,121)]
 def outer(z,a,kind):
  if kind=='flange':return flange/2-notch(a,ticks)
  if kind=='neck':return neck/2
  r=root+depth*ridge(z-4,a)
  return min(r,major/2-max(0,z-17.2))
 objects.append((name+'-plug',*circlemesh(levels,outer,x,110)))
 nutlevels=[(6*k/60,'nut') for k in range(61)]
 def nutout(z,a,kind):return af/2/cos((a+pi/6)%(pi/3)-pi/6)-notch(a,ticks)
 def nutin(z,a):return max(root+.30+depth*ridge(z,a,.12),major/2+.65-min(z,6-z))
 objects.append((name+'-nut',*circlemesh(nutlevels,nutout,x,160,innerfunc=nutin)))
 report[name]={'stem_clearance_neck_mm':neck,'custom_thread_major_mm':major,'root_diameter_mm':2*root,'pitch_mm':pitch,'thread_depth_mm':depth,'flange_mm':flange,'nut_across_flats_mm':af,'nut_radial_clearance_mm':.30,'nut_axial_profile_clearance_mm':.12,'nut_height_mm':6,'stem_above_flange_mm':15,'total_plug_height_mm':18,'wall_range_mm':[1,8],'matching_notch_count':ticks}
resources=[];items=[];checks={}
for i,(name,pts,faces) in enumerate(objects,1):
 edges=Counter();volume=0
 for a,b,c in faces:
  for e in [(a,b),(b,c),(c,a)]:edges[tuple(sorted(e))]+=1
  u,v,w=pts[a],pts[b],pts[c]
  volume+=(u[0]*(v[1]*w[2]-v[2]*w[1])+u[1]*(v[2]*w[0]-v[0]*w[2])+u[2]*(v[0]*w[1]-v[1]*w[0]))/6
 assert all(v==2 for v in edges.values()),name
 assert volume>0,(name,volume)
 bb=[[min(q[j] for q in pts),max(q[j] for q in pts)] for j in range(3)]
 assert bb[0][0]>0 and bb[0][1]<256 and bb[1][0]>0 and bb[1][1]<256 and bb[2][0]==0
 assert abs(bb[2][1]-(18 if name.endswith('plug') else 6))<.001
 checks[name]={'closed_edges':True,'positive_volume_mm3':volume,'bounds_mm':bb,'vertices':len(pts),'triangles':len(faces)}
 # ASCII STL is uncompressed plain text, not an archive.
 with (R/'parts'/f'{name}.stl').open('w') as f:
  f.write('solid '+name+'\n')
  for tri in faces:
   f.write(' facet normal 0 0 0\n  outer loop\n')
   for j in tri:f.write('   vertex %.6f %.6f %.6f\n'%pts[j])
   f.write('  endloop\n endfacet\n')
  f.write('endsolid '+name+'\n')
 vs=''.join('<vertex x="%.6f" y="%.6f" z="%.6f"/>'%q for q in pts)
 ts=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%q for q in faces)
 resources.append(f'<object id="{i}" type="model" name="{name}"><mesh><vertices>{vs}</vertices><triangles>{ts}</triangles></mesh></object>');items.append(f'<item objectid="{i}"/>')
# Analytic radial fit check, phase aligned at nut bottom8mm (4mm offset from male thread start).
minimum=1e9
for name,neck,major,flange,af,x,ticks in specs:
 root=major/2-depth
 for j in range(N):
  a=j*2*pi/N
  for k in range(61):
   z=k*.1
   male=root+depth*ridge(z+4,a)
   female=max(root+.30+depth*ridge(z,a,.12),major/2+.65-min(z,6-z))
   minimum=min(minimum,female-male)
assert minimum>=.29999
out=R/'3mf-source';(out/'3D').mkdir(exist_ok=True,parents=True);(out/'_rels').mkdir(exist_ok=True)
(out/'3D/3dmodel.model').write_text('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Three gland-hole plugs and matching hand nuts</metadata><resources>'+''.join(resources)+'</resources><build>'+''.join(items)+'</build></model>')
(out/'[Content_Types].xml').write_text('<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
(out/'_rels/.rels').write_text('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
(R/'validation.json').write_text(json.dumps({'specs':report,'objects':checks,'thread_radial_clearance_min_mm':minimum,'plate_mm':[256,256],'fit_status':'No physical fit/seal test. Plain through-hole plugs; custom matching threads, not PG/NPT pipe-thread plugs.'},indent=2))
print(json.dumps({'objects':len(objects),'closed_edges':True,'positive_volumes':True,'full_stem_heights_mm':18,'thread_radial_clearance_min_mm':minimum}))
