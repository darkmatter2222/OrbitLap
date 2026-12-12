"""Run with CadQuery 2.7. All dimensions in mm, Z=0 at motor face."""
from pathlib import Path
import cadquery as c, math,json, shutil
P=Path(__file__).resolve().parent
for folder in ('Print','Fit','Options'): (P/folder).mkdir(exist_ok=True)
# Adjust after gauging. D_HEIGHT is measured across the shaft from the flat.
D_HEIGHT=4.5
SHAFT=5.0
BEAM=1.2
SOCKET=32.4
JOURNAL=19.90
def box(w,d,h,z,x=0,y=0,r=0):
 a=c.Workplane('XY').box(w,d,h,centered=(True,True,False))
 if r:a=a.edges('|Z').fillet(r)
 return a.translate((x,y,z))
def cy(d,z,t,x=0,y=0):
 return c.Workplane('XY').circle(d/2).extrude(t-z).translate((x,y,z))
def rim(a,b,z,t,r):
 return box(a,a,t-z,z,r=r).cut(box(b,b,t-z+2,z-1,r=r-(a-b)/2))
def cham(a,v=.4):return a.edges('>Z').chamfer(v)
def export(a,path,invert=False):
 assert a.val().isValid() and len(a.solids().vals())==1,path
 if invert:a=a.rotate((0,0,0),(1,0,0),180)
 a=a.translate((0,0,-a.val().BoundingBox().zmin))
 c.exporters.export(a,str(P/(path+'.stl')),tolerance=.025,angularTolerance=.075)
def dbore(clear,z,t):
 return cy(SHAFT+clear,z,t).cut(box(10,12,t-z+2,z-1,5+D_HEIGHT-SHAFT/2+clear/2))
def rotor(clear=.2,j=JOURNAL):
 a=cy(28,5.2,14.6).edges('%Circle').fillet(.65)
 a=a.union(cy(23,14.6,15,-3)).union(cham(cy(j,15,21.8,-3),.35))
 a=a.cut(dbore(clear,4,23))
 # M3 nut is loaded from below. Hex spans 5.5 across flats, relieved rectangular pocket.
 a=a.cut(box(2.85,5.95,9.05,4.95,7))
 a=a.cut(c.Workplane('YZ',origin=(0,0,10.65)).circle(1.85).extrude(16))
 return a
# Across-flats along Y, corners along Z. Assembly screw axis 10.65.
hub=rotor()
export(hub,'Print/05_cam_B2')
# Coupons read from the narrow end. Identical bore and journal dimensions to matching cam.
g=box(52,12,4,0,0,0,2).cut(cy(4,-1,5,-21))
for x,v in zip((-12,2,16),(.1,.2,.35)):g=g.cut(dbore(v,-1,5).translate((x,0,0)))
export(g,'Fit/Shaft_A_B_C_from_marker')
for i,j in enumerate((19.75,19.90,20.05),1):
 export(cham(cy(j,0,5),.35).cut(cy(12,-1,6)),f'Fit/Journal_{i}')
 for letter,v in zip('ABC',(.10,.20,.35)):
  if letter+str(i)!='B2':export(rotor(v,j),'Options/Cam_'+letter+str(i))
for s in (32.15,32.4,32.7):export(cy(39,0,4).cut(cy(s,-1,5)),'Fit/Cup_'+str(s).replace('.','p'))
# Original desk legs and unchanged mounting centres.
leg=box(16,16,45,-45).cut(cy(3.3,-13,1))
foot=box(42,24,6,-45,13,0,3)
rib=c.Workplane('XZ').polyline([(7,-39),(16,-39),(7,-23)]).close().extrude(3,both=True)
leg=leg.union(foot).union(rib).cut(c.Workplane('XY').center(22,0).slot2D(12,5.5).extrude(8).translate((0,0,-46)))
export(leg,'Print/06_V1_leg_print_four')
# Mid-plane split for illustrative bearing races
inner=cy(23.8,15,22).cut(cy(20,14,23))
outer=cy(32,15,22).cut(cy(28,14,23))
seal=cy(28,15.4,21.6).cut(cy(23.8,15,22))
motor=box(42,42,40,-40,r=3).union(cy(22,0,2)).union(dbore(0,2,23))
def axis(d,x,L):return c.Workplane('YZ',origin=(x,0,10.65)).circle(d/2).extrude(L)
nut=c.Workplane('YZ',origin=(5.8,0,10.65)).polygon(6,6.35).extrude(2.4).rotate((0,0,10.65),(1,0,10.65),90).cut(axis(3,5,4))
screw=axis(3,2,10)
# Motor face = z0. Bolted leaf stage at 16.5 to 32.5.
pairs=lambda x,y:[(i*x,j*y) for i in (-1,1) for j in (-1,1)]
mounts=pairs(80,60)
bolts=pairs(20,34)
clamps=pairs(34,16)
base=box(184,184,4,0,r=13).union(rim(184,178,4,8,13).edges('>Z').fillet(1.1))
base=base.union(cy(60,4,8.5).cut(cy(54,3,10)).edges('>Z').fillet(.8)).cut(cy(23,-1,6))
for x,y in pairs(15.5,15.5):base=base.cut(cy(3.5,-1,6,x,y))
for x,y in pairs(55,55):base=base.cut(cy(4.5,-1,6,x,y))
for x,y in mounts:base=base.union(cy(14,4,16.5,x,y)).cut(cy(3.35,5,17,x,y))
for x,y in pairs(25,25):base=base.union(cy(9,4,15.5,x,y).edges('>Z').fillet(.6))
export(base,'Print/01_tray')
Z=16.5
def slab(w,h,x,y,r=0):return box(w,h,16,Z,x,y,r)
def frame(d=32.4,rigid=False):
 fixed=rim(168,152,Z,32.5,13)
 mid=rim(122,110,Z,32.5,9)
 core=slab(80,80,0,0,6).union(box(76,76,2,32.5,r=5)).cut(cy(d,15,23.7)).cut(cy(27,23.6,36))
 for x,y in bolts+clamps:core=core.cut(cy(2.55,15,36,x,y))
 for sign in (-1,1):
  fixed=fixed.union(slab(14,9,sign*73,-59,1.4))
  mid=mid.union(slab(16,9,sign*63,59,1.4))
  mid=mid.union(slab(13,8,-51,sign*48,1.4))
  core=core.union(slab(10,17,41,sign*42,1.5))
 for x,y in mounts:fixed=fixed.cut(cy(4.6,15,34,x,y))
 if rigid:return fixed,mid,core
 a=fixed.union(mid).union(core)
 for sign in (-1,1):
  a=a.union(slab(BEAM,118,sign*68,0)).union(slab(91,BEAM,0,sign*48))
 # Blend only at beam ends
 def root(e):
  x,y=abs(e.Center().x),abs(e.Center().y)
  return (abs(x-68)<.8 and abs(y-54.5)<.01) or (abs(y-48)<.8 and (abs(x-44.5)<.01 or abs(x-36)<.01))
 sel=a.edges('|Z').filter(root)
 print('root edges',sel.size(),flush=True)
 assert sel.size()==16
 return sel.fillet(1.2)
stage=frame(SOCKET)
export(stage,'Print/02_flexure_32p4')
for d in (32.15,32.7):export(frame(d),'Options/Stage_'+str(d).replace('.','p'))
# Fixed pad bed with lower side shelves. Top of bed = 39.5.
deck=box(94,94,3,32.5,r=10).edges('>Z').fillet(.65)
deck=deck.union(box(48.4,90,4,35.5,r=6).edges('>Z').fillet(.55))
for s in [-1,1]:deck=deck.union(box(42,3.5,1.6,39.5,0,s*29,1.6).edges('>Z').fillet(.7))
for x,y in bolts:deck=deck.cut(cy(3.6,31,42,x,y)).cut(cy(6.6,36,42,x,y))
for x,y in clamps:deck=deck.cut(cy(3.6,31,37,x,y))
deck=deck.translate((0,0,2))
export(deck,'Print/03_pad_bed')
jaw=box(15,46,5.7,0,0,0,2.5).edges('>Z').fillet(.75)
for y in [-16,16]:
 for h,w in [(-1,3.6),(2.25,6.8)]:
  jaw=jaw.cut(c.Workplane('XY',origin=(0,y,h)).slot2D(w+5,w).extrude(9))
export(jaw,'Print/04_jaw_print_two')
def jaw_at(s,gap=50.8):return jaw.translate((s*(gap/2+7.5),0,37.5))
parts={}
def add(n,a,col):parts[n]=(a,col)
add('Tray',base,'#284863')
for i,(x,y) in enumerate(pairs(55,55)):add('Leg'+str(i),leg.rotate((0,0,0),(0,0,1),180 if x<0 else 0).translate((x,y,0)),'#44627c')
for n,a,col in [('Motor',motor,'#475767'),('Frame',stage,'#d18c29'),('Bed',deck,'#14877e'),('Cam',hub,'#ff8c37'),('Nut',nut,'#8c98a3'),('Grub',screw,'#354553'),('Pad',box(50.8,50.8,3.6,41.5,r=9),'#bb85df')]:add(n,a,col)
for s in [-1,1]:add('Jaw'+str(s),jaw_at(s),'#76d2bd')
for n,a in [('Inner',inner),('Outer',outer),('Seal',seal)]:add(n,a,'#9faeb9' if n!='Seal' else '#243345')
for i,(x,y) in enumerate(bolts+clamps+mounts):
 z=38 if i<4 else 39.75 if i<8 else 32.5
 dia=3 if i<8 else 4
 length=12 if i<8 else 25
 fast=cy(dia,z-length,z,x,y).union(cy(5.5 if i<8 else 7,z,z+dia,x,y))
 fast=fast.cut(c.Workplane('XY',origin=(x,y,z+1)).polygon(6,2.88 if i<8 else 3.46).extrude(4))
 add('Bolt'+str(i),fast,'#8c9eaf')
# Neutral frame reference. Drive subassembly is separate, as its bearing always sits off centre.
for name,group in [('Neutral_stage',set(parts)-{'Motor','Cam','Nut','Grub','Inner','Outer','Seal'}),('Drive_at_left',{'Motor','Cam','Nut','Grub','Inner','Outer','Seal'})]:
 asm=c.Assembly()
 for n in sorted(group):
  a,col=parts[n]
  if n in ['Outer','Inner','Seal']:a=a.translate((-3,0,0))
  asm.add(a,name=n,color=c.Color(col))
 asm.save(str(P/(name+'.step')))
if __name__=='__main__':
 # Rigid clearance envelopes. Flexible leaves are checked separately by planar bounds.
 fixed,mid,core=frame(32.15,True)
 def clear(a,b,tag):
  volume=a.intersect(b).val().Volume()
  assert volume<1e-5,(tag,volume)
 for x in (-3,0,3):
  clear(fixed,mid.translate((x,0,0)),'frame')
 for y in (-3,0,3):
  clear(mid,core.translate((0,y,0)),'carrier')
 for x in (-3,3):
  for y in (-3,3):
   clear(base,core.translate((x,y,-1)),'base')
 clear(base,axis(3.5,12,95),'driver')
 for x,y in pairs(15.5,15.5):clear(base,cy(6,4,7,x,y),'motor heads')
 for gap in (49.6,54.4):
  for side in [-1,1]:
   j=jaw_at(side,gap)
   clear(deck,j,'jaw')
   for i in range(4,8):clear(j,parts['Bolt'+str(i)][0],'jaw slot')
 for i in range(8):clear(deck,parts['Bolt'+str(i)][0],'deck bolts')
 for i in range(8,12):clear(stage,parts['Bolt'+str(i)][0],'mounts')
 # Export tessellations only when rendering illustrations.
 import os
 if os.getenv('ILLUSTRATE'):
  for n,(a,col) in parts.items():
   c.exporters.export(a,str(P.parent/('v3_'+n+'.stl')),tolerance=.06,angularTolerance=.16)
 print('Rigid extremes and fastener clearances passed.')
