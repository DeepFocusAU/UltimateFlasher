import board, route
from fp import FP, BODY
from xml.sax.saxutils import escape as E
LIB='UltimateFlasher'
CORNER=1.0
LAYERS=[(1,'Top',4),(16,'Bottom',1),(17,'Pads',2),(18,'Vias',2),(19,'Unrouted',6),(20,'Dimension',15),(21,'tPlace',7),(22,'bPlace',7),
(23,'tOrigins',15),(24,'bOrigins',15),(25,'tNames',7),(26,'bNames',7),(27,'tValues',7),(28,'bValues',7),(29,'tStop',7),(30,'bStop',7),(31,'tCream',7),(32,'bCream',7),
(35,'tGlue',7),(36,'bGlue',7),(39,'tKeepout',4),(40,'bKeepout',1),(41,'tRestrict',4),(42,'bRestrict',1),(43,'vRestrict',2),(44,'Drills',7),(45,'Holes',7),(46,'Milling',3),
(47,'Measures',7),(48,'Document',7),(49,'Reference',7),(51,'tDocu',7),(52,'bDocu',7),(91,'Nets',2),(92,'Busses',1),(93,'Pins',2),(94,'Symbols',4),(95,'Names',7),(96,'Values',7),(97,'Info',7),(98,'Guide',6)]
def layers(): return '<layers>\n'+''.join(f'<layer number="{n}" name="{nm}" color="{c}" fill="1" visible="yes" active="yes"/>\n' for n,nm,c in LAYERS)+'</layers>\n'
used={}
for ref,(f,*_ ) in board.PARTS.items(): used.setdefault(f,[]).append(ref)
def package(f):
    o=[f'<package name="{f}"><description>{f}</description>\n']
    for p in FP[f]:
        if p['layer']=='tht': o.append(f'<pad name="{p["name"]}" x="{p["x"]}" y="{p["y"]}" drill="{p["drill"]}" diameter="{p["w"]}" shape="round"/>\n')
        else:
            rnd=100 if p['shape']=='round' else 0
            o.append(f'<smd name="{p["name"]}" x="{p["x"]}" y="{p["y"]}" dx="{p["w"]}" dy="{p["h"]}" layer="1" roundness="{rnd}"/>\n')
    if f in BODY:
        w,h=BODY[f][0]/2,BODY[f][1]/2
        for (x1,y1,x2,y2) in [(-w,-h,w,-h),(w,-h,w,h),(w,h,-w,h),(-w,h,-w,-h)]:
            o.append(f'<wire x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" width="0.1" layer="51"/>\n')
        o.append(f'<text x="0" y="0" size="0.5" layer="27" align="center">&gt;NAME</text>\n')
    # pin1 / polarity markers on silk
    if f=='SOIC8': o.append('<circle x="-1.6" y="2.0" radius="0.12" width="0.24" layer="21"/>\n')
    if f=='SOT23-5': o.append('<circle x="-1.55" y="-1.2" radius="0.1" width="0.2" layer="21"/>\n')
    if f=='SOD323': o.append('<wire x1="-0.55" y1="-0.55" x2="-0.55" y2="0.55" width="0.15" layer="21"/>\n')
    o.append('</package>\n'); return ''.join(o)
def pinnames(f): return [p['name'] for p in FP[f]]
def symbol(f):
    names=pinnames(f); n=len(names)
    left=names[:(n+1)//2]; right=names[(n+1)//2:]
    hgt=max(len(left),len(right))*2.54+2.54
    o=[f'<symbol name="S_{f}">\n',f'<wire x1="-5.08" y1="2.54" x2="5.08" y2="2.54" width="0.254" layer="94"/>\n',
       f'<wire x1="5.08" y1="2.54" x2="5.08" y2="{2.54-hgt:.2f}" width="0.254" layer="94"/>\n',
       f'<wire x1="5.08" y1="{2.54-hgt:.2f}" x2="-5.08" y2="{2.54-hgt:.2f}" width="0.254" layer="94"/>\n',
       f'<wire x1="-5.08" y1="{2.54-hgt:.2f}" x2="-5.08" y2="2.54" width="0.254" layer="94"/>\n',
       '<text x="-5.08" y="3.81" size="1.778" layer="95">&gt;NAME</text>\n',f'<text x="-5.08" y="{0.0-hgt:.2f}" size="1.778" layer="96">&gt;VALUE</text>\n']
    for i,nm in enumerate(left): o.append(f'<pin name="{nm}" x="-10.16" y="{-i*2.54:.2f}" length="middle"/>\n')
    for i,nm in enumerate(right): o.append(f'<pin name="{nm}" x="10.16" y="{-i*2.54:.2f}" length="middle" rot="R180"/>\n')
    o.append('</symbol>\n'); return ''.join(o), {nm:((-10.16,-i*2.54) if nm in left else (10.16,-left_or(right,nm)*2.54)) for i,nm in enumerate(names)}
def left_or(lst,nm): return lst.index(nm)
def pinpos(f):
    names=pinnames(f); n=len(names); left=names[:(n+1)//2]; right=names[(n+1)//2:]
    d={}
    for i,nm in enumerate(left): d[nm]=(-10.16,-i*2.54)
    for i,nm in enumerate(right): d[nm]=(10.16,-i*2.54)
    return d
def library(sch):
    o=[f'<library name="{LIB}">\n<packages>\n']+[package(f) for f in used]+['</packages>\n']
    if sch:
        o.append('<symbols>\n'+''.join(symbol(f)[0] for f in used)+'</symbols>\n')
    o.append('<devicesets>\n')
    for f in used:
        o.append(f'<deviceset name="D_{f}"><gates><gate name="G$1" symbol="S_{f}" x="0" y="0"/></gates><devices><device name="" package="{f}"><connects>\n')
        o+= [f'<connect gate="G$1" pin="{nm}" pad="{nm}"/>\n' for nm in pinnames(f)]
        o.append('</connects><technologies><technology name=""/></technologies></device></devices></deviceset>\n')
    o.append('</devicesets>\n</library>\n'); return ''.join(o)
HDR='<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE eagle SYSTEM "eagle.dtd">\n<eagle version="9.6.2">\n<drawing>\n<settings><setting alwaysvectorfont="no"/><setting verticaltext="up"/></settings>\n'
def attrs(ref):
    f,x,y,r,val,mpn,lcsc,nets=board.PARTS[ref]
    a=''
    if mpn: a+=f'<attribute name="MPN" value="{E(mpn)}" display="off"/>\n'
    if lcsc: a+=f'<attribute name="LCSC" value="{lcsc}" display="off"/>\n'
    return a
def brd():
    o=[HDR,'<grid distance="0.05" unitdist="mm" unit="mm" style="lines" multiple="1" display="no" altdistance="0.01" altunitdist="mm" altunit="mm"/>\n',layers(),'<board>\n<plain>\n']
    W,H=board.W,board.H
    R=CORNER
    segs=[(R,0,W-R,0,0),(W-R,0,W,R,90),(W,R,W,H-R,0),(W,H-R,W-R,H,90),(W-R,H,R,H,0),(R,H,0,H-R,90),(0,H-R,0,R,0),(0,R,R,0,90)]
    for (x1,y1,x2,y2,c) in segs:
        cv=f' curve="{c}"' if c else ''
        o.append(f'<wire x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" width="0.1" layer="20"{cv}/>\n')
    # bottom-silk wiring labels beside each THT pad
    for ref,(s,tx,ty) in board.SILK.items():
        o.append(f'<text x="{tx}" y="{ty}" size="0.8" layer="22" font="vector" ratio="19" rot="MR0" align="center">{E(s)}</text>\n')
    o.append('<text x="4.6" y="9.4" size="0.8" layer="22" font="vector" ratio="19" rot="MR0" align="center">UF v1</text>\n')
    o.append('</plain>\n<libraries>\n'+library(False)+'</libraries>\n<attributes/>\n<variantdefs/>\n<classes><class number="0" name="default" width="0" drill="0"/></classes>\n')
    o.append('<designrules name="jlc"><param name="mdWireWire" value="0.127mm"/><param name="mdWirePad" value="0.127mm"/><param name="mdWireVia" value="0.127mm"/><param name="mdPadPad" value="0.127mm"/><param name="mdPadVia" value="0.127mm"/><param name="mdViaVia" value="0.127mm"/><param name="mdSmdPad" value="0.127mm"/><param name="mdSmdVia" value="0.127mm"/><param name="mdSmdSmd" value="0.127mm"/><param name="mdCopperDimension" value="0.3mm"/><param name="msWidth" value="0.127mm"/><param name="msDrill" value="0.3mm"/><param name="rvViaOuter" value="0.1mm"/><param name="rlMinViaOuter" value="0.1mm"/></designrules>\n')
    o.append('<elements>\n')
    for ref,(f,x,y,r,val,*_ ) in board.PARTS.items():
        rot = 'MR0' if f=='TP' else f'R{r}'
        o.append(f'<element name="{ref}" library="{LIB}" package="{f}" value="{E(val)}" x="{x}" y="{y}" rot="{rot}">\n{attrs(ref)}</element>\n')
    o.append('</elements>\n<signals>\n')
    nets={}
    for p in board.pads():
        if p['net'] in ('?','STAT') or p['net'].startswith('NC'): continue
        nets.setdefault(p['net'],[]).append((p['ref'],p['name']))
    for n,refs in nets.items():
        o.append(f'<signal name="{n}">\n')
        for ref,pad in refs: o.append(f'<contactref element="{ref}" pad="{pad}"/>\n')
        for t in route.traces():
            if t['net']==n:
                ly=1 if t['layer']=='top' else 16
                o.append(f'<wire x1="{t["x1"]}" y1="{t["y1"]}" x2="{t["x2"]}" y2="{t["y2"]}" width="{t["w"]}" layer="{ly}"/>\n')
        for x,y,vn,dr,di in route.VIA:
            if vn==n: o.append(f'<via x="{x}" y="{y}" extent="1-16" drill="{dr}" diameter="{di}"/>\n')
        if n=='GND':
            i=0.3; r=CORNER-i
            v=[(i+r,i,0),(W-i-r,i,90),(W-i,i+r,0),(W-i,H-i-r,90),(W-i-r,H-i,0),(i+r,H-i,90),(i,H-i-r,0),(i,i+r,90)]
            o.append('<polygon width="0.2" layer="16" isolate="0.25" thermals="no" orphans="no" rank="1">\n'+''.join(f'<vertex x="{x:.3f}" y="{y:.3f}"'+(f' curve="{c}"' if c else '')+'/>\n' for x,y,c in v)+'</polygon>\n')
        o.append('</signal>\n')
    o.append('</signals>\n</board>\n</drawing>\n</eagle>\n'); return ''.join(o)
def sch():
    o=[HDR,'<grid distance="0.1" unitdist="inch" unit="inch" style="lines" multiple="1" display="no" altdistance="0.01" altunitdist="inch" altunit="inch"/>\n',layers(),'<schematic>\n<libraries>\n'+library(True)+'</libraries>\n<attributes/>\n<variantdefs/>\n<classes><class number="0" name="default" width="0" drill="0"/></classes>\n<parts>\n']
    for ref,(f,x,y,r,val,*_ ) in board.PARTS.items():
        o.append(f'<part name="{ref}" library="{LIB}" deviceset="D_{f}" device="" value="{E(val)}">\n{attrs(ref)}</part>\n')
    o.append('</parts>\n<sheets>\n<sheet>\n<plain/>\n<instances>\n')
    pos={}
    for i,ref in enumerate(board.PARTS):
        X=(i%5)*45.72+20.32; Y=-(i//5)*30.48+152.4; pos[ref]=(X,Y)
        o.append(f'<instance part="{ref}" gate="G$1" x="{X:.2f}" y="{Y:.2f}"/>\n')
    o.append('</instances>\n<busses/>\n<nets>\n')
    nets={}
    for ref,(f,x,y,r,val,mpn,lcsc,pn) in board.PARTS.items():
        pp=pinpos(f)
        for pin,net in pn.items():
            if net in('?',) : continue
            nets.setdefault(net,[]).append((ref,pin,pos[ref][0]+pp[pin][0],pos[ref][1]+pp[pin][1],pp[pin][0]<0))
    for n,lst in nets.items():
        if n.startswith('NC') or n=='STAT':
            continue
        o.append(f'<net name="{n}" class="0">\n')
        for ref,pin,x,y,left in lst:
            x2 = x-5.08 if left else x+5.08
            o.append(f'<segment>\n<pinref part="{ref}" gate="G$1" pin="{pin}"/>\n<wire x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y:.2f}" width="0.1524" layer="91"/>\n<label x="{x2:.2f}" y="{y:.2f}" size="1.27" layer="95"{" rot=\"R180\"" if left else ""} xref="no"/>\n</segment>\n')
        o.append('</net>\n')
    o.append('</nets>\n</sheet>\n</sheets>\n</schematic>\n</drawing>\n</eagle>\n'); return ''.join(o)
if __name__=='__main__':
    import os; os.makedirs('out',exist_ok=True)
    open('out/UltimateFlasher.brd','w').write(brd()); open('out/UltimateFlasher.sch','w').write(sch())
    import xml.dom.minidom as m
    for fn in ['out/UltimateFlasher.brd','out/UltimateFlasher.sch']: m.parse(fn); print('parsed',fn)
