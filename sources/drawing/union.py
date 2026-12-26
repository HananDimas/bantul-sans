from geo import *
def ptseg(P,s,k):
    if k=='L':
        d=s[1]-s[0];t=((P-s[0])@d)/(d@d);return t,hypot(*(s[0]+t*d-P))
    ts=np.linspace(0,1,41);q=bez(s,ts);i=np.argmin(((q-P)**2).sum(1));t=ts[i]
    for _ in range(12):
        e=bez(s,t)-P;d=dbez(s,t);t=np.clip(t-(e@d)/max(d@d,1e-9),0,1)
    return float(t),hypot(*(bez(s,t)-P))
N=48;TT=np.linspace(0,1,N+1)
def pl(k,s):return bez(s,TT) if k=='C' else np.array([s[0],s[1]])
def ev(k,s,t):return bez(s,t) if k=='C' else s[0]+t*(s[1]-s[0])
def dv(k,s,t):return dbez(s,t) if k=='C' else s[1]-s[0]
def union(cs):
    segs=[(k,[np.array(q) for q in s]) for c in cs for k,s in c if hypot(*(s[-1]-s[0]))>1e-6]
    segs=[]
    for c in cs:
        c=[(k,[np.array(q) for q in s]) for k,s in c if hypot(*(s[-1]-s[0]))>2e-2]
        for i in range(len(c)):c[i-1][1][-1]=c[i][1][0].copy()
        segs+=c
    F=[pl(k,s) for k,s in segs]
    if not segs:return []
    cuts=[{0.,1.} for _ in segs]
    bb=[(*f.min(0)-.1,*f.max(0)+.1) for f in F]
    for i in range(len(segs)):
        for j in range(i+1,len(segs)):
            a,b=bb[i],bb[j]
            if a[0]>b[2] or b[0]>a[2] or a[1]>b[3] or b[1]>a[3]:continue
            for x,y in((i,j),(j,i)):
                for e in(segs[y][1][0],segs[y][1][-1]):
                    t,d=ptseg(e,segs[x][1],segs[x][0])
                    if d<.02 and 0<t<1:cuts[x].add(float(t))
            p,q=F[i],F[j];r=p[1:]-p[:-1];u=q[1:]-q[:-1]
            D=r[:,None,0]*u[None,:,1]-r[:,None,1]*u[None,:,0]
            w=q[None,:-1]-p[:-1,None]
            with np.errstate(all='ignore'):
                t=(w[...,0]*u[None,:,1]-w[...,1]*u[None,:,0])/D;v=(w[...,0]*r[:,None,1]-w[...,1]*r[:,None,0])/D
            for m,n in zip(*np.where((abs(D)>1e-7)&(t>=-1e-9)&(t<=1+1e-9)&(v>=-1e-9)&(v<=1+1e-9))):
                ta=(m+t[m,n])/len(r);tb=(n+v[m,n])/len(u);(k1,s1),(k2,s2)=segs[i],segs[j]
                for _ in range(8):
                    e=ev(k1,s1,ta)-ev(k2,s2,tb);M=np.stack([dv(k1,s1,ta),-dv(k2,s2,tb)],1)
                    if abs(np.linalg.det(M))<1e-3:break
                    ta,tb=np.clip(A(ta,tb)-np.linalg.solve(M,e),0,1)
                if hypot(*(ev(k1,s1,ta)-ev(k2,s2,tb)))<.05:cuts[i].add(float(ta));cuts[j].add(float(tb))
    E0=np.concatenate([f[:-1] for f in F]);E1=np.concatenate([f[1:] for f in F])
    def wind(P):
        x,y=P;up=(E0[:,1]<=y)&(E1[:,1]>y);dn=(E0[:,1]>y)&(E1[:,1]<=y)
        cr=(E1[:,0]-E0[:,0])*(y-E0[:,1])-(x-E0[:,0])*(E1[:,1]-E0[:,1])
        return int((up&(cr>0)).sum()-(dn&(cr<0)).sum())
    V=[]
    def vid(p):
        for i,q in enumerate(V):
            if hypot(*(p-q))<.12:return i
        V.append(p);return len(V)-1
    keep={}
    for (k,s),c in zip(segs,cuts):
        c=sorted(c)
        for a,b in zip(c,c[1:]):
            pa,pb=ev(k,s,a),ev(k,s,b)
            if vid(pa)==vid(pb):continue
            m=a+(b-a)*.4713;p=ev(k,s,m);d=dv(k,s,m);n=A(d[1],-d[0])/hypot(*d)*.06
            R,L=wind(p+n)!=0,wind(p-n)!=0
            if R==L:continue
            q=sub(s,a,b) if k=='C' else [pa,pb]
            if L:q=q[::-1]
            i,j=vid(q[0]),vid(q[-1]);q[0],q[-1]=V[i],V[j]
            keep.setdefault((i,j,round(p[0]*4),round(p[1]*4)),(k,q,i,j))
    E=list(keep.values());out=[]
    # drop near-duplicates (same ends, close midpoints)
    U=[]
    for e in E:
        if not any(e[2:]==f[2:] and hypot(*(ev(e[0],e[1],.5)-ev(f[0],f[1],.5)))<.5 for f in U):U.append(e)
    E=U
    while E:
        k,q,i,j=E.pop(0);c=[(k,q)];st=i
        while j!=st:
            o=[e for e in E if e[2]==j]
            if not o:raise ValueError('open')
            if len(o)>1:
                d=dv(*c[-1],1.);o.sort(key=lambda e:(lambda f:np.arctan2(d[0]*f[1]-d[1]*f[0],d@f))(dv(e[0],e[1],0.)))
            e=o[0];E=[x for x in E if x is not e];c.append(e[:2]);j=e[3]
        # merge collinear lines
        ch=True
        while ch and len(c)>2:
            ch=False
            for i in range(len(c)):
                a,b=c[i-1],c[i]
                if a[0]==b[0]=='L':
                    d,f=a[1][1]-a[1][0],b[1][1]-b[1][0]
                    sn=abs(d[0]*f[1]-d[1]*f[0])/hypot(*d)/hypot(*f)
                    if d@f>0 and (sn<2e-3 or (sn<.12 and min(hypot(*d),hypot(*f))<16)):
                        c[i]=('L',[a[1][0],b[1][1]]);del c[i-1];ch=True;break
        if abs(area(c))>8:out.append(c)
    return out
