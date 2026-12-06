import math, board, check
def outline(R,n=60):
    W,H=board.W,board.H; pts=[]
    for cx,cy,a0 in [(W-R,R,-90),(W-R,H-R,0),(R,H-R,90),(R,R,180)]:
        for i in range(n+1):
            a=math.radians(a0+90*i/n); pts.append((cx+R*math.cos(a),cy+R*math.sin(a)))
    return pts
def run(R):
    pts=outline(R); segs=list(zip(pts,pts[1:]+pts[:1]))
    res=[]
    for o in check.objects():
        d=min(check.dist(o,dict(poly=[a,b],r=0)) for a,b in segs)
        res.append((round(d,3),o['id']))
    return sorted(res)[:6]
for R in (0.8,1.0,1.5):
    print(R,run(R)[:4])
