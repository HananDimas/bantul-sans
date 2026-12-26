import os,shutil,sys,numpy as np
from glyphs import make
from geo import *
from union import union
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPointPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.agl import UV2AGL
from fontTools.ttLib import TTFont,newTable
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString as fea
FAM='Bantul Sans';VER='1.302'
CM={0x3b1 if 0 else 0xb5:'mu',0x3bc:'mu',0x2212:'minus',0x2022:'bullet',0xa0:'space',0x2010:'hyphen',0x2011:'hyphen',0x2032:'quotesingle',0x2033:'quotedbl',0xb9:'onesuperior',0xb2:'twosuperior',0xb3:'threesuperior',0x237:'dotlessj',0x2bf:'ayn',0x2be:'hamza',0x2bb:'quoteleft',0x2bc:'quoteright',0x2192:'arrowright',0x2190:'arrowleft',0x2191:'arrowup',0x2193:'arrowdown',0xb8:'cedilla',0xaf:'macron',0xa8:'dieresis',0x2122:'trademark'}
def nm(k):return k if len(k)>1 else UV2AGL.get(ord(k),'uni%04X'%ord(k))
FEA='''languagesystem DFLT dflt; languagesystem latn dflt;
feature ss01 { featureNames { name "a satu lantai"; }; sub a by a.ss01; } ss01;
feature ss02 { featureNames { name "l lurus"; }; sub l by l.ss02; } ss02;
feature ss03 { featureNames { name "R K Q polos"; }; sub R by R.ss03; sub K by K.ss03; sub Q by Q.ss03; } ss03;
feature tnum { sub zero by zero.tf; sub one by one.tf; sub two by two.tf; sub three by three.tf; sub four by four.tf; sub five by five.tf; sub six by six.tf; sub seven by seven.tf; sub eight by eight.tf; sub nine by nine.tf; } tnum;
@Al=[A Agrave Aacute Acircumflex Atilde Adieresis Aring Amacron Abreve Aogonek];
@Ar=[A Agrave Aacute Acircumflex Atilde Adieresis Aring Amacron Abreve];
@O=[O C G Q Ograve Oacute Ocircumflex Otilde Odieresis Ccedilla Cacute Ccaron OE Oslash];
@Or=[O D Q Ograve Oacute Ocircumflex Otilde Odieresis Oslash Eth];
@T=[T]; @V=[V W]; @Y=[Y Yacute Ydieresis];
@o=[o c d e g q oe eth ccedilla egrave eacute ecircumflex edieresis ograve oacute ocircumflex otilde odieresis oslash emacron omacron cacute ccaron];
@a=[a agrave aacute acircumflex atilde adieresis aring amacron ae];
@xn=[m n p r u z s x ntilde ugrave uacute ucircumflex udieresis umacron]; @v=[v w y yacute ydieresis];
@ro=[b e o p thorn egrave eacute ecircumflex edieresis ograve oacute ocircumflex otilde odieresis oslash emacron omacron];
@dot=[period comma ellipsis quotesinglbase quotedblbase]; @q=[quoteright quotedblright quoteleft quotedblleft quotesingle quotedbl]; @h=[hyphen endash emdash];
feature kern {
pos @Al @V -48; pos @Al @Y -62; pos @Al @T -56; pos @Al @O -16; pos @Al @v -18; pos @Al @q -60; pos @Al U -8;
pos @V @Ar -48; pos @V @o -28; pos @V @a -30; pos @V @xn -16; pos @V @O -14; pos @V @dot -84; pos @V @h -26; pos @V @v -6;
pos @Y @Ar -62; pos @Y @o -60; pos @Y @a -58; pos @Y @xn -40; pos @Y @O -26; pos @Y @dot -90; pos @Y @h -58; pos @Y @v -22;
pos @T @Ar -56; pos @T @o -64; pos @T @a -62; pos @T @xn -46; pos @T @O -14; pos @T @dot -84; pos @T @h -60; pos @T @v -42;
pos @Or @Ar -16; pos @Or @V -14; pos @Or @Y -26; pos @Or @T -16; pos @Or X -20; pos @Or Z -10; pos @Or @dot -20;
pos P @Ar -58; pos P @dot -104; pos P @o -14; pos P @a -12; pos P @h -20;
pos F @Ar -46; pos F @dot -88; pos F @o -16; pos F @a -22;
pos L @T -62; pos L @V -54; pos L @Y -72; pos L @O -22; pos L @v -34; pos L @q -96;
pos R @T -10; pos R @V -12; pos R @Y -20; pos R @O -8; pos R @o -8;
pos [K.ss03 X] @O -26; pos [K.ss03 X] @o -24; pos [K.ss03 X] @v -26; pos K @O -26; pos K @o -20; pos K @v -10; pos K @h -30; pos J @Ar -12;
pos r @o -12; pos r @a -14; pos r @dot -66; pos r @h -20; pos r @v 8; pos r t 8;
pos f @o -10; pos f @a -8; pos f @dot -36; pos f @q 24; pos f @h -14;
pos @v @dot -58; pos @v @o -10; pos @v @a -10; pos @v @h -10; pos @v @Ar -20;
pos @ro @v -8; pos @ro x -10; pos @ro @T -60; pos @ro @Y -56; pos @ro @V -28; pos @ro @q -16; pos @ro @dot -8;
pos k @o -16; pos x @o -12; pos t @o -4; pos @a @T -40; pos @a @Y -44; pos @a @v -8; pos @xn @T -40; pos @xn @Y -40;
pos @dot @q -60; pos @h @T -60; pos @h @Y -58; pos @h @V -26; pos @h @Ar -10; pos @q @Ar -60; pos @q @o -26; pos @q @a -20;
 pos seven @dot -70; pos seven four -20;
} kern;'''
NMS=None
def compile(Xs,do_union):
    """returns list of (glyf dict, metrics) - compatible across Xs"""
    n=len(Xs);R=[({}, {}) for _ in Xs];bad=[]
    for k in Xs[0]:
        gl=[X[k][0].c for X in Xs]
        if do_union:
            try:gl=[union(g) for g in gl]
            except Exception as e:bad.append((k,str(e)))
        P=[[] for _ in Xs]
        for cs in zip(*gl):
            pts=[[] for _ in Xs]
            assert len({len(c) for c in cs})==1,k
            for ss in zip(*cs):
                kd=ss[0][0];assert all(x[0]==kd for x in ss),k
                if kd=='L':
                    for i,x in enumerate(ss):pts[i].append((x[1][0],1))
                else:
                    qs=curves_to_quadratic([[tuple(q) for q in x[1]] for x in ss],[.5]*n)
                    for i,q in enumerate(qs):
                        pts[i].append((q[0],1));pts[i]+= [(z,0) for z in q[1:-1]]
            for i in range(n):P[i].append(pts[i])
        for i in range(n):
            pen=TTGlyphPointPen(None)
            for c in P[i]:
                c=[((round(p[0]),round(p[1])),on) for p,on in c]
                if n==1:c=[q for j,q in enumerate(c) if q!=c[j-1]]
                pen.beginPath()
                for p,on in c:pen.addPoint(p,'line' if on else None)
                pen.endPath()
            g=pen.glyph(dropImpliedOnCurves=False)
            if not do_union and g.numberOfContours>0:g.flags[0]|=0x40
            R[i][0][nm(k)]=g;R[i][1][nm(k)]=Xs[i][k][1]
    return R,bad
def CCMP(X):
    tops=' '.join(m for m,(c,h) in X.marks.items() if c=='TOP');bots=' '.join(m for m,(c,h) in X.marks.items() if c!='TOP')
    S='[i j iogonek uni1ECB]';D='[dotlessi dotlessj iogonek.dotless uni1ECB.dotless]'
    return f"feature ccmp {{ lookup titik {{ sub {S}' [{tops}] by {D}; sub {S}' [{bots}] [{tops}] by {D}; sub {S}' [{bots}] [{bots}] [{tops}] by {D}; }} titik; }} ccmp;"
def markfea(X):
    o=[]
    for m,(c,h) in X.marks.items():o.append(f'markClass {m} <anchor 0 0> @{c};')
    tops=' '.join(m for m,(c,h) in X.marks.items() if c=='TOP')
    o.append(CCMP(X))
    o.append('feature mark {')
    for b,a in X.base.items():o.append(f'pos base {nm(b)} '+' '.join(f'<anchor {x} {y}> mark @{c}' for c,(x,y) in a.items())+';')
    o.append('} mark;\nfeature mkmk {')
    for m,(c,h) in X.marks.items():
        if c=='TOP':o.append(f'pos mark {m} <anchor 0 {h}> mark @TOP;')
    o.append('} mkmk;');return '\n'+'\n'.join(o)
def font(R,X,wt,style,var=False):
    gl,mt=R;order=['.notdef','space']+sorted(g for g in gl if g not in('.notdef','space'))
    fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(order)
    cm={ord(k) if len(k)==1 else None:nm(k) for k in X}
    from fontTools.agl import AGL2UV
    for k in X:
        if len(k)>1 and k in AGL2UV:cm[AGL2UV[k]]=k
        if k in X.marks or k=='uni25CC':cm[int(k[3:],16)]=k
    for u,g in {**CM,0x2d9:'dotaccent',0x2da:'ring',0x2c6:'circumflex',0x2c7:'caron',0x2d8:'breve',0x2dc:'tilde',0x2dd:'hungarumlaut',0x2db:'ogonek',0xb4:'acute',0x60:'grave',0x2074:'foursuperior',}.items():
        if g in gl:cm[u]=g
    cm.pop(None,None);fb.setupCharacterMap(cm);fb.setupGlyf(gl)
    fb.setupHorizontalMetrics({g:(mt[g],getattr(gl[g],'xMin',0) or 0) for g in order})
    asc,dsc=980,-260;fb.setupHorizontalHeader(ascent=asc,descent=dsc)
    rib=style in('Regular','Bold');ps=FAM.replace(' ','')+'-'+style
    nd=dict(copyright='Copyright 2026 The Bantul Sans Project Authors (https://github.com/HananDimas/bantul-sans)',designer='Hanan Dimas Prasetya',licenseDescription='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',licenseInfoURL='https://openfontlicense.org',familyName=FAM if rib else f'{FAM} {style}',styleName=style if rib else 'Regular',uniqueFontIdentifier=f'{VER};{ps}',fullName=f'{FAM} {style}',version=f'Version {VER}',psName=ps,description='Original geometric sans serif, inspired by the spirit of Plus Jakarta Sans. Drawn from scratch.')
    if not rib:nd.update(typographicFamily=FAM,typographicSubfamily=style)
    if var:nd['variationsPostScriptNamePrefix']='BantulSans'
    fb.setupNameTable(nd)
    fb.setupOS2(version=4,sTypoAscender=asc,sTypoDescender=dsc,sTypoLineGap=0,usWinAscent=1040,usWinDescent=300,sxHeight=532,sCapHeight=700,usWeightClass=wt,fsType=0,achVendID='BNTL',fsSelection=0x80|(0x20 if style=='Bold' else 0x40),yStrikeoutPosition=290,yStrikeoutSize=60,
      ulUnicodeRange1=0x80000007|0,ulCodePageRange1=0x93)
    fb.font['OS/2'].recalcAvgCharWidth(fb.font);fb.font['OS/2'].recalcUnicodeRanges(fb.font)
    fb.setupPost(underlinePosition=-110,underlineThickness=60)
    fb.font['head'].macStyle=1 if style=='Bold' else 0;fb.font['head'].fontRevision=1.302
    fea(fb.font,FEA+markfea(X))
    from fontTools.ttLib.tables import ttProgram
    p=newTable('prep');p.program=ttProgram.Program();p.program.fromBytecode(bytes([0xB8,1,0xFF,0x85,0xB0,4,0x8D]));fb.font['prep']=p
    m=newTable('meta');m.data={'dlng':'Latn','slng':'Latn'};fb.font['meta']=m
    g=newTable('gasp');g.version=1;g.gaspRange={0xffff:15};fb.font['gasp']=g
    return fb.font
if __name__=='__main__':
    O='BantulSans';shutil.rmtree(O,ignore_errors=True);[os.makedirs(f'{O}/{d}') for d in('ttf','woff','variable')]
    W=[('Light',300),('Regular',400),('Medium',500),('SemiBold',600),('Bold',700),('ExtraBold',800)]
    for st,wt in W:
        X=make((wt-300)/500);(R,),bad=compile([X],True);print(st,len(X),'bad',bad)
        f=font(R,X,wt,st);f.save(f'{O}/ttf/BantulSans-{st}.ttf')
        f=TTFont(f'{O}/ttf/BantulSans-{st}.ttf');f.flavor='woff';f.save(f'{O}/woff/BantulSans-{st}.woff')
    X=[make(0),make(.2),make(1)];R,_=compile(X,False)
    from fontTools.designspaceLib import *
    ds=DesignSpaceDocument();ds.addAxisDescriptor(name='Weight',tag='wght',minimum=300,default=400,maximum=800)
    for i,(st,wt) in enumerate((('Light',300),('Regular',400),('ExtraBold',800))):
        f=font(R[i],X[i],wt,st,True);f.save(f'm{i}.ttf');ds.addSourceDescriptor(path=os.path.abspath(f'm{i}.ttf'),location={'Weight':wt},name=st)
    for st,wt in W:ds.addInstanceDescriptor(familyName=FAM,styleName=st,location={'Weight':wt},postScriptFontName='BantulSans-'+st)
    from fontTools import varLib;from fontTools.otlLib.builder import buildStatTable
    vf,_,_=varLib.build(ds)
    for r in list(vf['name'].names):
        if r.nameID in(16,17):vf['name'].removeNames(nameID=r.nameID)
    for i,t in((1,FAM),(2,'Regular'),(3,f'{VER};BantulSans-VF'),(4,FAM+' Regular'),(6,'BantulSans-Regular')):vf['name'].setName(t,i,3,1,0x409);vf['name'].removeNames(nameID=i,platformID=1)
    vf['OS/2'].usWeightClass=400
    buildStatTable(vf,[dict(tag='wght',name='Weight',values=[dict(value=wt,name=st,flags=2 if wt==400 else 0,**({'linkedValue':700} if wt==400 else {})) for st,wt in W])])
    for ins in vf['fvar'].instances:
        want={wt:st for st,wt in W}[int(ins.coordinates['wght'])]
        if vf['name'].getDebugName(ins.subfamilyNameID)!=want:ins.subfamilyNameID=vf['name'].addMultilingualName({'en':want},minNameID=255)
        assert vf['name'].getDebugName(ins.subfamilyNameID)==want
    vf.save(f'{O}/variable/BantulSans[wght].ttf')
