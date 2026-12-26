import numpy as np
from math import hypot
A=lambda *p:np.array(p,float)
def bez(s,t):
    t=np.asarray(t,float)[...,None];u=1-t
    return u**3*s[0]+3*u*u*t*s[1]+3*u*t*t*s[2]+t**3*s[3]
def dbez(s,t):
    t=np.asarray(t,float)[...,None];u=1-t
    return 3*u*u*(s[1]-s[0])+6*u*t*(s[2]-s[1])+3*t*t*(s[3]-s[2])
def fit(P,t0,t1):
    p0,p3=P[0],P[-1]
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=d[-1]
    if L<1e-6:return [p0,p0,p3,p3]
    u=d/L;a=b=L/3
    for _ in range(8):
        B0=(1-u)**3;B1=3*u*(1-u)**2;B2=3*u*u*(1-u);B3=u**3
        R=P-np.outer(B0+B1,p0)-np.outer(B2+B3,p3)
        X=np.outer(B1,t0);Y=np.outer(B2,-t1)
        M=A((X*X).sum(),(X*Y).sum(),(X*Y).sum(),(Y*Y).sum()).reshape(2,2)
        v=A((X*R).sum(),(Y*R).sum())
        a,b=(np.linalg.solve(M+np.eye(2)*1e-6,v))
        a=min(max(a,.05*L),1.2*L);b=min(max(b,.05*L),1.2*L)
        s=[p0,p0+a*t0,p3-b*t1,p3]
        q=bez(s,u);dq=dbez(s,u)
        u=np.clip(u-((q-P)*dq).sum(1)/np.maximum((dq*dq).sum(1),1e-9),0,1);u[0]=0;u[-1]=1
    return s
class Path:
    """centre line: list of cubic segs + width multiplier per node"""
    def __init__(s,x,y,m=1):s.p=A(x,y);s.segs=[];s.m=[m]
    def to(s,x,y,m=1):
        q=A(x,y);s.segs.append(('L',[s.p,s.p+(q-s.p)/3,s.p+(q-s.p)*2/3,q]));s.p=q;s.m.append(m);return s
    def hv(s,x,y,m=1,k=.565,k2=None):   # leaves horizontal, arrives vertical
        k2=k2 or k;q=A(x,y);p=s.p
        s.segs.append(('C',[p,A(p[0]+(x-p[0])*k,p[1]),A(x,y-(y-p[1])*k2),q]));s.p=q;s.m.append(m);return s
    def vh(s,x,y,m=1,k=.565,k2=None):
        k2=k2 or k;q=A(x,y);p=s.p
        s.segs.append(('C',[p,A(p[0],p[1]+(y-p[1])*k),A(x-(x-p[0])*k2,y),q]));s.p=q;s.m.append(m);return s
    def c(s,a,b,c,d,x,y,m=1):
        q=A(x,y);s.segs.append(('C',[s.p,A(a,b),A(c,d),q]));s.p=q;s.m.append(m);return s
def sub(s,a,b):
    p0,p1=bez(s,[a,b]);d0,d1=dbez(s,[a,b])*(b-a)/3
    return [p0,p0+d0,p1-d1,p1]
def trim(path,a=0,b=1):
    if a>0:
        k,s=path.segs[0];path.segs[0]=(k,sub(s,a,1))
    if b<1:
        k,s=path.segs[-1];path.segs[-1]=(k,sub(s,0,b))
    return path
def offs(seg,m0,m1,t,side,a,b):
    t=np.asarray(t,float);c=bez(seg,t);d=dbez(seg,np.clip(t,1e-4,1-1e-4))
    n=np.stack([d[:,1],-d[:,0]],1)*side;n/=np.hypot(*n.T)[:,None]
    e=n*A(a*a,b*b);e/=np.hypot(n[:,0]*a,n[:,1]*b)[:,None]
    m=m0+(m1-m0)*(t*t*(3-2*t))
    return c+e*m[:,None]
def side(path,sd,S,T,parts=2):
    out=[]
    for i,(k,s) in enumerate(path.segs):
        m0,m1=path.m[i],path.m[i+1]
        if k=='L' and m0==m1:
            q=offs(s,m0,m1,[0,1],sd,S/2,T/2);out.append(('L',[q[0],q[1]]));continue
        for j in range(parts):
            ta,tb=j/parts,(j+1)/parts
            P=offs(s,m0,m1,np.linspace(ta,tb,25),sd,S/2,T/2);h=1e-3
            t0=offs(s,m0,m1,[ta,ta+h],sd,S/2,T/2);t1=offs(s,m0,m1,[tb-h,tb],sd,S/2,T/2)
            t0=t0[1]-t0[0];t1=t1[1]-t1[0]
            out.append(('C',fit(P,t0/hypot(*t0),t1/hypot(*t1))))
    return out
def rev(c):return [(k,s[::-1]) for k,s in c[::-1]]
def area(c):
    pts=np.concatenate([bez(s,np.linspace(0,1,9)[:-1]) if k=='C' else A(*s[0]).reshape(1,2) for k,s in c])
    x,y=pts.T;return .5*(x*np.roll(y,-1)-np.roll(x,-1)*y).sum()
def orient(c,cw=True):return c if (area(c)<0)==cw else rev(c)
def join(c):
    o=[]
    for i,(k,s) in enumerate(c):
        o.append((k,s));n=c[(i+1)%len(c)][1][0]
        d=hypot(*(n-s[-1]))
        if d<=3:c[(i+1)%len(c)][1][0]=s[-1].copy()
        else:o.append(('L',[s[-1],n]))
    return o
class G:
    def __init__(g):g.c=[]
    def poly(g,*p):
        p=[A(*q) for q in p];g.c.append(orient([('L',[p[i],p[(i+1)%len(p)]]) for i in range(len(p))]));return g
    def rect(g,x0,y0,x1,y1):return g.poly((x0,y0),(x0,y1),(x1,y1),(x1,y0))
    def stroke(g,path,S,T):
        a=side(path,1,S,T);b=side(path,-1,S,T)
        g.c.append(orient(join(a+rev(b))));return g
    def ring(g,path,S,T):
        a=side(path,1,S,T);b=side(path,-1,S,T)
        if abs(area(a))<abs(area(b)):a,b=b,a
        g.c+= [orient(a),orient(b,False)];return g
    def ell(g,cx,cy,rx,ry,k=.5523,hole=False):
        p=ringpath(cx,cy,rx,ry,k);g.c.append(orient(p.segs,not hole));return g
    def add(g,o,dx=0,dy=0,sx=1,sy=1):
        for c in o.c:
            n=[(k,[A(q[0]*sx+dx,q[1]*sy+dy) for q in s]) for k,s in c]
            g.c.append(rev(n) if sx*sy<0 else n)
        return g
    def bbox(g):
        P=np.concatenate([bez(s,np.linspace(0,1,33)) if k=='C' else np.array(s) for c in g.c for k,s in c])
        return *P.min(0),*P.max(0)
def ringpath(cx,cy,rx,ry,k=.565,m=(1,1,1,1)):
    """m: left,top,right,bottom"""
    l,t,r,b=m
    return Path(cx-rx,cy,l).vh(cx,cy+ry,t,k).hv(cx+rx,cy,r,k).vh(cx,cy-ry,b,k).hv(cx-rx,cy,l,k)
