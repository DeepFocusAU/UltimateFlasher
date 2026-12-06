import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp, math
import board, route, check
from fp import BODY
def cap(ax,x1,y1,x2,y2,w,c,a=1,z=1):
    r=w/2; dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy)
    if L>0:
        nx,ny=-dy/L*r,dx/L*r
        ax.add_patch(mp.Polygon([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)],fc=c,ec='none',alpha=a,zorder=z))
    for x,y in((x1,y1),(x2,y2)): ax.add_patch(mp.Circle((x,y),r,fc=c,ec='none',alpha=a,zorder=z))
def draw(ax,side):
    _,_,blocked,lab=check.run(verbose=False)
    ax.add_patch(mp.FancyBboxPatch((1.0,1.0),board.W-2,board.H-2,boxstyle='round,pad=1.0',fc='#0f3d1e',ec='#e0c040',lw=1.5,zorder=0))
    if side=='bottom':
        import numpy as np
        pour=np.ma.masked_where(blocked,np.ones_like(blocked,dtype=float))
        ax.imshow(pour,extent=(0,board.W,0,board.H),origin='lower',cmap='Blues',vmin=0,vmax=2.2,alpha=.55,zorder=1)
    col={'top':'#c8463a','bottom':'#3a72c8'}[side]
    for t in route.traces():
        if t['layer']==side: cap(ax,t['x1'],t['y1'],t['x2'],t['y2'],t['w'],col,.95,2)
    for p in board.pads():
        if p['layer'] not in (side,'tht'): continue
        if p['shape']=='rect': ax.add_patch(mp.Rectangle((p['x']-p['w']/2,p['y']-p['h']/2),p['w'],p['h'],fc='#e6c35c',ec='none',zorder=3))
        else: ax.add_patch(mp.Circle((p['x'],p['y']),p['w']/2,fc='#e6c35c',ec='none',zorder=3))
        if p['drill']: ax.add_patch(mp.Circle((p['x'],p['y']),p['drill']/2,fc='#111',zorder=4))
    for x,y,n,dr,di in route.VIA:
        ax.add_patch(mp.Circle((x,y),di/2,fc='#d9b34a',zorder=3)); ax.add_patch(mp.Circle((x,y),dr/2,fc='#111',zorder=4))
    for ref,(f,x,y,r,val,*_ ) in board.PARTS.items():
        if f.startswith('PAD'):
            ax.text(x,y+(-1.3 if y>3 else 1.3) if x<11 else y-1.3,val,fontsize=7,ha='center',va='center',color='w',zorder=6,weight='bold')
        elif side=='top' and f in BODY:
            bw,bh=BODY[f]
            if r%180==90: bw,bh=bh,bw
            ax.add_patch(mp.Rectangle((x-bw/2,y-bh/2),bw,bh,fc='none',ec='w',lw=.6,ls='--',zorder=5,alpha=.7))
            ax.text(x,y,ref,fontsize=6.5 if f in('SOIC8','SOT23-5','SOT23') else 5,ha='center',va='center',color='w',zorder=6,weight='bold')
        elif side=='bottom' and f=='TP': ax.text(x,y-0.8,'UPDI',fontsize=6,ha='center',color='w',zorder=6,weight='bold')
    ax.set_xlim(-0.4,board.W+.4); ax.set_ylim(-0.4,board.H+.4); ax.set_aspect('equal')
    ax.set_title(f'{side} side' + (' (viewed from top, X-ray)' if side=='bottom' else ''),fontsize=10)
    ax.set_xticks(range(0,13,2)); ax.set_yticks(range(0,16,2)); ax.tick_params(labelsize=7)
fig,axs=plt.subplots(1,2,figsize=(11,6.4),dpi=150)
draw(axs[0],'top'); draw(axs[1],'bottom')
fig.suptitle(f'UltimateFlasher v1 — {board.W:.2f} x {board.H:.2f} mm, 2-layer, R1.0 corners (mm grid)',fontsize=12,y=0.995)
fig.tight_layout(rect=(0,0,1,0.96)); fig.savefig('out/UltimateFlasher_preview.png'); print('ok')
