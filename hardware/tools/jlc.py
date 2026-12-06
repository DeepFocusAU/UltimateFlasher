import csv, board
FPN={'SOIC8':'SOIC-8_3.9x4.9mm_P1.27mm','SOT23-5':'SOT-23-5','SOT23':'SOT-23-3','SOD323':'SOD-323','R0402':'0402','C0603':'0603'}
groups={}
for ref,(f,x,y,r,val,mpn,lcsc,nets) in board.PARTS.items():
    if f not in FPN: continue
    groups.setdefault((val,f,lcsc),[]).append(ref)
with open('out/UltimateFlasher_BOM_JLC.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['Comment','Designator','Footprint','LCSC Part #'])
    for (val,f,lcsc),refs in groups.items(): w.writerow([val,','.join(refs),FPN[f],lcsc])
with open('out/UltimateFlasher_CPL_JLC.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation'])
    for ref,(f,x,y,r,*_ ) in board.PARTS.items():
        if f in FPN: w.writerow([ref,f'{x:.3f}mm',f'{y:.3f}mm','Top',r])
print(open('out/UltimateFlasher_BOM_JLC.csv').read())
