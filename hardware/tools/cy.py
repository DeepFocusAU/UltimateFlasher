import board
from fp import BODY
def boxes():
    bb={}
    for p in board.pads():
        if p['ref'].startswith('J') or p['ref']=='TP1': continue
        b=bb.setdefault(p['ref'],[1e9,1e9,-1e9,-1e9])
        b[0]=min(b[0],p['x']-p['w']/2);b[1]=min(b[1],p['y']-p['h']/2);b[2]=max(b[2],p['x']+p['w']/2);b[3]=max(b[3],p['y']+p['h']/2)
    for ref,(f,x,y,r,*_) in board.PARTS.items():
        if ref in bb and f in BODY:
            bw,bh=BODY[f]
            if r%180==90: bw,bh=bh,bw
            b=bb[ref]; b[0]=min(b[0],x-bw/2);b[1]=min(b[1],y-bh/2);b[2]=max(b[2],x+bw/2);b[3]=max(b[3],y+bh/2)
    return bb
def run(th=0.2):
    bb=boxes(); refs=list(bb); bad=[]
    for i in range(len(refs)):
      for j in range(i+1,len(refs)):
        a,b=bb[refs[i]],bb[refs[j]]
        dx=max(b[0]-a[2],a[0]-b[2],0); dy=max(b[1]-a[3],a[1]-b[3],0)
        g=(dx*dx+dy*dy)**.5 if (dx>0 or dy>0) else -min(a[2]-b[0],b[2]-a[0],a[3]-b[1],b[3]-a[1])
        if g<th: bad.append((refs[i],refs[j],round(g,3)))
    # THT pad keepout vs parts
    for p in board.pads():
        if p['layer']!='tht': continue
        for ref,b in bb.items():
            dx=max(b[0]-p['x'],p['x']-b[2],0); dy=max(b[1]-p['y'],p['y']-b[3],0)
            g=(dx*dx+dy*dy)**.5-p['w']/2
            if g<th: bad.append((p['ref'],ref,round(g,3)))
    return bad
if __name__=='__main__':
    for x in run(): print(x)
