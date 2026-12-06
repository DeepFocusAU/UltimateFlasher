import math
# pad: dict(name, x, y, w, h, shape('rect'|'round'), layer('top'|'tht'), drill)
def smd(name,x,y,w,h): return dict(name=name,x=x,y=y,w=w,h=h,shape='rect',layer='top',drill=0)
def tht(name,d,drill): return dict(name=name,x=0,y=0,w=d,h=d,shape='round',layer='tht',drill=drill)
FP = {
 'SOIC8': [smd(str(i+1), -2.7, 1.905-1.27*i, 1.55,0.6) for i in range(4)] +
          [smd(str(i+5), 2.7, -1.905+1.27*i, 1.55,0.6) for i in range(4)],
 'SOT23-5': [smd('1',-0.95,-1.2,0.6,1.0),smd('2',0,-1.2,0.6,1.0),smd('3',0.95,-1.2,0.6,1.0),
             smd('4',0.95,1.2,0.6,1.0),smd('5',-0.95,1.2,0.6,1.0)],
 'SOT23':   [smd('1',-0.95,-1.15,0.7,1.0),smd('2',0.95,-1.15,0.7,1.0),smd('3',0,1.15,0.9,1.0)],
 'SOD323':  [smd('C',-1.15,0,0.7,0.6),smd('A',1.15,0,0.7,0.6)],
 'R0402':   [smd('1',-0.5,0,0.55,0.6),smd('2',0.5,0,0.55,0.6)],
 'C0603':   [smd('1',-0.8,0,0.8,0.95),smd('2',0.8,0,0.8,0.95)],
 'PAD_L':   [tht('1',1.7,0.9)],
 'PAD_S':   [tht('1',1.4,0.7)],
 'TP':      [dict(name='1',x=0,y=0,w=1.0,h=1.0,shape='round',layer='bottom',drill=0)],
}
BODY = {'SOIC8':(3.9,4.9),'SOT23-5':(2.9,1.6),'SOT23':(2.9,1.3),'SOD323':(1.7,1.25),'R0402':(1.0,0.5),'C0603':(1.6,0.8)}  # (x,y) unrotated
def rot(x,y,r):
    a=math.radians(r); c,s=round(math.cos(a),9),round(math.sin(a),9)
    return x*c-y*s, x*s+y*c
def place(fpname,X,Y,r):
    out=[]
    for p in FP[fpname]:
        q=dict(p); dx,dy=rot(p['x'],p['y'],r); q['x']=X+dx; q['y']=Y+dy
        if r%180==90: q['w'],q['h']=p['h'],p['w']
        out.append(q)
    return out
