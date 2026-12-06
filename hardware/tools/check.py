import math, numpy as np, importlib
import board, route
CLR=0.15; EDGE=0.3
def segdist(a,b,c,d):
    def pd(p,a,b):
        ax,ay=a;bx,by=b;px,py=p;dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy
        t=0 if L==0 else max(0,min(1,((px-ax)*dx+(py-ay)*dy)/L))
        return math.hypot(px-ax-t*dx,py-ay-t*dy)
    def inter(a,b,c,d):
        def o(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
        if a==b or c==d: return False
        return (o(a,b,c)*o(a,b,d)<0) and (o(c,d,a)*o(c,d,b)<0)
    if inter(a,b,c,d): return 0
    return min(pd(a,c,d),pd(b,c,d),pd(c,a,b),pd(d,a,b))
def inpoly(p,poly):
    if len(poly)<3: return False
    s=None
    for i in range(len(poly)):
        a=poly[i];b=poly[(i+1)%len(poly)]
        c=(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
        if s is None: s=c>0
        elif (c>0)!=s and abs(c)>1e-12: return False
    return True
def dist(A,B):
    pa,ra=A['poly'],A['r']; pb,rb=B['poly'],B['r']
    ea=[(pa[i],pa[(i+1)%len(pa)]) for i in range(len(pa))] if len(pa)>1 else [(pa[0],pa[0])]
    eb=[(pb[i],pb[(i+1)%len(pb)]) for i in range(len(pb))] if len(pb)>1 else [(pb[0],pb[0])]
    d=min(segdist(a,b,c,e) for a,b in ea for c,e in eb)
    if any(inpoly(p,pa) for p in pb) or any(inpoly(p,pb) for p in pa): d=0
    return d-ra-rb
def objects():
    O=[]
    for p in board.pads():
        layers=['top','bottom'] if p['layer']=='tht' else [p['layer']]
        if p['shape']=='rect':
            x,y,w,h=p['x'],p['y'],p['w']/2,p['h']/2
            poly=[(x-w,y-h),(x+w,y-h),(x+w,y+h),(x-w,y+h)];r=0
        else: poly=[(p['x'],p['y'])];r=p['w']/2
        for l in layers: O.append(dict(kind='pad',id=f"{p['ref']}.{p['name']}",net=p['net'],layer=l,poly=poly,r=r,tht=p['layer']=='tht'))
    for t in route.traces():
        O.append(dict(kind='trace',id=f"tr {t['net']} ({t['x1']},{t['y1']})-({t['x2']},{t['y2']})",net=t['net'],layer=t['layer'],poly=[(t['x1'],t['y1']),(t['x2'],t['y2'])],r=t['w']/2))
    for i,(x,y,n,dr,di) in enumerate(route.VIA):
        for l in ['top','bottom']: O.append(dict(kind='via',id=f"via{i} {n} ({x},{y})",net=n,layer=l,poly=[(x,y)],r=di/2,tht=True))
    return O
def run(verbose=True):
    O=objects(); errs=[]
    for i in range(len(O)):
        for j in range(i+1,len(O)):
            A,B=O[i],O[j]
            if A['layer']!=B['layer'] or A['net']==B['net']: continue
            if A['net'].startswith('NC') and B['net'].startswith('NC'): pass
            d=dist(A,B)
            if d<CLR: errs.append((round(d,3),A['id'],B['id'],A['layer']))
    # edge
    for A in O:
        xs=[p[0] for p in A['poly']];ys=[p[1] for p in A['poly']]
        m=min(min(xs)-A['r'],min(ys)-A['r'],board.W-max(xs)-A['r'],board.H-max(ys)-A['r'])
        if m<EDGE-0.11: errs.append((round(m,3),A['id'],'EDGE',A['layer']))
    # drill-drill
    holes=[(p['x'],p['y'],p['drill']) for p in board.pads() if p['drill']]+[(x,y,dr) for x,y,n,dr,di in route.VIA]
    # connectivity (union find; overlap same layer same net, or same object across layers)
    par=list(range(len(O)))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for i in range(len(O)):
        for j in range(i+1,len(O)):
            A,B=O[i],O[j]
            if A['net']!=B['net']: continue
            same_obj = A['id']==B['id']
            if same_obj or (A['layer']==B['layer'] and dist(A,B)<=1e-6): par[f(i)]=f(j)
    # GND pour on bottom: raster flood
    res=0.025; nx,ny=int(board.W/res),int(board.H/res)
    X,Y=np.meshgrid((np.arange(nx)+.5)*res,(np.arange(ny)+.5)*res)
    blocked=(X<EDGE)|(Y<EDGE)|(X>board.W-EDGE)|(Y>board.H-EDGE)
    def mask(A,extra):
        pa=A['poly'];r=A['r']+extra
        if len(pa)==1:
            return (X-pa[0][0])**2+(Y-pa[0][1])**2<=r*r
        if len(pa)==2:
            (ax,ay),(bx,by)=pa;dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy or 1e-9
            t=np.clip(((X-ax)*dx+(Y-ay)*dy)/L,0,1)
            return (X-ax-t*dx)**2+(Y-ay-t*dy)**2<=r*r
        xs=[p[0] for p in pa];ys=[p[1] for p in pa]
        ddx=np.maximum(np.maximum(min(xs)-X,X-max(xs)),0);ddy=np.maximum(np.maximum(min(ys)-Y,Y-max(ys)),0)
        return ddx**2+ddy**2<=r*r
    bot=[ (k,A) for k,A in enumerate(O) if A['layer']=='bottom']
    for k,A in bot:
        if A['net']!='GND': blocked|=mask(A,0.25)
    from scipy import ndimage
    lab,n=ndimage.label(~blocked)
    pourcomp={}
    for k,A in bot:
        if A['net']=='GND':
            m=mask(A,0.05)&(lab>0)
            ls=set(np.unique(lab[m]))-{0}
            for l in ls: pourcomp.setdefault(l,[]).append(k)
    for l,ks in pourcomp.items():
        for k in ks[1:]: par[f(ks[0])]=f(k)
    nets={}
    for k,A in enumerate(O):
        if A['kind']=='pad' and not A['net'].startswith('NC') and A['net'] not in ('STAT','?'):
            nets.setdefault(A['net'],set()).add(f(k))
    unconn={n:len(s) for n,s in nets.items() if len(s)>1}
    if verbose:
        for e in sorted(errs): print('CLR',e)
        print('unconnected nets:',unconn)
        # report pieces
        for n in unconn:
            groups={}
            for k,A in enumerate(O):
                if A['net']==n and A['kind']=='pad': groups.setdefault(f(k),set()).add(A['id'])
            print(' ',n,list(groups.values()))
    return errs,unconn,blocked,lab
if __name__=='__main__': run()
