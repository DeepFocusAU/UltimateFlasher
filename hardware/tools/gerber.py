import math, os, board, route
from fp import FP
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
CORNER=1.0; ISO=0.25; MASK=0.05; OUT='out/gerber'; NAME='UltimateFlasher'
os.makedirs(OUT,exist_ok=True)
W,H=board.W,board.H
def f(v): return f'{int(round(v*1e6))}'
class G:
    def __init__(s,fn,func):
        s.fn=fn; s.ap={}; s.body=[]; s.n=10
        s.hdr=['%FSLAX46Y46*%','%MOMM*%',f'%TF.FileFunction,{func}*%','%LPD*%']
    def aper(s,kind,*dims):
        k=(kind,)+tuple(round(d,4) for d in dims)
        if k not in s.ap:
            s.ap[k]=s.n; s.n+=1
        return s.ap[k]
    def use(s,a): s.body.append(f'D{a}*')
    def flash(s,x,y,a): s.use(a); s.body.append(f'X{f(x)}Y{f(y)}D03*')
    def line(s,x1,y1,x2,y2,a): s.use(a); s.body+= [f'X{f(x1)}Y{f(y1)}D02*',f'X{f(x2)}Y{f(y2)}D01*']
    def region(s,pts):
        s.body.append('G36*'); s.body.append(f'X{f(pts[0][0])}Y{f(pts[0][1])}D02*')
        for x,y in pts[1:]+[pts[0]]: s.body.append(f'X{f(x)}Y{f(y)}D01*')
        s.body.append('G37*')
    def pol(s,dark): s.body.append('%LPD*%' if dark else '%LPC*%')
    def save(s):
        ad=[]
        for k,n in sorted(s.ap.items(),key=lambda t:t[1]):
            if k[0]=='C': ad.append(f'%ADD{n}C,{k[1]:.4f}*%')
            else: ad.append(f'%ADD{n}R,{k[1]:.4f}X{k[2]:.4f}*%')
        open(os.path.join(OUT,s.fn),'w').write('\n'.join(s.hdr+ad+['G01*']+s.body+['M02*'])+'\n')
def rrect(inset, n=12):
    R=max(CORNER-inset,0.01); pts=[]
    for cx,cy,a0 in [(W-CORNER,CORNER,-90),(W-CORNER,H-CORNER,0),(CORNER,H-CORNER,90),(CORNER,CORNER,180)]:
        for i in range(n+1):
            a=math.radians(a0+90*i/n); pts.append((cx+R*math.cos(a),cy+R*math.sin(a)))
    return pts
pads=board.pads(); trs=route.traces(); vias=route.VIA
def copper_objs(layer):
    o=[]
    for p in pads:
        if p['layer']==layer or p['layer']=='tht': o.append(('pad',p))
    for t in trs:
        if t['layer']==layer: o.append(('tr',t))
    for v in vias: o.append(('via',v))
    return o
def draw(g,kind,x,extra=0.0):
    if kind=='pad':
        p=x
        if p['shape']=='round': g.flash(p['x'],p['y'],g.aper('C',p['w']+extra))
        else: g.flash(p['x'],p['y'],g.aper('R',p['w']+extra,p['h']+extra))
    elif kind=='tr':
        t=x; g.line(t['x1'],t['y1'],t['x2'],t['y2'],g.aper('C',t['w']+extra))
    else:
        vx,vy,n,dr,di=x; g.flash(vx,vy,g.aper('C',di+extra))
def net(kind,x): return x[2] if kind=='via' else x['net']
# copper
for layer,fn,func in [('top',f'{NAME}.GTL','Copper,L1,Top'),('bottom',f'{NAME}.GBL','Copper,L2,Bot')]:
    g=G(fn,func); objs=copper_objs(layer)
    if layer=='bottom':
        g.region(rrect(0.3)); g.pol(False)
        for k,x in objs:
            if net(k,x)!='GND': draw(g,k,x,2*ISO)
        g.pol(True)
    for k,x in objs: draw(g,k,x)
    g.save()
# soldermask (vias tented)
for layer,fn,func in [('top',f'{NAME}.GTS','Soldermask,Top'),('bottom',f'{NAME}.GBS','Soldermask,Bot')]:
    g=G(fn,func)
    for p in pads:
        if p['layer'] in (layer,'tht'): draw(g,'pad',p,2*MASK)
    g.save()
# paste (top SMD only)
g=G(f'{NAME}.GTP','Paste,Top')
for p in pads:
    if p['layer']=='top': draw(g,'pad',p)
g.save()
G(f'{NAME}.GBP','Paste,Bot').save()
# silk
def text_regions(g,s,x,y,h,mirror):
    tp=TextPath((0,0),s,size=h/0.72,prop=FontProperties(family='DejaVu Sans',weight='bold'))
    polys=[p for p in tp.to_polygons() if len(p)>2]
    xs=[q[0] for p in polys for q in p]; ys=[q[1] for p in polys for q in p]
    cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
    def T(q): dx=q[0]-cx; return (x+(-dx if mirror else dx), y+q[1]-cy)
    def area(p): return sum(p[i][0]*p[i-1][1]-p[i-1][0]*p[i][1] for i in range(len(p)))
    def inside(pt,poly):
        c=False; n=len(poly)
        for i in range(n):
            (x1,y1),(x2,y2)=poly[i],poly[i-1]
            if (y1>pt[1])!=(y2>pt[1]) and pt[0]<(x2-x1)*(pt[1]-y1)/(y2-y1)+x1: c=not c
        return c
    holes=[any(inside(p[0],q) for q in polys if q is not p and abs(area(q))>abs(area(p))) for p in polys]
    for p,hl in zip(polys,holes):
        if not hl: g.region([T(q) for q in p])
    g.pol(False)
    for p,hl in zip(polys,holes):
        if hl: g.region([T(q) for q in p])
    g.pol(True)
gt=G(f'{NAME}.GTO','Legend,Top')
a=gt.aper('C',0.15)
for ref,(fpn,x,y,r,*_ ) in board.PARTS.items():
    def tr(px,py):
        c,s_=round(math.cos(math.radians(r)),9),round(math.sin(math.radians(r)),9); return (x+px*c-py*s_, y+px*s_+py*c)
    if fpn=='SOIC8': gt.flash(*tr(-1.6,2.0),gt.aper('C',0.36))
    if fpn=='SOT23-5': gt.flash(*tr(-1.55,-1.2),gt.aper('C',0.3))
    if fpn=='SOD323': gt.line(*tr(-0.55,-0.55),*tr(-0.55,0.55),a)
gt.save()
gb=G(f'{NAME}.GBO','Legend,Bot')
for ref,(s,tx,ty) in board.SILK.items(): text_regions(gb,s,tx,ty,0.8,True)
text_regions(gb,'UF v1',4.6,9.4,0.8,True)
gb.save()
# outline with arcs
g=G(f'{NAME}.GKO','Profile,NP'); a=g.aper('C',0.1); R=CORNER
g.body+=['G75*',f'D{a}*',f'X{f(R)}Y{f(0)}D02*',f'X{f(W-R)}Y{f(0)}D01*',
 'G03*',f'X{f(W)}Y{f(R)}I{f(0)}J{f(R)}D01*','G01*',f'X{f(W)}Y{f(H-R)}D01*',
 'G03*',f'X{f(W-R)}Y{f(H)}I{f(-R)}J{f(0)}D01*','G01*',f'X{f(R)}Y{f(H)}D01*',
 'G03*',f'X{f(0)}Y{f(H-R)}I{f(0)}J{f(-R)}D01*','G01*',f'X{f(0)}Y{f(R)}D01*',
 'G03*',f'X{f(R)}Y{f(0)}I{f(R)}J{f(0)}D01*','G01*']
g.save()
# Excellon drill (all plated)
holes={}
for p in pads:
    if p['drill']: holes.setdefault(p['drill'],[]).append((p['x'],p['y']))
for x,y,n,dr,di in vias: holes.setdefault(dr,[]).append((x,y))
L=['M48',';UltimateFlasher PTH drill','METRIC,TZ','FMAT,2']
tools=sorted(holes)
for i,d in enumerate(tools,1): L.append(f'T{i}C{d:.3f}')
L.append('%'); L.append('G90'); L.append('G05')
for i,d in enumerate(tools,1):
    L.append(f'T{i}')
    for x,y in holes[d]: L.append(f'X{x:.3f}Y{y:.3f}')
L.append('M30')
open(os.path.join(OUT,f'{NAME}.DRL'),'w').write('\n'.join(L)+'\n')
print(sorted(os.listdir(OUT)), {d:len(v) for d,v in holes.items()})
