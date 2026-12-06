import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp, sys, importlib
import board; from fp import BODY
def render(fn, traces=[], vias=[], scale=60):
    fig,ax=plt.subplots(figsize=(board.W*0.75,board.H*0.75),dpi=110)
    ax.add_patch(mp.Rectangle((0,0),board.W,board.H,fc='#1d5e2f',ec='y'))
    for t in traces:
        if t['layer']=='bottom':
            ax.plot([t['x1'],t['x2']],[t['y1'],t['y2']],color='#3a7bd5',lw=t['w']*scale/1.6,solid_capstyle='round',alpha=.8)
    for t in traces:
        if t['layer']=='top':
            ax.plot([t['x1'],t['x2']],[t['y1'],t['y2']],color='#d94a3a',lw=t['w']*scale/1.6,solid_capstyle='round',alpha=.85)
    for p in board.pads():
        c='#e8b84a' if p['layer']=='top' else '#c9c9c9'
        if p['shape']=='rect': ax.add_patch(mp.Rectangle((p['x']-p['w']/2,p['y']-p['h']/2),p['w'],p['h'],fc=c,ec='k',lw=.3))
        else:
            ax.add_patch(mp.Circle((p['x'],p['y']),p['w']/2,fc=c,ec='k',lw=.3)); ax.add_patch(mp.Circle((p['x'],p['y']),p['drill']/2,fc='k'))
        ax.text(p['x'],p['y'],p['net'],fontsize=4,ha='center',va='center',color='k')
    for v in vias:
        ax.add_patch(mp.Circle((v['x'],v['y']),0.3,fc='#c9c9c9',ec='k',lw=.3)); ax.add_patch(mp.Circle((v['x'],v['y']),0.15,fc='k'))
    for ref,(f,x,y,r,val,*_) in board.PARTS.items():
        if f in BODY:
            ax.text(x,y,ref,fontsize=6,ha='center',va='center',color='w',weight='bold',alpha=.9)
        else: ax.text(x,y+1.15,val,fontsize=5,ha='center',color='w')
    ax.set_xlim(-0.5,board.W+.5); ax.set_ylim(-0.5,board.H+.5); ax.set_aspect('equal'); ax.grid(alpha=.2)
    ax.set_xticks(range(0,int(board.W)+1)); ax.set_yticks(range(0,int(board.H)+1))
    fig.savefig(fn,bbox_inches='tight'); plt.close(fig)
if __name__=='__main__': render('place.png')
