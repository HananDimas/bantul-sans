"""Write the UFO masters and designspace from the drawing code."""
import os,re,shutil,sys
from glyphs import make
from geo import rev as flip
from build import FEA,CCMP,nm,FAM,VER
from fontTools.ttLib import TTFont
from fontTools.ufoLib import UFOWriter
from fontTools.designspaceLib import DesignSpaceDocument
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
MASTERS=[('Light',300,0),('Regular',400,.2),('ExtraBold',800,1)]
INST=[('Light',300),('Regular',400),('Medium',500),('SemiBold',600),('Bold',700),('ExtraBold',800)]
class Obj:pass
cm=TTFont('BantulSans/ttf/BantulSans-Regular.ttf').getBestCmap();rev={}
for u,g in cm.items():rev.setdefault(g,[]).append(u)
ANC=dict(TOP='top',BOT='bottom',OGO='ogonek')
Xs=[make(w) for _,_,w in MASTERS]
sig=lambda g:[''.join(k for k,_ in c) for c in g.c]
for n in Xs[0]:assert len({str(sig(X[n][0])) for X in Xs})==1,n
order=['.notdef','space']+sorted(nm(k) for k in Xs[0] if k not in('.notdef','space'))
for (st,wt,w),X in zip(MASTERS,Xs):
    p=f'{OUT}/BantulSans-{st}.ufo';shutil.rmtree(p,ignore_errors=True)
    W=UFOWriter(p,formatVersion=3,validate=True);I=Obj()
    info=dict(familyName=FAM,styleName=st,versionMajor=1,versionMinor=int(VER.split('.')[1]),copyright='Copyright 2026 The Bantul Sans Project Authors (https://github.com/HananDimas/bantul-sans)',
      unitsPerEm=1000,ascender=745,descender=-205,xHeight=532,capHeight=700,openTypeNameDesigner='Hanan Dimas Prasetya',
      openTypeNameLicense='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',openTypeNameLicenseURL='https://openfontlicense.org',
      openTypeOS2WeightClass=wt,openTypeOS2VendorID='BNTL',openTypeOS2Type=[],openTypeOS2Selection=[7],openTypeOS2TypoAscender=980,openTypeOS2TypoDescender=-260,openTypeOS2TypoLineGap=0,
      openTypeOS2WinAscent=1040,openTypeOS2WinDescent=300,openTypeHheaAscender=980,openTypeHheaDescender=-260,openTypeHheaLineGap=0,openTypeOS2StrikeoutPosition=290,openTypeOS2StrikeoutSize=60,postscriptUnderlinePosition=-110,postscriptUnderlineThickness=60)
    for k,v in info.items():setattr(I,k,v)
    W.writeInfo(I)
    W.writeFeatures(re.sub(r';\s*(?=pos |sub |feature |@)',';\n',FEA)+'\n'+CCMP(X)+'\n')
    cat={m:'mark' for m in X.marks};cat.update({nm(b):'base' for b in X.base})
    W.writeLib({'public.glyphOrder':order,'public.openTypeCategories':cat})
    S=W.getGlyphSet()
    for k,(g,adv) in X.items():
        name=nm(k);o=Obj();o.width=adv
        if name in rev:o.unicodes=sorted(rev[name])
        an=[]
        if k in X.marks:
            c,h=X.marks[k];an.append(dict(name='_'+ANC[c],x=0,y=0))
            if c=='TOP':an.append(dict(name='top',x=0,y=h))
        for c,(x,y) in X.base.get(k,{}).items():an.append(dict(name=ANC[c],x=x,y=y))
        if an:o.anchors=an
        if len(g.c)>1:o.lib={'public.truetype.overlap':True}
        def draw(pen,g=g):
            r=lambda q:(round(float(q[0]),2),round(float(q[1]),2))
            for c in (flip(c) for c in g.c):   # UFO: kontur luar berlawanan arah jarum jam
                pts=[]
                for t,s in c:
                    if t=='C':pts+=[(r(s[1]),None),(r(s[2]),None),(r(s[3]),'curve')]
                    else:pts.append((r(s[-1]),'line'))
                pts=pts[-1:]+pts[:-1] if pts[-1][1]=='line' or True else pts
                pen.beginPath()
                for q,t in pts:pen.addPoint(q,t)
                pen.endPath()
        S.writeGlyph(name,o,draw,validate=True)
    S.writeContents();W.writeLayerContents(['public.default']);W.close();print(p,len(S))
d=DesignSpaceDocument();d.addAxisDescriptor(name='Weight',tag='wght',minimum=300,default=400,maximum=800)
for st,wt,_ in MASTERS:d.addSourceDescriptor(filename=f'BantulSans-{st}.ufo',name=f'Bantul Sans {st}',familyName=FAM,styleName=st,location={'Weight':wt},**(dict(copyInfo=True) if st=='Regular' else {}))
for st,wt in INST:d.addInstanceDescriptor(familyName=FAM,styleName=st,postScriptFontName='BantulSans-'+st,location={'Weight':wt},filename=f'instance_ufos/BantulSans-{st}.ufo')
d.write(f'{OUT}/BantulSans.designspace')
