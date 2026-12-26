from geo import *
from math import hypot
CAP,XH,ASC,DSC=700,532,745,-205
class GlyphDict(dict):pass
def make(w):
    v=lambda l,b:l+(b-l)*w
    s=v(56,162);t=v(50,128);S=v(59,170);T=v(53,136)
    o=11;SB=v(78,54);RB=v(44,28);DB=v(16,6)
    X={}      # name:(G,width,lsb,rsb)
    def put(n,g,W,l,r):X[n]=(g,W,l,r)
    def hw(dx,dy,th):  # horizontal width of a diagonal whose outer span is dx (incl. width)
        h=th
        for _ in range(30):h=th*hypot(dx-h,dy)/dy
        return h
    def diag(g,x0,y0,x1,y1,h):return g.poly((x0,y0),(x0+h,y0),(x1+h,y1),(x1,y1))
    # ---------- lowercase
    def ringg(W,H,y0,s,t,m=(1,1,1,1),k=.565):
        return G().ring(ringpath(W/2,y0+H/2,(W-s)/2,(H-t)/2,k,m),s,t)
    Wo=v(530,602)
    put('o',ringg(Wo,XH+2*o,-o,s,t),Wo,RB,RB)
    Wb=v(540,606);J=v(.8,.50)
    def bowl(left):
        e=v(4,46);q=ringg(Wb-e,XH+2*o,-o,s,t,(J,1,1,1) if left else (1,1,J,1));return G().add(q,e if left else 0)
    put('b',bowl(1).rect(0,0,s,ASC),Wb,SB,RB)
    put('p',bowl(1).rect(0,DSC,s,XH),Wb,SB,RB)
    put('d',bowl(0).rect(Wb-s,0,Wb,ASC),Wb,RB,SB)
    put('q',bowl(0).rect(Wb-s,DSC,Wb,XH),Wb,RB,SB)
    yt=XH+o-t/2;yb=-o+t/2
    def hook(g,xr,xl,yd):   # descending hook to the left from stem centre xr
        r=(xr-xl)
        p=Path(xr,XH*.5).to(xr,yd+r*.72).vh(xr-r*.62,yd,1,.58).c(xr-r*.80,yd,xr-r*.93,yd+4,xl,yd+v(14,16))
        return g.stroke(p,s,t)
    dy=DSC-o+t/2
    g=bowl(0);g.rect(Wb-s,XH*.4,Wb,XH)
    p=Path(Wb-s/2,XH*.5).to(Wb-s/2,v(-20,10)).vh(Wb*.5,dy,1,.57).c(Wb*.36,dy,Wb*.24,dy+v(16,10),Wb*.13,dy+v(58,46))
    g.stroke(p,s,t);put('g',g,Wb,RB,SB)
    # n family
    Wn=v(474,540);js=v(.72,.40)
    def arch(g,x0,W,yend=0,m=js):
        cx=x0+W*.53;xr=x0+W-s/2
        p=Path(x0+s*v(.55,.74),XH*v(.56,.50),m).vh(cx,yt,.98,v(.6,.56),v(.56,.50)).hv(xr,XH*.60,1,.57).to(xr,yend)
        return g.stroke(p,s,t)
    put('n',arch(G().rect(0,0,s,XH),0,Wn),Wn,SB,SB*.92)
    put('h',arch(G().rect(0,0,s,ASC),0,Wn),Wn,SB,SB*.92)
    g=G().add(X['n'][0],Wn,XH,-1,-1);put('u',g,Wn,SB*.92,SB)
    Wm=v(428,474);d=Wm-s
    g=G().rect(0,0,s,XH);arch(g,0,Wm);arch(g,d,Wm);put('m',g,d+Wm,SB,SB*.92)
    Wr=v(268,316)
    g=G().rect(0,0,s,XH)
    g.stroke(Path(s*v(.55,.74),XH*v(.52,.48),js).vh(Wr*1.0,yt-v(2,3),1,v(.64,.62),.5),s,t);put('r',g,Wr,SB,v(14,8))
    # c, e
    Wc=v(492,556)
    def cshape(W,H,y0,s,t,cut0,cut1,Wr=None,k=.565):
        Wr=Wr or W
        cx=W*.52;cy=y0+H/2;rx=cx-s/2;ry=(H-t)/2;rr=Wr*1.03-s/2-cx
        a=trim(Path(cx+rr,cy).vh(cx,cy+ry,1,k),cut0)
        a.hv(cx-rx,cy,1,k).vh(cx,cy-ry,1,k).hv(cx+rr,cy,1,k)
        return trim(a,0,1-cut1)
    g=G().stroke(cshape(Wc,XH+2*o,-o,s,t,.40,.40),s,t);put('c',g,g.bbox()[2],RB,v(26,14))
    We=v(518,590);cy=XH/2;ry=(XH+2*o-t)/2
    tb=t*.88;yb0=cy-tb*.55
    p=Path(We-s/2,yb0).to(We-s/2,cy+2).vh(We/2,cy+ry).hv(s/2,cy).vh(We*.515,cy-ry).hv(We-s*.42,cy-2)
    g=G().stroke(trim(p,0,.56),s,t).rect(s*.5,yb0,We-s*.5,yb0+tb);
    put('e',g,We,RB,RB*.9)
    # a (double storey) & a.ss01
    Wa=v(446,532);xr=Wa-s/2;yu=XH*.585
    g=G()
    p=trim(Path(s*.5+v(4,2),XH*v(.66,.665)).vh(Wa*.47,yt),v(.34,.26)).hv(xr,XH*.64,1,.6).to(xr,0)
    g.stroke(p,s,t)
    by=yb;tt=t*v(.93,.80);bt=XH*v(.585,.618)-tt/2
    p=Path(xr,bt,.92).to(Wa*.43,bt,.92).hv(s*.5,(bt+by)/2,1,.57).vh(Wa*.40,by,1,.57).c(Wa*v(.60,.565),by,xr-s*v(.08,.36),XH*v(.12,.165),xr-s*v(0,.10),XH*v(.36,.41),js)
    g.stroke(p,s,t);put('a',g,Wa,v(36,24),SB*.95)
    put('a.ss01',bowl(0).rect(Wb-s,0,Wb,XH),Wb,RB,SB)
    # f t l j i
    def fshape():
        xs=v(92,84)+s/2;yf=ASC+o-t/2-6;e=v(306,372)
        p=Path(xs,0).to(xs,yf-v(120,120)).vh(xs+v(122,132),yf,1,.58).c(xs+v(150,160),yf,e-20,yf,e,yf)
        return G().stroke(p,s,t).rect(0,XH-t,v(290,356),XH),v(306,372)
    g,W=fshape();put('f',g,W,v(20,10),v(4,0))
    xs=v(92,84)+s/2;e=v(316,376)
    p=Path(xs,XH+v(140,132)).to(xs,v(136,150)).vh(xs+v(122,136),yb+o,1,.58).to(e,yb+o)
    put('t',G().stroke(p,s,t).rect(0,XH-t,v(300,366),XH),e,v(20,10),v(22,12))
    e=v(176,238)
    p=Path(s/2,ASC).to(s/2,v(112,128)).vh(s/2+v(94,96),yb+o,1,.58).to(e,yb+o)
    put('l',G().stroke(p,s,t),e,SB,v(18,10))
    put('l.ss02',G().rect(0,0,s,ASC),s,SB,SB)
    R=v(40,98);yd=XH+v(128,120)
    put('dotlessi',G().rect(0,0,s,XH),s,SB,SB)
    put('i',G().rect(0,0,s,XH).ell(s/2,yd,R,R),s,SB,SB)
    def jg():
        yj=DSC-o+t/2;e=-v(108,112)
        p=Path(s/2,XH).to(s/2,yj+v(116,120)).vh(s/2-v(96,102),yj,1,.58).to(e,yj)
        return G().stroke(p,s,t)
    put('dotlessj',jg(),s,SB,SB);put('j',jg().ell(s/2,yd,R,R),s,SB,SB)
    # k v w x y z
    def kk(H,XT,W,s,th,j):
        g=G().rect(0,0,s,H)
        h=hw(W-s*.4,XT*.75,th);xt=W-v(10,8);y0=XT*(j-.13);x0=s*.35
        k=(XT-y0)/(xt-h-x0);diag(g,x0,y0,xt-h,XT,h)
        ax=x0+h*.5+(xt-h-x0)*v(.27,.22);ay=XT-k*(xt-h*.5-ax)
        h2=hw(W-ax+h*.3,ay,th*1.03);q=ay/(W-h2-ax+h*.35)
        def meet(xb):  # leg edge through (xb,0) meets arm mid-line
            x=(q*xb-XT+k*(xt-h*.5))/(k+q);return (x,q*(xb-x))
        g.poly(meet(W-h2),meet(W),(W,0),(W-h2,0))
        return g
    Wk=v(446,548);put('k',kk(ASC,XH,Wk,s,s*.94,v(.40,.42)),Wk,SB,DB)
    def vv(W,H,th,y0=0):
        h=hw(W/2+th*.55,H,th);g=G();diag(g,W/2-h/2,y0,0,y0+H,h);diag(g,W/2-h/2,y0,W-h,y0+H,h);return g,h
    Wv=v(480,570);g,h=vv(Wv,XH,s*.95);put('v',g,Wv,DB,DB)
    y=G().add(g);sl=(Wv/2-h/2)/XH;diag(y,Wv/2-h/2+DSC*sl,DSC,Wv/2-h/2+40*sl,40,h);put('y',y,Wv,DB,DB)
    def ww(W,H,th,ov):
        g=G();u=(W+ov)/2;gg,h=vv(u,H,th);return G().add(gg).add(gg,W-u),h
    Ww=v(748,872);th=s*v(.95,.88);h=hw(Ww/4+th*.5,XH,th);put('w',ww(Ww,XH,th,h)[0],Ww,DB,DB)
    def xx(W,H,th,ins):
        h=hw(W,H,th);g=G();diag(g,0,0,W-h-ins,H,h);diag(g,W-h,0,ins,H,h);return g
    Wx=v(462,560);put('x',xx(Wx,XH,s*.97,v(8,8)),Wx,DB,DB)
    def zz(W,H,t,th):
        g=G().rect(0,0,W,t).rect(v(6,4),H-t,W-v(6,4),H);h=hw(W,H-2*t,th*.98)
        g.poly((0,0),(0,t),(W-6-h,H-t),(W-6-h,H),(W-6,H),(W-6,H-t),(h,t),(h,0)) if 0 else g.poly((0,t*.9),(0,t),(W-v(6,4)-h,H-t),(W-v(6,4)-h,H-t*.9),(W-v(6,4),H-t*.9),(W-v(6,4),H-t),(h,t),(h,t*.9));return g
    Wz=v(420,484);put('z',zz(Wz,XH,t,s),Wz,v(36,24),v(36,24))
    # s
    def ess(W,H,y0,s,t,mm,ct=.42):
        yt=y0+H-t/2;yb=y0+t/2;cx=W*.5;cy=y0+H*.505;r1=(yt-cy)/2;r2=(cy-yb)/2
        xl=s/2+W*.022;xr=W-s/2
        p=Path(W-s*.5-W*.0,yt-(yt-cy)*.56).vh(cx,yt,1,.6,.56);p=trim(p,v(.24,.20))
        yl=yt-r1*.94;yr=yb+r2*.96
        p.hv(xl,yl,v(1,.95),.56,.54).c(xl,yl-r1*v(.62,.70),W*.26,cy+r1*.20,cx,cy,mm);kq=r1*.20/(cx-W*.26)
        p.c(W*.76,cy-kq*(W*.76-cx),xr,yr+r2*v(.66,.72),xr,yr,v(1,.95)).vh(cx,yb,1,.54,.56)
        q=Path(cx,yb).hv(s*.5,yb+(cy-yb)*.60,1,.56,.6);q=trim(q,0,1-v(.24,.20))
        p.segs+=q.segs;p.m+=q.m[1:];return G().stroke(p,s,t)
    Ws=v(420,500);put('s',ess(Ws,XH+2*o,-o,s*.97,t*.96,v(1.06,1.06)),Ws,v(34,20),v(36,22))
    # ---------- capitals
    WO=v(756,816);put('O',ringg(WO,CAP+2*o,-o,S,T),WO,v(48,32),v(48,32))
    g=ringg(WO,CAP+2*o,-o,S,T);h=hw(200,200,S*.95)
    diag(g,WO-v(40,20)-h+v(20,30),-v(24,26),WO*.56,v(196,214),h);put('Q',g,WO,v(48,32),v(30,18))
    WC=v(672,716)
    g=G().stroke(cshape(WO,CAP+2*o,-o,S,T,.44,.44,WO*.985),S,T);put('C',g,g.bbox()[2],v(48,32),v(28,16))
    p=cshape(WO,CAP+2*o,-o,S,T,.44,0,WO*.985);xe=p.segs[-1][1][-1][0];yg=CAP*.5-0
    p.segs.pop();p.m.pop();p.p=p.segs[-1][1][-1];p.hv(xe-v(4,6),yg-T*.6,1)
    g=G().stroke(p,S,T);g.rect(WO*.54,yg-T*.62,xe-v(4,6)+S/2,yg+T*.38);put('G',g,xe-4+S/2,v(48,32),v(56,40))
    def dbowl(g,x0,xr,y0,y1,S,T,cx=None,m=1,k=.565):
        cy=(y0+y1)/2;ry=(y1-y0-T)/2;xc=xr-S/2-(cx if cx else min(ry,xr-S-x0)*1.0)
        p=Path(x0,cy+ry,m).to(xc,cy+ry,m).hv(xr-S/2,cy,1,k).vh(xc,cy-ry,m,k).to(x0,cy-ry,m);return g.stroke(p,S,T)
    WD=v(652,712);put('D',dbowl(G().rect(0,0,S,CAP),S*.4,WD,0,CAP,S,T,v(318,315)),WD,SB,v(48,32))
    WB=v(516,604);ym=CAP*.54;g=G().rect(0,0,S,CAP);Tb=T*.94
    dbowl(g,S*.4,WB-v(48,42),ym-Tb/2,CAP,S*.97,Tb);dbowl(g,S*.4,WB,0,ym+Tb/2,S,Tb);put('B',g,WB,SB,v(44,36))
    WP=v(536,612);yp=v(276,240);put('P',dbowl(G().rect(0,0,S,CAP),S*.4,WP,yp,CAP,S,T),WP,SB,v(36,20))
    g=dbowl(G().rect(0,0,S,CAP),S*.4,WP,yp+8,CAP,S,T);WR=WP+v(8,14);h=hw(WR*.55,yp+T,S*.97)
    diag(g,WR-h,0,WP*v(.44,.36),yp+8+T*.5,h);put('R',g,WR,SB,v(22,12))
    def eb(g,W,ys):
        for y,x in ys:g.rect(S*.5,y,x,y+T)
        return g
    WE=v(442,514);put('E',eb(G().rect(0,0,S,CAP),WE,[(0,WE),(CAP-T,WE),(CAP*.54-T/2,WE*.86)]),WE,SB,v(38,24))
    put('F',eb(G().rect(0,0,S,CAP),WE,[(CAP-T,WE-6),(CAP*.50-T/2,WE*.84)]),WE-6,SB,v(26,14))
    put('L',eb(G().rect(0,0,S,CAP),WE,[(0,WE-22)]),WE-22,SB,v(22,12))
    WH=v(572,640);put('H',G().rect(0,0,S,CAP).rect(WH-S,0,WH,CAP).rect(S*.5,CAP*.54-T/2,WH-S*.5,CAP*.54+T/2),WH,SB,SB)
    put('I',G().rect(0,0,S,CAP),S,SB,SB)
    WJ=v(434,520);p=Path(WJ-S/2,CAP).to(WJ-S/2,CAP*.31).vh(WJ*.47,-o+T/2,1,.57).hv(S*.4,CAP*.30,1,.57);p=trim(p,0,.72)
    put('J',(g:=G().stroke(p,S,T)),WJ,v(24,14),SB)
    b=g.bbox()[0];X['J']=(G().add(g,-b),WJ-b,v(28,14),SB)
    WU=v(568,634);p=Path(S/2,CAP).to(S/2,CAP*.38).vh(WU/2,-o+T/2).hv(WU-S/2,CAP*.38).to(WU-S/2,CAP);put('U',G().stroke(p,S,T),WU,SB*.95,SB*.95)
    WT=v(556,620);put('T',G().rect(0,CAP-T,WT,CAP).rect(WT/2-S/2,0,WT/2+S/2,CAP-T*.5),WT,v(24,14),v(24,14))
    WV=v(646,734);put('V',vv(WV,CAP,S*.96)[0],WV,DB,DB)
    WA=v(664,752);g0,h=vv(WA,CAP,S*.96);g=G().add(g0,0,CAP,1,-1);ya=v(148,128);k=(WA/2-h/2)/CAP
    g.rect(k*(ya+T/2)+h*.5,ya,WA-k*(ya+T/2)-h*.5,ya+T*.94);put('A',g,WA,DB,DB)
    WW=v(966,1100);th=S*v(.96,.88);rr=v(.76,.74);h=th
    for _ in range(40):
        sg=(WW-h)/(2+2*rr);h=th*hypot(sg,CAP)/CAP
    g=G()
    for a,b in((sg,0),(WW-h-sg,WW-h)):diag(g,a,0,b,CAP,h)
    for a in(sg,WW-h-sg):diag(g,a,0,(WW-h)/2,CAP*rr,h)
    put('W',g,WW,DB,DB)
    WX=v(612,716);put('X',xx(WX,CAP,S*.97,v(12,10)),WX,DB,DB)
    WY=v(608,706);yy=CAP*.36;h=hw(WY/2+S*.5,CAP-yy,S*.97);g=G().rect(WY/2-S/2,0,WY/2+S/2,yy+v(16,30))
    diag(g,WY/2-h/2,yy,0,CAP,h);diag(g,WY/2-h/2,yy,WY-h,CAP,h);put('Y',g,WY,DB,DB)
    WZ=v(546,610);put('Z',zz(WZ,CAP,T,S),WZ,v(40,26),v(40,26))
    WK=v(576,682);put('K',kk(CAP,CAP,WK,S,S*.95,v(.40,.41)),WK,SB,DB)
    WM=v(772,884);sp=v(46,40);g=G();hm=S*1.0;diag(g,0,0,sp,CAP,hm);diag(g,WM-hm,0,WM-sp-hm,CAP,hm);yv=v(96,70);th=S*v(.95,.84);h=hw(WM/2-sp+th*.5,CAP-yv,th)
    dm=max(0,hm-h)+1;diag(g,WM/2-h/2,yv,sp+dm,CAP,h);diag(g,WM/2-h/2,yv,WM-sp-h-dm,CAP,h);put('M',g,WM,v(48,34),v(48,34))
    WN=v(590,664);h=hw(WN,CAP,S*.97);g=G().rect(0,0,S,CAP).rect(WN-S,0,WN,CAP);diag(g,WN-h,0,0,CAP,h);put('N',g,WN,SB,SB)
    WS=v(524,606);put('S',ess(WS,CAP+2*o,-o,S*.98,T*.97,v(1.08,1.08)),WS,v(42,28),v(44,34))
    for n in 'RKQ':
        a=X[n];X[n+'.ss03']=a
    def tail(g,p0,cn,xe,f,S,T):
        p0,cn=A(*p0),A(*cn);b=p0+(cn-p0)*f;c1=b+(cn-b)*.62;L=xe-cn[0];c2=cn+A(L*.18,0);e=cn+A(L*.72,0)
        return g.stroke(Path(*p0).to(*b).c(*c1,*c2,*e).to(xe,cn[1]),S,T)
    g=dbowl(G().rect(0,0,S,CAP),S*.4,WP-6,yp+20,CAP,S,T);xe=WP+v(66,62)
    tail(g,(WP*v(.40,.40),yp+20+T/2),(WP*v(.80,.79),T/2),xe,.52,S*.98,T);put('R',g,xe,SB,v(26,24))
    g=G().rect(0,0,S,CAP);h=hw(WK-S*.4,CAP*.75,S*.95);xt=WK-v(26,20);y0=CAP*v(.27,.27);x0=S*.35;k=(CAP-y0)/(xt-h-x0)
    diag(g,x0,y0,xt-h,CAP,h);ax=x0+h*.5+(xt-h-x0)*v(.23,.20);ay=CAP-k*(xt-h*.5-ax);xe=WK+v(34,26)
    tail(g,(ax,ay),(WK*v(.80,.79),T/2),xe,.60,S*.98,T);put('K',g,xe,SB,v(26,24))
    g=ringg(WO,CAP+2*o,-o,S,T);yq_=-v(78,84)+T/2
    # ekor lahir dari dalam garis lingkaran, jadi rongga Q tetap bersih
    yq_=-v(106,112)+T/2;q0=A(WO*v(.44,.44),T*.5-o);xq=WO*v(1.05,1.05)
    p=Path(*q0,v(.70,.80)).c(WO*v(.63,.62),q0[1],WO*v(.66,.665),yq_,WO*v(.90,.91),yq_,1).to(xq,yq_);g.stroke(p,S*.96,T);put('Q',g,WO*1.05,v(48,32),v(26,22))
    # ---------- figures (tabular)
    F=v(582,660);D=v(57,160);Dt=v(51,130)
    def fig(n,g,W=None):
        a,_,b,_=g.bbox();W=b-a;X[n]=(G().add(g,-a),W,(F-W)/2,(F-W)/2)
    W0=v(496,592);fig('zero',ringg(W0,CAP+2*o,-o,D,Dt,k=.58))
    xo=v(178,190);h=hw(xo+D*.6,v(190,190),D*.95);g=G().rect(xo,0,xo+D,CAP)
    fl=v(128,168);g.poly((0,CAP-fl-Dt*.1),(0,CAP-fl+Dt*v(1.05,.92)),(xo,CAP),(xo+D*.5,CAP),(xo+D*.5,CAP-Dt*1.12),(xo,CAP-Dt*1.12))
    X['one']=(g,xo+D,(F-xo-D)/2-v(18,14),(F-xo-D)/2+v(18,14))
    W2=v(466,560);yt2=CAP+o-Dt/2;g=G().rect(0,0,W2,Dt)
    p=Path(D*.42,CAP*.70).vh(W2*.48,yt2);p=trim(p,v(.16,.22))
    T2=Dt+v(3,8);xr=W2-D/2-v(8,6);yr=CAP*.705;p.hv(xr,yr,1)
    E2=A(W2*v(.57,.56),CAP*v(.335,.345));K0=A(0,Dt);u=A(.77,.64)   # sisi kiri garis miring jatuh tepat di sudut alas
    for _ in range(60):
        n=A(-u[1],u[0]);o2=n*A((D/2)**2,(T2/2)**2)/hypot(n[0]*D/2,n[1]*T2/2);u=E2+o2-K0;L2=hypot(*u);u=u/L2
    tI=(xr-E2[0])/u[0];yI=E2[1]+u[1]*tI;e2=E2-u*L2
    p.c(xr,yr+(yI-yr)*.66,*(E2+u*tI*.62),*E2).to(*e2)
    g.stroke(p,D,T2);fig('two',g)
    W3=v(476,570);g=G();yc=CAP*.53
    r1=(yt2-yc)/2;y3b=-o+Dt/2;x1=W3-D/2-v(22,18);cx=W3*.47
    p=trim(Path(D*.5+v(10,6),CAP*.74).vh(cx,yt2),v(.20,.24)).hv(x1,yt2-r1).vh(cx+v(8,8),yc,.94).to(W3*.33,yc,.94);g.stroke(p,D,Dt)
    r2=(yc-y3b)/2;p=Path(W3*.33,yc,.94).to(cx+v(8,8),yc,.94).hv(W3-D/2,yc-r2).vh(cx,y3b);q=trim(Path(cx,y3b).hv(D*.5-v(4,2),CAP*.27),0,v(.80,.76));p.segs+=q.segs;p.m+=q.m[1:]
    g.stroke(p,D,Dt);fig('three',g)
    W4=v(520,614);yb4=v(146,128);xs=W4-v(92,78)-D;g=G().rect(xs,0,xs+D,CAP).rect(0,yb4,W4,yb4+Dt)
    h=hw(xs+D*.4,CAP-yb4-Dt,D*.98);g.poly((0,yb4+Dt*.5),(0,yb4+Dt),(xs+D*.45-h*.55,CAP),(xs+D*.5,CAP),(xs+D*.5,CAP-D*.35),(h*.97,yb4+Dt),(h*.97,yb4+Dt*.5))
    fig('four',g)
    W5=v(476,566);y5=v(452,466);g=G();l5=v(52,36)
    g.rect(l5+D*.3,CAP-Dt,W5-v(28,24),CAP)
    cy5=(y5-Dt/2+y3b)/2;ry=(y5-Dt/2-y3b)/2
    # perut berangkat tegak dari kaki batang, jadi keduanya berbagi satu tepi bawah
    xl5=lambda y:l5-v(16,10)+v(24,18)*(y-v(318,296))/(CAP-v(318,296))
    yb5=cy5+ry*v(.40,.34);m5=v(.86,.84);x5=xl5(yb5)+D*(.97-m5/2)
    p=Path(x5,yb5,m5).vh(W5*.48,cy5+ry,1,.60,.56).hv(W5-D/2,cy5).vh(W5*.45,cy5-ry);q=trim(Path(W5*.45,cy5-ry).hv(D*.5-v(4,2),CAP*.26),0,v(.80,.76));p.segs+=q.segs;p.m+=q.m[1:]
    g.poly((xl5(yb5),yb5),(xl5(CAP),CAP),(xl5(CAP)+D*.98,CAP),(xl5(yb5)+D*.97,yb5))
    g.stroke(p,D,Dt);fig('five',g)
    W6=v(496,584);H6=v(452,462);g=ringg(W6,H6+o,-o,D,Dt)
    c6=(H6-o)/2;p=Path(D/2,c6).to(D/2,c6+8).c(D/2,c6+v(170,150),W6*.30,yt2-v(30,20),W6*.62,yt2-v(0,0)).to(W6*.62+v(60,70),yt2+v(1,1))
    p=Path(D/2,c6).c(D/2,CAP*.62,W6*.24,yt2,W6*.60,yt2).c(W6*.71,yt2,W6*.80,yt2-v(12,8),W6*.87,yt2-v(42,30))
    g.stroke(p,D,Dt);fig('six',g)
    a=X['six'];X['nine']=(G().add(a[0],a[1],CAP,-1,-1),a[1],a[2],a[3])
    W7=v(472,560);h=hw(W7*.78,CAP-Dt,D);g=G().rect(0,CAP-Dt,W7,CAP);g.poly((v(94,70),0),(v(94,70)+h,0),(W7,CAP-Dt),(W7,CAP-Dt*.5),(W7-h,CAP-Dt*.5),(W7-h,CAP-Dt));fig('seven',g)
    W8=v(490,584);Hb=v(396,404);g=ringg(W8,Hb,-o,D,Dt*.97);Wt=W8-v(52,48);Ht=CAP+2*o-Hb+Dt*.97;g.add(ringg(Wt,Ht,0,D*.97,Dt*.97),(W8-Wt)/2,CAP+o-Ht);fig('eight',g)
    for n_,l_,r_ in (('zero',(42,30),(42,30)),('one',(30,20),(66,50)),('two',(34,24),(34,24)),('three',(30,20),(40,28)),('four',(22,14),(22,14)),('five',(34,24),(40,28)),('six',(42,30),(38,28)),('seven',(24,16),(20,12)),('eight',(38,28),(38,28)),('nine',(38,28),(42,30))):
        a=X[n_];X[n_+'.tf']=a;X[n_]=(a[0],a[1],v(*l_),v(*r_))
    # ---------- punctuation & symbols
    R=v(42,96);P=v(52,34)
    dot=lambda g,x,y,r=R:g.ell(x,y,r,r)
    put('period',dot(G(),R,R-4),2*R,P,P)
    put('colon',dot(dot(G(),R,R-4),R,XH-R-10),2*R,P,P)
    def comma(g,x,y):  # dot with tail, anchored by dot centre
        g.ell(x,y,R,R);return g.poly((x-R*.15,y-R*.3),(x+R*.995,y-R*.1),(x+R*.35,y-R*2.15),(x-R*.62,y-R*2.15))
    put('comma',comma(G(),R,R-4),2*R,P,P)
    put('semicolon',dot(comma(G(),R,R-4),R,XH-R-10),2*R,P,P)
    put('ellipsis',dot(dot(dot(G(),R,R-4),R*3+P*1.5,R-4),R*5+P*3,R-4),6*R+P*3,P,P)
    put('periodcentered',dot(G(),R,CAP*.40),2*R,P,P);put('bullet',dot(G(),R*1.6,CAP*.40,R*1.6),3.2*R,P,P)
    eg=G().poly((R-S*.5-v(3,2),CAP),(R+S*.5+v(3,2),CAP),(R+S*.40,CAP*.31),(R-S*.40,CAP*.31))
    put('exclam',dot(G().add(eg),R,R-4),2*R,P+6,P+6);put('exclamdown',G().add(X['exclam'][0],0,XH,1,-1),2*R,P+6,P+6)
    Wq=v(424,510);q=trim(Path(D*.5,CAP*.72).vh(Wq*.48,yt2),v(.18,.24)).hv(Wq-D/2,CAP*.70)
    xa_,xb_=Wq-D/2,Wq*.49;M_=A(xa_*.55+xb_*.45,CAP*v(.512,.535));u_=A(.84,.54);ye_=CAP*v(.312,.345)
    ta,tb_=(xa_-M_[0])/u_[0],(M_[0]-xb_)/u_[0];Ia,Ib=M_+u_*ta,M_-u_*tb_;ya_=CAP*.70
    q.c(xa_,ya_+(Ia[1]-ya_)*.72,*(M_+u_*ta*.60),*M_).c(*(M_-u_*tb_*.62),xb_,Ib[1]+(ye_+6-Ib[1])*.30,xb_,ye_+6).to(xb_,ye_)
    g=dot(G().stroke(q,D,Dt),Wq*.49,R-4);b=g.bbox()[0];put('question',G().add(g,-b),Wq-b,v(26,14),v(26,14))
    put('questiondown',G().add(X['question'][0],Wq-b,XH,-1,-1),Wq-b,v(26,14),v(26,14))
    ql=v(250,240);qq=lambda g,x:g.poly((x,CAP+10),(x+s*1.06,CAP+10),(x+s*.86,CAP+10-ql),(x+s*.20,CAP+10-ql))
    put('quotesingle',qq(G(),0),s*1.06,P,P);dd=s*1.06+v(70,44);put('quotedbl',qq(qq(G(),0),dd),dd+s*1.06,P,P)
    cg=comma(G(),R,0);yq=CAP-R+8;dq=2*R+v(38,18)
    cr=G().add(cg,0,yq);cl=G().add(cg,2*R,CAP-R*2.15+8,-1,-1)
    put('quoteright',cr,2*R,P*.8,P*.8);put('quoteleft',cl,2*R,P*.8,P*.8)
    put('quotedblright',G().add(cr).add(cr,dq),dq+2*R,P*.8,P*.8);put('quotedblleft',G().add(cl).add(cl,dq),dq+2*R,P*.8,P*.8)
    put('quotesinglbase',G().add(X['comma'][0]),2*R,P,P);put('quotedblbase',G().add(X['comma'][0]).add(X['comma'][0],dq),dq+2*R,P,P)
    ax=v(262,252);bar=lambda W,y=ax:G().rect(0,y-t/2,W,y+t/2)
    put('hyphen',bar(v(250,280)),v(250,280),v(48,32),v(48,32));put('endash',bar(500),500,v(40,26),v(40,26));put('emdash',bar(860),860,v(40,26),v(40,26))
    put('underscore',G().rect(0,-130,520,-130+t),520,0,0)
    WL=v(330,420);hL=hw(WL,ASC+90,s*.9);put('slash',diag(G(),0,-90,WL-hL,ASC,hL),WL,DB,DB);put('backslash',diag(G(),WL-hL,-90,0,ASC,hL),WL,DB,DB)
    put('bar',G().rect(0,-160,s*.9,ASC+40),s*.9,v(100,80),v(100,80));put('brokenbar',G().rect(0,-160,s*.9,240).rect(0,340,s*.9,ASC+40),s*.9,v(100,80),v(100,80))
    WBk=v(180,244);bk=G().rect(0,-120,s*.95,ASC+10).rect(s*.4,-120,WBk,-120+t).rect(s*.4,ASC+10-t,WBk,ASC+10)
    put('bracketleft',bk,WBk,v(80,58),v(22,12));put('bracketright',G().add(bk,WBk,0,-1,1),WBk,v(22,12),v(80,58))
    WPp=v(176,240);ymid=(ASC-110)/2;p=Path(WPp-s*.5,ASC+16).c(WPp*.45,ASC*.8,s*.47,ASC*.62,s*.47,ymid).c(s*.47,ymid*2-ASC*.62,WPp*.45,ymid*2-ASC*.8,WPp-s*.5,ymid*2-ASC-16)
    pr=G().stroke(p,s*.95,t);W=pr.bbox()[2];put('parenleft',pr,W,v(58,40),v(20,10));put('parenright',G().add(pr,W,0,-1,1),W,v(20,10),v(58,40))
    WBr=v(236,300);xc=v(96,112)
    p=Path(WBr,ASC+10-t/2).to(xc+v(80,100),ASC+10-t/2).hv(xc,ASC-v(110,130)).to(xc,ymid+v(90,110)).vh(0,ymid,1,.62);q=Path(0,ymid).hv(xc,ymid-v(90,110),1,.62).to(xc,-v(10,-20)).vh(xc+v(80,100),-120+t/2).to(WBr,-120+t/2)
    g=G().stroke(p,s*.95,t).stroke(q,s*.95,t);put('braceleft',g,WBr,v(26,14),v(26,14));put('braceright',G().add(g,WBr,0,-1,1),WBr,v(26,14),v(26,14))
    # math, all on F width
    M=v(440,500);mc=v(312,316);ms=v(52,116);mb=lambda y,g=None:(g or G()).rect(0,y-ms/2,M,y+ms/2)
    def math(n,g,W=M):put(n,g,W,(F-W)/2,(F-W)/2)
    math('minus',mb(mc));math('plus',mb(mc).rect(M/2-ms/2,mc-M/2,M/2+ms/2,mc+M/2));ge=v(80,104)
    math('equal',mb(mc-ge,mb(mc+ge)));math('plusminus',mb(ms/2,mb(mc+60).rect(M/2-ms/2,mc+60-M/2+v(20,40),M/2+ms/2,mc+60+M/2-v(20,30))))
    g=mb(mc-ge,mb(mc+ge));h=hw(M*.6,M+60,ms*.9);diag(g,M*.22,mc-M/2-30,M*.78-h,mc+M/2+30,h);math('notequal',g)
    math('divide',mb(mc).ell(M/2,mc+v(150,190),R*.95,R*.95).ell(M/2,mc-v(150,190),R*.95,R*.95))
    q=v(150,165);e=ms*.707/2;xg=G()
    for sg in (1,-1):xg.poly((M/2-q-e,mc-sg*(q-e)),(M/2-q+e,mc-sg*(q+e)),(M/2+q+e,mc+sg*(q-e)),(M/2+q-e,mc+sg*(q+e)))
    math('multiply',xg)
    def chev(H,W,y,th):  # '<'
        u=H/2;hh=th*hypot(W,u)/W;return G().poly((0,y+hh/2),(W,y+u+hh/2),(W,y+u-hh/2),(0,y-hh/2)).poly((0,y+hh/2),(W,y-u+hh/2),(W,y-u-hh/2),(0,y-hh/2))
    le=chev(v(330,300),M,mc,ms*.95);math('less',le);math('greater',G().add(le,M,0,-1,1))
    le2=chev(v(300,250),M,mc+v(50,75),ms*.95);math('lessequal',mb(ms/2,G().add(le2)));math('greaterequal',mb(ms/2,G().add(le2,M,0,-1,1)))
    p=Path(0,mc-v(34,38)).c(M*.06,mc+v(50,48),M*.27,mc+v(74,72),M*.5,mc).c(M*.73,mc-v(74,72),M*.94,mc-v(50,48),M,mc+v(34,38));math('asciitilde',G().stroke(p,ms,ms*.95))
    cW=v(400,470);hc=hw(cW/2,330,s*.85);g=G();diag(g,0,CAP-330,cW/2-hc/2,CAP,hc);diag(g,cW-hc,CAP-330,cW/2-hc/2,CAP,hc);math('asciicircum',g,cW)
    gW=v(210,270);gu=chev(v(340,350),gW,XH*.48,s*.9);dg=gW*v(.86,1.0)+v(0,16)
    put('guilsinglleft',gu,gW,v(34,22),v(40,26));put('guilsinglright',G().add(gu,gW,0,-1,1),gW,v(40,26),v(34,22))
    put('guillemotleft',G().add(gu).add(gu,dg),gW+dg,v(34,22),v(40,26));put('guillemotright',G().add(gu,gW,0,-1,1).add(gu,gW+dg,0,-1,1),gW+dg,v(40,26),v(34,22))
    # numbersign percent ampersand at asterisk
    N=v(560,650);g=G();hn=D*v(.92,.74);k=v(80,76)
    for x in (v(110,92),v(330,350)):diag(g,x,0,x+k,CAP,hn)
    tn=Dt*v(.95,.8);g.rect(v(0,0),CAP*.29-tn/2,N-24,CAP*.29+tn/2).rect(24,CAP*.70-tn/2,N,CAP*.70+tn/2);put('numbersign',g,N,v(30,18),v(30,18))
    r=v(276,336);sp=ringg(r,v(330,350),0,D*v(.92,.72),Dt*v(.95,.78));WPc=v(790,930);g=G().add(sp,0,CAP+o-v(330,350)).add(sp,WPc-r,-o);h=D*v(.9,.72);diag(g,WPc*.255,0,WPc*.745-h,CAP,h);put('percent',g,WPc,v(38,24),v(38,24))
    # ampersand
    WAm=v(622,730);g=G();xa=WAm*.42
    lx=v(48,34)
    p=Path(WAm-S*.62,-0+0).to(WAm*.24,CAP*.60) if 0 else None
    b0=ringpath(xa,CAP+o-Dt/2-v(142,132),v(128,128),v(142,132)); 
    q=Path(xa+v(20,20),CAP*.565).c(WAm*.24,CAP*.49,D/2,CAP*.40,D/2,CAP*.255).vh(WAm*.40,-o+Dt/2).c(WAm*.66,-o+Dt/2,WAm*.83,CAP*.20,WAm*.86,CAP*.44)
    h=hw(WAm*.55,CAP*.7,D*.95)
    ty=CAP*.66;tx=xa-v(128,128)
    p=Path(xa+v(20,20),CAP*.55).c(xa+v(90,96),CAP*.59,xa+v(136,132),CAP*.66,xa+v(136,132),CAP*.785).vh(xa+v(2,2),yt2).hv(xa-v(134,130),CAP*.79).c(xa-v(134,130),CAP*.70,xa-v(96,84),CAP*.63,xa-v(40,20),CAP*.55)
    
    q=Path(WAm*.86,CAP*.44).c(WAm*.83,CAP*.20,WAm*.66,-o+Dt/2,WAm*.40,-o+Dt/2).hv(D/2,CAP*.255).c(D/2,CAP*.40,WAm*.24,CAP*.475,xa+v(20,20),CAP*.565).c(xa+v(96,96),CAP*.565+v(76,76)*CAP*.09/(xa+v(20,20)-WAm*.24),xa+v(136,132),CAP*.68,xa+v(136,132),CAP*.785)
    q.segs+=p.segs[1:];q.m+=p.m[2:];g.stroke(q,D*.98,Dt*.98)
    diag(g,WAm-h,0,xa-v(40,20)-h*.55,CAP*.56,h);put('ampersand',g,WAm,v(36,22),v(18,8))
    WAt=v(872,1000);yA=v(284,286);HA=v(856,884);sa=s*v(.92,.74);ta=t*v(.96,.78);cx=WAt*.495
    wi=v(410,452);hi=v(440,462);xl_=v(186,206);xe_=xl_+wi;xi=xe_-sa/2;xR=WAt-sa/2;yb_=yA-hi/2+ta/2
    p=Path(xi,yA+hi/2-o).to(xi,yb_+v(112,122)).vh(xi+(xR-xi)*v(.46,.47),yb_,1,.58).hv(xR,yA+v(24,26),1,.58).vh(cx,yA+HA/2-ta/2).hv(sa/2,yA).vh(cx*1.03,yA-HA/2+ta/2).to(WAt*.765,yA-HA/2+ta/2)
    e_=v(3,26);g=G().stroke(p,sa,ta);g.ring(ringpath(xl_+(wi-e_)/2,yA,(wi-e_-sa)/2,(hi-ta)/2,.565,(1,1,v(.8,.56),1)),sa,ta);put('at',g,WAt,v(46,32),v(46,32))
    ar=v(150,170);aw=s*v(.8,.62);g=G();ac=(ar+10,CAP-ar+20)
    for i in range(5):
        a=np.pi/2+i*2*np.pi/5;c_,s_=np.cos(a),np.sin(a);n=A(-s_,c_)*aw/2;c0=A(*ac);e_=c0+A(c_,s_)*ar;b_=c0-A(c_,s_)*aw*.3;g.poly(b_-n*.8,b_+n*.8,e_+n*1.1,e_-n*1.1)
    b=g.bbox();put('asterisk',G().add(g,-b[0]),b[2]-b[0],v(30,18),v(30,18))
    put('degree',G().add(ringg(v(250,290),v(250,290),0,s*v(.9,.65),t*v(.95,.8)),0,CAP+o-v(250,290)),v(250,290),v(34,22),v(34,22))
    # currency
    g=ess(WS*.94,CAP-20,10,S*v(.98,.94),T*v(.97,.92),v(1.08,1.04));c=WS*.47;bw=D*v(.85,.6);g.rect(c-bw/2,CAP-60,c+bw/2,CAP+85).rect(c-bw/2,-85,c+bw/2,60);put('dollar',g,WS*.94,(F-WS*.94)/2,(F-WS*.94)/2)
    a=X['c'];g=G().add(a[0]);c=Wc*.52;g.rect(c-bw/2,XH-40,c+bw/2,XH+90).rect(c-bw/2,-90,c+bw/2,40);put('cent',g,a[1],(F-a[1])/2,(F-a[1])/2)
    We_=v(560,610);g=G().add(G().stroke(cshape(We_,CAP+2*o,-o,D,Dt,.42,.42),D,Dt),v(50,46));tn=Dt*v(.9,.62)
    for y in (CAP*.5+v(58,58),CAP*.5-v(58,58)):g.rect(0,y-tn/2,v(400,420),y+tn/2)
    b=g.bbox();put('Euro',g,b[2],v(16,6),v(16,8))
    WLb=v(480,560);p=trim(Path(WLb-D*.5,CAP*.70).vh(WLb*.60,yt2),v(.2,.2)).hv(v(110,96)+D/2,CAP*.70).to(v(110,96)+D/2,CAP*.24).c(v(110,96)+D/2,CAP*.14,v(80,80)+D*.3,CAP*.08,v(30,30)+D*.3,Dt*.53);g=G().stroke(p,D,Dt).rect(v(20,10),0,WLb,Dt).rect(0,CAP*.42-tn/2,v(370,430),CAP*.42+tn/2);math('sterling',g,WLb)
    g=G().add(X['Y'][0]);W=WY
    for y in (v(238,222),v(120,96)):g.rect(W*.14,y-tn/2,W*.86,y+tn/2)
    math('yen',g,W)
    # misc letters
    def slashed(n,W,H,m):
        a=X[n];g=G().add(a[0]);h=hw(W*.95,H+80,s*.82);diag(g,W*.04,-40,W*.96-h,H+40,h);put(m,g,W,a[2],a[3])
    slashed('o',Wo,XH,'oslash');slashed('O',WO,CAP,'Oslash')
    ov=s*.92;g=G().add(X['a'][0]).add(X['e'][0],Wa-ov);put('ae',g,Wa-ov+We,v(36,24),RB*.9)
    g=G().add(X['o'][0]).add(X['e'][0],Wo-ov);put('oe',g,Wo-ov+We,RB,RB*.9)
    WAE=v(900,1010);g=G();xe=WAE-WE;h=hw(xe+S*.4,CAP,S*.96);g.add(X['E'][0],xe);diag(g,0,0,xe+S*.45-h*.5,CAP,h);kk_=(xe+S*.45-h*.5)/CAP;g.rect(kk_*(ya+T*.5)+h*.5,ya,xe+S*.5,ya+T*.94);g.rect(xe+S*.45-h*.5,CAP-T,xe+S,CAP);put('AE',g,WAE,DB,v(38,24))
    g=ringg(WO*.92,CAP+2*o,-o,S,T,(1,1,.6,1));xo_=WO*.92-S*1.05;g=G().add(g).add(X['E'][0],xo_);put('OE',g,xo_+WE,v(48,32),v(38,24))
    g=G().add(X['D'][0]);g.rect(-v(48,40),CAP*.505-T*.45,WD*.48,CAP*.505+T*.45);put('Eth',g,WD,SB,v(48,32));put('Dcroat',G().add(g),WD,SB,v(48,32))
    g=G().add(X['d'][0]).rect(Wb-s-v(120,140),v(610,606),Wb+v(56,40),v(610,606)+t*v(.95,.75));put('dcroat',g,Wb,RB,SB*.7)
    g=G().rect(0,0,S,CAP);dbowl(g,S*.4,WP,v(136,112),v(136,112)+v(420,450),S,T);put('Thorn',g,WP,SB,v(36,20))
    put('thorn',bowl(1).rect(0,DSC,s,ASC),Wb,SB,RB)
    He=v(480,490);g=ringg(Wo,He+o,-o,s,t);p=Path(Wo-s/2,He/2).c(Wo-s/2,He*1.0,Wo*.66,ASC*.86,Wo*.24,ASC-10);g.stroke(p,s,t);h=t*.8;g.poly((Wo*.30,ASC-v(150,170)),(Wo*.30,ASC-v(150,170)+h*1.1),(Wo*.86,ASC-v(20,30)+h*.4),(Wo*.86,ASC-v(20,30)-h*.7));put('eth',g,Wo,RB,RB)
    Wg=v(500,584);yg=ASC+o-t/2
    p=Path(s/2,0).to(s/2,ASC*.70).vh(Wg*.45,yg).hv(Wg-s/2-v(34,30),ASC*.77).vh(Wg*.50,XH*.80 if 0 else ASC*.55).to(Wg*.40,ASC*.55)
    g=G().stroke(p,s,t);y1=ASC*.55;p=Path(Wg*.40,y1).to(Wg*.50,y1).hv(Wg-s/2,(y1+yb)/2).vh(Wg*.5,yb).to(Wg*.36,yb);g.stroke(p,s,t);put('germandbls',g,Wg,SB,RB*.9)
    a=X['l.ss02'];g=G().add(X['l'][0]);g.poly((-v(70,60),v(290,270)),(-v(70,60),v(290,270)+t*1.15),(s+v(70,60),v(420,400)+t*.55),(s+v(70,60),v(420,400)-t*.6));put('lslash',g,X['l'][1],SB,v(18,10))
    g=G().add(X['L'][0]);g.poly((-v(70,50),v(250,240)),(-v(70,50),v(250,240)+T*1.15),(S+v(150,130),v(450,430)+T*.5),(S+v(150,130),v(450,430)-T*.65));put('Lslash',g,WE-22,SB,v(22,12))
    # superscripts, ordinals, section, paragraph, copyright
    for n,m in (('one','onesuperior'),('two','twosuperior'),('three','threesuperior'),('four','foursuperior')):
        a=X[n];k=.6;put(m,G().add(a[0],0,CAP-CAP*k,k,k),a[1]*k,a[2]*k,a[3]*k)
        X['_dn'+n]=(G().add(a[0],0,0,k,k),a[1]*k,0,0)
    for m,a_,b_ in(('onehalf','one','two'),('onequarter','one','four'),('threequarters','three','four')):
        A1=X[a_+'superior'];B1=X['_dn'+b_];g=G().add(A1[0]);f=A1[1]-v(10,20);h=D*v(.85,.6);fw=v(330,360);diag(g,f,0,f+fw-h,CAP,h);g.add(B1[0],f+fw-v(30,20)-v(40,60));put(m,g,f+fw-v(70,80)+B1[1],v(36,22),v(36,22))
    a=X['a'];put('ordfeminine',G().add(a[0],0,CAP-XH*.62,.62,.62),a[1]*.62,30,30);a=X['o'];put('ordmasculine',G().add(a[0],0,CAP-XH*.62,.62,.62),a[1]*.62,30,30)
    Wx_=v(424,500);sx=D*v(.94,.80);tx_=Dt*v(.94,.74);yc_=(CAP+o-128)/2;h_=(CAP+o+128)/2-tx_/2;xl=sx/2;xr=Wx_-sx/2;cx=Wx_/2;hw_=(xr-xl)/2
    Y=lambda k_:yc_+k_*h_
    p=trim(Path(xr,Y(.60)).vh(cx,Y(1)),v(.24,.26)).hv(xl,Y(.665),1,.565).c(xl,Y(.50),cx-hw_*.52,Y(.43),cx,Y(.335),1.04).c(cx+hw_*.52,Y(.24),xr,Y(.165),xr,Y(-.01),1).vh(cx-hw_*.10,Y(-.325),.45,.58);p=trim(p,0,v(.95,.93))
    a=G().stroke(p,sx,tx_);g=G().add(a).add(a,Wx_,2*yc_,-1,-1);put('section',g,Wx_,v(40,28),v(40,28))
    Wp_=v(470,540);g=G().rect(Wp_-S*.9,-60,Wp_,CAP).rect(Wp_-S*.9*2-v(60,24),-60,Wp_-S*.9-v(60,24),CAP).rect(Wp_*.42,CAP-T,Wp_,CAP).ell(Wp_*v(.36,.26),CAP-v(190,200),Wp_*v(.36,.30),v(190,200)).rect(Wp_*v(.36,.26),CAP-v(380,400),Wp_-S*.9*1.5-v(60,24),CAP);put('paragraph',g,Wp_,v(30,16),v(70,50))
    Cc=v(740,760);rc=ringg(Cc,Cc,0,v(44,72),v(44,72));k=.52;yk=CAP/2-Cc/2
    g=G().add(rc,0,yk);a=X['C'];k=.54;g.add(a[0],Cc*.5-a[1]*k*.52,CAP/2-CAP*k/2,k,k);put('copyright',g,Cc,40,40)
    g=G().add(rc,0,yk);a=X['R'];g.add(a[0],Cc*.5-a[1]*k*.46,CAP/2-CAP*k/2,k,k);put('registered',g,Cc,40,40)
    k=.50;a=X['T'];b=X['M'];g=G().add(a[0],0,CAP*(1-k),k,k).add(b[0],a[1]*k+v(36,24),CAP*(1-k),k,k);put('trademark',g,a[1]*k+v(36,24)+b[1]*k,v(30,18),v(40,26))
    ay=v(290,290);AW=v(640,680);u=v(190,200);g=G().rect(0,ay-t*.5,AW-s*.7,ay+t*.5);e=s*.72
    g.poly((AW,ay),(AW-u,ay+u),(AW-u-e,ay+u-e),(AW-e*2,ay)).poly((AW,ay),(AW-u,ay-u),(AW-u-e,ay-u+e),(AW-e*2,ay));put('arrowright',g,AW,40,40);put('arrowleft',G().add(g,AW,0,-1,1),AW,40,40)
    # swap (x,y) for vertical arrows
    vert=G()
    for c in g.c:vert.c.append(rev([(k_,[A(q[1]-(ay-u-e),q[0]+v(0,0)) for q in s_]) for k_,s_ in c]))
    b=vert.bbox();vert=G().add(vert,-b[0]);W=b[2]-b[0];put('arrowup',vert,W,40,40);put('arrowdown',G().add(vert,0,AW,1,-1),W,40,40)
    a=X['u'];put('mu',G().add(a[0]).rect(0,DSC,s,XH*.5),a[1],SB,SB)
    # ---------- accents: centred on x=0, sitting for x-height
    Ac={};y0=XH+v(66,52);aw=v(150,196)
    h=v(56,118);g=G();ah=v(140,136)
    Ac['acute']=G().poly((-v(62,88),y0),(v(6,34)-v(10,8),y0),(v(84,120),y0+ah),(v(84,120)-v(68,140),y0+ah))
    Ac['grave']=G().add(Ac['acute'],0,0,-1,1)
    h=v(62,120);w_=v(142,184);g=G().poly((-w_,y0),(-w_+h,y0),(0,y0+ah-v(62,66)),(w_-h,y0),(w_,y0),(h*.5,y0+ah),(-h*.5,y0+ah));Ac['circumflex']=g
    Ac['caron']=G().add(g,0,2*y0+ah,1,-1)
    r_=v(38,72);Ac['dieresis']=G().ell(-v(100,116),y0+r_+8,r_,r_).ell(v(100,116),y0+r_+8,r_,r_)
    Ac['dotaccent']=G().ell(0,y0+v(40,84)+4,v(40,84),v(40,84))
    tm=v(46,88);Ac['macron']=G().rect(-v(140,172),y0+20,v(140,172),y0+20+tm)
    ym_=y0+v(62,64);W_=v(150,186);p=Path(-W_,ym_-v(28,26)).c(-W_*.86,ym_+v(52,44),-W_*.44,ym_+v(56,50),0,ym_).c(W_*.44,ym_-v(56,50),W_*.86,ym_-v(52,44),W_,ym_+v(28,26));Ac['tilde']=G().stroke(p,v(50,96),v(46,86))
    bt_=v(48,88);p=Path(-v(116,136),y0+ah).vh(0,y0+bt_/2+2,1,.6).hv(v(116,136),y0+ah,1,.6);Ac['breve']=G().stroke(p,v(50,96),bt_)
    rr=v(96,122);Ac['ring']=G().add(ringg(2*rr,2*rr,0,v(44,64),v(42,60)),-rr,y0-10)
    Ac['hungarumlaut']=G().add(Ac['acute'],-v(76,98)).add(Ac['acute'],v(76,98)) if 0 else G().add(Ac['acute'],-v(80,80),0,.9,1).add(Ac['acute'],v(80,130),0,.9,1)
    Ac['dotbelow']=G().ell(0,-v(66,62)-v(40,84),v(40,84),v(40,84))
    c_=v(46,82);p=Path(v(4,4),20).to(v(-2,-2),-v(58,48)).to(v(-2,-2),-v(58,48)-.5) if 0 else None
    p=Path(-v(20,20),-v(62,54)).c(v(60,60),-v(48,40),v(84,96),-v(84,86),v(84,96),-v(120,124)).c(v(84,96),-v(170,186),v(10,4),-v(196,212),-v(92,104),-v(178,186));Ac['cedilla']=G().stroke(p,c_*1.1,c_).poly((-v(24,42),10),(v(24,42),10),(v(10,30),-v(80,86)),(-v(38,54),-v(80,86)))
    p=Path(v(30,30),10).c(-v(60,60),-v(50,50),-v(80,90),-v(110,110),-v(56,60),-v(150,152)).c(-v(30,30),-v(176,176),v(20,20),-v(178,178),v(60,70),-v(158,156));Ac['ogonek']=G().stroke(p,c_*1.1,c_)
    k_=.84;Ac['commabelow']=G().add(cg,-R*k_,-v(74,66)-R*k_*.4,k_,k_)
    b=Ac['commabelow'].bbox();Ac['commaabove']=G().add(Ac['commabelow'],0,y0+b[3]+v(6,4) - 0,-1,-1)
    b=Ac['commaabove'].bbox();Ac['commaabove']=G().add(Ac['commaabove'],0,y0-b[1])
    for n,g in Ac.items():
        if n in('dotbelow','commabelow','commaabove'):continue
        b=g.bbox();put(n,G().add(g,-b[0]),b[2]-b[0],60,60)
    # spacing half rings used in Arabic transliteration
    r_=v(92,112);p=Path(r_+20,0).vh if 0 else Path(v(130,170),CAP+o-t*.4).hv(s*.4,CAP-v(110,120)).vh(v(130,170),CAP-v(222,242));g=G().stroke(p,s*.8,t*.8);b=g.bbox();put('ayn',G().add(g,-b[0]),b[2]-b[0],40,40);put('hamza',G().add(g,b[2],0,-1,1),b[2]-b[0],40,40)
    # composites
    comp={}
    def mk(ch,base,acc,dx=0):comp[ch]=(base,acc,dx)
    for a_,m in (('grave','ÀÈÌÒÙàèìòù'),('acute','ÁÉÍÓÚÝáéíóúýĆćŃńŚśŹźĹŔŕ'),('circumflex','ÂÊÎÔÛâêîôûŴŵŶŷĈĉĜĝŜŝĤĴĵ'),('tilde','ÃÑÕãñõĨĩŨũ'),('dieresis','ÄËÏÖÜäëïöüÿŸ'),('ring','ÅåŮů'),('caron','ČčĎĚěŇňŘřŠšŽžǦǧ'),('macron','ĀāĒēĪīŌōŪūḠḡ'),('breve','ĂăĔĕĞğĬĭŎŏŬŭ'),('dotaccent','ĊċĖėĠġİŻżẎẏ'),('hungarumlaut','ŐőŰű'),('dotbelow','ḌḍḤḥṢṣṬṭẒẓḲḳẠạẸẹỊịỌọỤụ'),('cedilla','ÇçŞş'),('ogonek','ĄąĘęĮįŲų'),('commabelow','ĢĶķĻļŅņŖŗȘșȚț'),('commaabove','ģ'),('grave','ẀẁỲỳ'),('acute','Ẃẃ'),('dieresis','Ẅẅ'),('acute','ĺ'),('circumflex','ĥ'),('caron','Ť')):
        import unicodedata as U
        for ch in m:mk(ch,U.normalize('NFD',ch)[0],a_)
    for ch,(b_,a_,dx) in comp.items():
        bn={'i':'dotlessi','j':'dotlessj'}.get(b_,b_) if a_ not in('dotbelow','ogonek') else b_
        g0,W,l,r=X[bn];ag=Ac[a_];cx=W/2
        low=b_.islower()
        cx={'r':W*.52,'a':W*.50,'L':S/2+20,'f':W/2,'t':v(92,84)+s/2+v(14,22),'g':Wb/2,'l':s/2,'P':W/2,'E':W*.52,'R':W*.5,'j':s/2,'J':W-S/2,'G':W*.52,'C':W*.54,'c':W*.53,'K':W*.5}.get(b_,cx)
        dy=(ASC-XH if ch in'ĺĥ' else 0) if low or a_ in('dotbelow','cedilla','ogonek','commabelow') else CAP-XH-v(8,18)
        if a_=='ring' and b_=='A':dy-=v(26,26)
        if a_=='dotbelow' and b_=='y':cx+=v(120,130)
        if a_=='ogonek':cx={'a':W-s*.8,'e':W*.66,'A':W-S*.8,'E':W*.72,'I':S*.55,'i':s*.55,'u':W-s*.8,'U':W*.56}[b_]
        if a_=='tilde' and bn=='dotlessi' or a_ in('macron','breve') and bn=='dotlessi':
            g=G().add(g0).add(ag,cx,dy,.82,1)
        else:g=G().add(g0).add(ag,cx,dy)
        ex=max(0,(ag.bbox()[2]*.9 if bn=='dotlessi' else 0)-s/2-SB*.8)
        X[ch]=(g,W,l+ex,r+ex)
    wd=v(62,116);hg=v(196,206)
    def alt(ch,base,x,y):  # caron pendamping d l t L: baji miring
        a=X[base];w0=G().poly((x,y),(x+wd,y),(x+wd*.52,y-hg),(x+wd*.04,y-hg));X[ch]=(G().add(a[0]).add(w0),max(a[1],x+wd),a[2],v(22,12))
    alt('ď','d',Wb+v(48,34),ASC);alt('ľ','l',s+v(52,38),ASC);alt('ť','t',X['t'][1]-v(70,70),ASC+v(24,18));alt('Ľ','L',S+v(110,90),CAP)
    a=X['H'];X['Ħ']=(G().add(a[0]).rect(-v(56,44),CAP*.80-T*.42,WH+v(56,44),CAP*.80+T*.42),WH,SB*1.05,SB*1.05)
    a=X['h'];X['ħ']=(G().add(a[0]).rect(-v(56,40),v(610,612),v(190,236)+s*.5,v(610,612)+t*v(.95,.75)),Wn,SB,SB*.92)
    a=X['T'];X['Ŧ']=(G().add(a[0]).rect(WT*.2,CAP*.40-T*.42,WT*.8,CAP*.40+T*.42),WT,a[2],a[3])
    a=X['t'];X['ŧ']=(G().add(a[0]).rect(v(8,4),XH*.52-t*.42,v(276,340),XH*.52+t*.42),a[1],a[2],a[3])
    def eng(base,W,s_,t_,top):
        a=X[base];yj=DSC-o+t_/2;g=G().add(a[0]);p=Path(W-s_/2,top).to(W-s_/2,yj+v(116,120)).vh(W-s_/2-v(96,102),yj,1,.58).to(W-s_-v(80,40),yj);g.stroke(p,s_,t_);return (g,)+a[1:]
    X['ŋ']=eng('n',Wn,s,t,XH*.5);X['Ŋ']=eng('N',WN,S,T,CAP*.5)
    for k_ in [k_ for k_ in X if k_[0]=='_' and len(k_)>1 and k_.startswith('_dn')]:del X[k_]
    X.pop('dotbelow',None)
    X['space']=(G(),0,v(118,112),v(118,112))
    nd=G().rect(0,0,480,CAP);nd.c.append(orient(G().rect(50,50,430,CAP-50).c[0],False));X['.notdef']=(nd,480,50,50)
    # aksen gabungan (lebar nol) dan titik jangkarnya
    CB=dict(grave=0x300,acute=0x301,circumflex=0x302,tilde=0x303,macron=0x304,breve=0x306,dotaccent=0x307,dieresis=0x308,ring=0x30A,hungarumlaut=0x30B,caron=0x30C)
    CL=dict(dotbelow=0x323,commabelow=0x326,cedilla=0x327,ogonek=0x328)
    out=GlyphDict();out.marks={}
    for n_,u_ in {**CB,**CL}.items():
        k_='uni%04X'%u_;X[k_]=(Ac[n_],0,0,0);out.marks[k_]=('OGO' if n_=='ogonek' else 'BOT' if n_ in CL else 'TOP',round(Ac[n_].bbox()[3]-y0+v(56,44)))
    out.base={}
    TX={'r':W_r*.52 if 0 else Wr*.52,'L':S/2+20,'t':v(92,84)+s/2+v(14,22),'g':Wb/2,'l':s/2,'E':WE*.52,'j':s/2,'i':s/2,'J':X['J'][1]-S/2,'G':X['G'][1]*.52,'C':X['C'][1]*.54,'c':X['c'][1]*.53}
    OX={'a':Wa-s*.8,'e':We*.66,'A':WA-S*.8,'E':WE*.72,'I':S*.55,'i':s*.55,'u':Wn-s*.8,'U':WU*.56}
    for b_ in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz':
        W,l=X[b_][1],X[b_][2];c_x=TX.get(b_,W/2);dy=CAP-XH-v(8,18) if b_.isupper() else ASC-XH if b_ in'bdfhkl' else v(30,24)*0+(v(110,96) if b_=='t' else 0)
        an=dict(TOP=(round(l+c_x),round(dy)),BOT=(round(l+c_x),DSC+40 if b_ in'gpqjy' else 0),OGO=(round(l+OX.get(b_,W-(S if b_.isupper() else s)*.8)),0))
        out.base[b_]=an
        if b_=='i':out.base['dotlessi']=an
        if b_=='j':out.base['dotlessj']=an
    for ch,(b_,a_,dx) in comp.items():
        if b_ not in out.base:continue
        an=dict(out.base[b_]);sh=round(X[ch][2]-X[b_][2])
        if a_ in CB:an['TOP']=(an['TOP'][0],an['TOP'][1]+out.marks['uni%04X'%CB[a_]][1])
        elif a_=='commaabove':continue
        out.base[ch]={c:(x+sh,y) for c,(x,y) in an.items()}
    # i tanpa titik untuk aksen bertumpuk; lingkaran titik
    for ch,ac_,nn in (('į','ogonek','iogonek.dotless'),('ị','dotbelow','uni1ECB.dotless')):
        a0=X['dotlessi'];cx_=s*.55 if ac_=='ogonek' else s/2
        X[nn]=(G().add(a0[0]).add(Ac[ac_],cx_,0),)+tuple(X[ch][1:]);sh=round(X[ch][2]-X['i'][2])
        out.base[nn]={c:(x+sh,y) for c,(x,y) in out.base['i'].items()}
    dc=G();rd=v(20,34);Rd=v(200,204)
    for i in range(12):dc.ell(Rd+rd+Rd*np.cos(i*np.pi/6),XH/2+Rd*np.sin(i*np.pi/6),rd,rd)
    X['uni25CC']=(dc,2*(Rd+rd),40,40);out.base['uni25CC']=dict(TOP=(round(40+Rd+rd),0),BOT=(round(40+Rd+rd),0),OGO=(round(40+Rd+rd),0))
    # eszett kapital
    Wz_=v(590,680);yt_=CAP-T/2;ym_=CAP*.56;g=G()
    g.stroke(Path(S/2,0).to(S/2,CAP*.60).vh(Wz_*v(.45,.47),yt_,1,.57).to(Wz_*v(.88,.90),yt_),S,T)
    h=hw(Wz_*.52,CAP-T-ym_+T,S*.86);diag(g,Wz_*v(.44,.42),ym_-T*.5,Wz_*v(.88,.90)-h,CAP-T*.5,h)
    p=Path(Wz_*v(.44,.42),ym_-T/2+T*0).to(Wz_*v(.60,.58),ym_-T/2).hv(Wz_-S/2,(ym_-T-o+T)/2,1).vh(Wz_*.58,-o+T/2).to(Wz_*v(.40,.42),-o+T/2)
    g.stroke(p,S*.97,T);X['ẞ']=(g,Wz_,SB,v(42,28))
    for n,(g,W,l,r) in X.items():out[n]=(G().add(g,l),round(W+l+r))
    return out
