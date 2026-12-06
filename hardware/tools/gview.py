import re, numpy as np, math
from PIL import Image, ImageDraw
SC=80  # px per mm
def render(fn,Wmm=13.5,Hmm=15.5):
    img=Image.new('L',(int(Wmm*SC),int(Hmm*SC)),0); d=ImageDraw.Draw(img)
    P=lambda x,y:(x*SC+20,(Hmm-y)*SC-20)
    txt=open(fn).read(); ap={}; cur=None; x=y=0; dark=255; inreg=False; reg=[]; mode='G01'
    for m in re.finditer(r'%ADD(\d+)([CR]),([\d.]+)(?:X([\d.]+))?\*%',txt): ap[int(m.group(1))]=(m.group(2),float(m.group(3)),float(m.group(4) or 0))
    body=re.sub(r'%AD[^%]*%','',txt)
    for tok in re.findall(r'%LP[DC]\*%|[^*%]+\*',body):
        tok=tok.strip()
        if tok=='%LPD*%': dark=255; continue
        if tok=='%LPC*%': dark=0; continue
        if tok in('G36*',): inreg=True; reg=[]; continue
        if tok=='G37*':
            if len(reg)>2: d.polygon([P(*q) for q in reg],fill=dark)
            inreg=False; continue
        if tok in('G01*','G03*','G02*'): mode=tok[:3]; continue
        m=re.match(r'^D(\d+)\*$',tok)
        if m and int(m.group(1))>=10: cur=ap[int(m.group(1))]; continue
        m=re.match(r'^X(-?\d+)Y(-?\d+)(?:I(-?\d+)J(-?\d+))?D0([123])\*$',tok)
        if not m: continue
        nx,ny=int(m.group(1))/1e6,int(m.group(2))/1e6; op=m.group(5)
        if inreg:
            if op=='2': reg=[(nx,ny)]
            else: reg.append((nx,ny))
        elif op=='3':
            k,a,b=cur; r=a/2
            if k=='C': d.ellipse([P(nx-r,ny+r),P(nx+r,ny-r)],fill=dark)
            else: d.rectangle([P(nx-a/2,ny+b/2),P(nx+a/2,ny-b/2)],fill=dark)
        elif op=='1':
            k,a,b=cur; w=max(1,int(a*SC))
            if mode=='G03':
                cx,cy=x+int(m.group(3))/1e6,y+int(m.group(4))/1e6; R=math.hypot(x-cx,y-cy)
                a0=math.atan2(y-cy,x-cx); a1=math.atan2(ny-cy,nx-cx)
                if a1<=a0: a1+=2*math.pi
                pts=[(cx+R*math.cos(a0+(a1-a0)*i/20),cy+R*math.sin(a0+(a1-a0)*i/20)) for i in range(21)]
                d.line([P(*q) for q in pts],fill=dark,width=w)
            else:
                d.line([P(x,y),P(nx,ny)],fill=dark,width=w)
                r=a/2
                for qx,qy in((x,y),(nx,ny)): d.ellipse([P(qx-r,qy+r),P(qx+r,qy-r)],fill=dark)
        x,y=nx,ny
    return np.array(img)>127
def drills(fn,Wmm=13.5,Hmm=15.5):
    img=Image.new('L',(int(Wmm*SC),int(Hmm*SC)),0); d=ImageDraw.Draw(img); P=lambda x,y:(x*SC+20,(Hmm-y)*SC-20)
    t={}; cur=None
    for ln in open(fn):
        ln=ln.strip(); m=re.match(r'T(\d+)C([\d.]+)',ln)
        if m: t[m.group(1)]=float(m.group(2)); continue
        m=re.match(r'^T(\d+)$',ln)
        if m: cur=t[m.group(1)]; continue
        m=re.match(r'X([\d.]+)Y([\d.]+)',ln)
        if m:
            x,y=float(m.group(1)),float(m.group(2)); r=cur/2; d.ellipse([P(x-r,y+r),P(x+r,y-r)],fill=255)
    return np.array(img)>127
if __name__=='__main__':
    import os; B='out/gerber/UltimateFlasher.'
    L={k:render(B+k) for k in ['GTL','GBL','GTS','GBS','GTO','GBO','GTP','GKO']}; D=drills(B+'DRL')
    def comp(cu,mask,silk,mirror=False):
        h,w=cu.shape; im=np.zeros((h,w,3),np.uint8); im[:]=(20,70,35)
        im[cu]=(60,120,60); im[cu&mask]=(220,180,80); im[mask&~cu]=(140,140,100)
        im[silk]=(240,240,240); im[L['GKO']]=(230,200,40); im[D]=(10,10,10)
        return im[:,::-1] if mirror else im
    top=comp(L['GTL'],L['GTS'],L['GTO']); bot=comp(L['GBL'],L['GBS'],L['GBO'],mirror=True)
    pad=np.full((top.shape[0],30,3),255,np.uint8)
    Image.fromarray(np.hstack([top,pad,bot])).save('out/gerber_check.png'); print('ok')
