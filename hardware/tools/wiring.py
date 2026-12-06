import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp
import board
S=5.0  # scale board mm -> diagram units
OX,OY=60,40  # board origin in diagram
fig,ax=plt.subplots(figsize=(13,9),dpi=130)
ax.set_xlim(0,200); ax.set_ylim(0,140); ax.set_aspect('equal'); ax.axis('off')
W,H=board.W*S,board.H*S
ax.add_patch(mp.FancyBboxPatch((OX+S,OY+S),W-2*S,H-2*S,boxstyle=f'round,pad={S}',fc='#1d5e2f',ec='#c9a227',lw=2,zorder=1))
ax.text(OX+W/2,OY+H/2+4,'UltimateFlasher',color='w',ha='center',fontsize=11,weight='bold',zorder=3)
ax.text(OX+W/2,OY+H/2-2,'top view (parts side)',color='#cfe',ha='center',fontsize=8,zorder=3)
pads={}
for ref,(f,x,y,r,val,*_ ) in board.PARTS.items():
    if f.startswith('PAD'):
        X,Y=OX+x*S,OY+y*S; pads[val]=(X,Y)
        rr=(0.85 if f=='PAD_L' else 0.7)*S
        ax.add_patch(mp.Circle((X,Y),rr,fc='#e6c35c',ec='k',lw=.6,zorder=4)); ax.add_patch(mp.Circle((X,Y),rr*.5,fc='#222',zorder=5))
        ax.text(X,Y+(-rr-2.2 if y>7 else rr+1.2),val,ha='center',fontsize=7.5,color='w',weight='bold',zorder=6)
tp=board.PARTS['TP1']; ax.add_patch(mp.Circle((OX+tp[1]*S,OY+tp[2]*S),.5*S,fc='none',ec='#9cf',lw=1.2,ls='--',zorder=4))
ax.text(OX+tp[1]*S+9,OY+tp[2]*S-1.5,'UPDI pad\n(bottom)',ha='center',fontsize=7,color='#9cf',zorder=6)
RED,BLK,YEL,BLU='#d62728','#222222','#e0a800','#1f77b4'
def wire(p,pts,c,lw=2.4):
    xs=[p[0]]+[q[0] for q in pts]; ys=[p[1]]+[q[1] for q in pts]
    ax.plot(xs,ys,color=c,lw=lw,solid_capstyle='round',zorder=2)
def box(x,y,w,h,title,sub,fc):
    ax.add_patch(mp.FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.8',fc=fc,ec='#444',lw=1,zorder=2))
    ax.text(x+w/2,y+h-3.5,title,ha='center',fontsize=9.5,weight='bold',zorder=3)
    ax.text(x+w/2,y+h/2-3,sub,ha='center',va='center',fontsize=7.2,zorder=3,color='#333')
# 18650 cell (right)
cx,cy=150,62
ax.add_patch(mp.FancyBboxPatch((cx,cy),40,14,boxstyle='round,pad=0.5',fc='#4a7bd1',ec='#223',lw=1,zorder=2))
ax.add_patch(mp.Rectangle((cx+40,cy+4),2.5,6,fc='#bbb',ec='#555',zorder=2))
ax.text(cx+20,cy+7,'18650  (protected cell)',ha='center',va='center',color='w',fontsize=8.5,weight='bold',zorder=3)
ax.text(cx+44,cy+14,'+',fontsize=12,color=RED,weight='bold'); ax.text(cx-4,cy+14,'−',fontsize=12,color=BLK,weight='bold')
wire(pads['BAT+'],[(pads['BAT+'][0]+12,pads['BAT+'][1]),(140,pads['BAT+'][1]),(140,88),(cx+46,88),(cx+46,cy+7),(cx+42.5,cy+7)],RED)
wire(pads['BAT-'],[(pads['BAT-'][0],35),(136,35),(136,cy+7),(cx,cy+7)],BLK)
# LED B (top right)
box(140,102,46,26,'LED B','Cree XM-L on 16 mm star\n(+) anode   (−) cathode','#fff3c4')
wire(pads['LEDB+'],[(pads['LEDB+'][0],112),(140,112)],RED); ax.text(141.5,113,'+',fontsize=10,color=RED,weight='bold',zorder=3)
wire(pads['LEDB-'],[(pads['LEDB-'][0],124),(140,124)],BLK); ax.text(141.5,125,'−',fontsize=10,color=BLK,weight='bold',zorder=3)
# LED A (bottom right)
box(140,4,46,26,'LED A','Cree XM-L on 16 mm star\n(+) anode   (−) cathode','#fff3c4')
wire(pads['LEDA+'],[(pads['LEDA+'][0],18),(140,18)],RED); ax.text(141.5,19,'+',fontsize=10,color=RED,weight='bold',zorder=3)
wire(pads['LEDA-'],[(pads['LEDA-'][0],8),(140,8)],BLK); ax.text(141.5,9,'−',fontsize=10,color=BLK,weight='bold',zorder=3)
# Charge bulkhead (top left)
box(4,104,44,26,'Charge bulkhead','2 pins through housing\n(salt-water side)\n5 V USB charger: + / −','#e6f2ff')
wire(pads['CHG+'],[(pads['CHG+'][0],116),(48,116)],RED); ax.text(43,117,'+',fontsize=10,color=RED,weight='bold',zorder=3)
wire(pads['CHG-'],[(pads['CHG-'][0],124),(48,124)],BLK); ax.text(43,125,'−',fontsize=10,color=BLK,weight='bold',zorder=3)
# Piezo (bottom left)
box(4,6,44,26,'Piezo switch','2-wire, pulse-to-GND type\n(double press = on/off)','#eaf7ea')
wire(pads['PZ+'],[(pads['PZ+'][0],22),(48,22)],YEL); ax.text(43,23,'+',fontsize=10,color=YEL,weight='bold',zorder=3)
wire(pads['PZ-'],[(pads['PZ-'][0],12),(48,12)],BLK); ax.text(43,13,'−',fontsize=10,color=BLK,weight='bold',zorder=3)
# Programmer inset (left middle)
box(2,48,48,40,'Programming (one-off)','Arduino Nano clone + jtag2updi\n\nD6 ─ 4.7 kΩ ─ UPDI pad\nGND ─ BAT−\n5V ─ BAT+  (cell disconnected)\n10 µF across Nano RST–GND','#f2f2f2')
ax.annotate('',xy=(OX+tp[1]*S-2.5,OY+tp[2]*S),xytext=(50,70),arrowprops=dict(arrowstyle='->',color=BLU,lw=1.4,ls='--'),zorder=6)
ax.text(100,137,'UltimateFlasher v1 — wiring',ha='center',fontsize=14,weight='bold')
ax.text(100,1,'Wires: BAT and LED 20–22 AWG, CHG and PZ 24–26 AWG. Pads are labelled on the bottom silkscreen. LED current is only limited by the cell (~3–5 A pulses).',ha='center',fontsize=7.5,color='#444')
for ext in ('svg','png'): fig.savefig(f'docs/wiring.{ext}',bbox_inches='tight')
print('ok')
