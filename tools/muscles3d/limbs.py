import numpy as np, json, base64
from skimage import measure
A=lambda *a:np.array(a,float)
def cap(P,a,b,ra,rb=None):
    a,b=A(*a),A(*b);rb=ra if rb is None else rb;d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1)
    return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def ell(P,c,r,ax=None):
    q=P-A(*c)
    if ax is not None:q=q@np.array(ax).T
    r=A(*r);k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/r**2,axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def smin(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k/4
smax=lambda a,b,k:-smin(-a,-b,k)
def grid(lo,hi,s):
    ax=[np.arange(l,h+s,s) for l,h in zip(lo,hi)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def mesh(f,lo,s):
    v,t,_,_=measure.marching_cubes(f,0,spacing=(s,)*3);return v+A(*lo),t
def seg2(P,pts):  # distance in first two axes to a polyline
    d=np.full(P.shape[:-1],1e9)
    for a,b in zip(pts,pts[1:]):
        a,b=A(*a),A(*b);e=b-a;q=P[...,:2]-a;t=np.clip((q@e)/(e@e),0,1);d=np.minimum(d,np.linalg.norm(q-t[...,None]*e,axis=-1))
    return d
def frame(n,t):
    n=A(*n);n/=np.linalg.norm(n);t=A(*t);t-=n*(t@n);t/=np.linalg.norm(t);return [np.cross(t,n),t,n]
sig=lambda x:1/(1+np.exp(-x))
# ---------- hand: (u lateral, Y up, z front). palm = +z, back of hand = -z
def hand():
    lo=(80,-47,-3);s=1.0;P=grid(lo,(128,11,19),s);Y,z=P[...,1],P[...,2]
    f=cap(P,(88,10,6.8),(95,10,6.8),5.2);f=smin(f,cap(P,(88.6,3,6.9),(96,3,7.2),5.0),4)
    mcp=[(105.3,-13.5,7.4),(100.4,-15,7),(95.2,-14.5,7),(90,-12.5,7.4)]
    tip=[(113.6,-37,12),(107,-42,11.5),(98.6,-40.5,11.8),(90.3,-35.5,12.5)]
    for i,m in enumerate(mcp):f=smin(f,cap(P,(88.8+(3-i)*2,4,7),m,4.2,3.5),2.2)
    f=smin(f,cap(P,(98,3,9.5),(105.5,-7,10.4),4.4,3.6),2.5)   # duimmuis
    f=smin(f,cap(P,(88.6,2,9.6),(88.8,-10,9.8),3.5,3.2),2.5)  # pinkmuis
    f=smax(f,-ell(P,(96.5,-6.5,15.6),(5,7.5,4)),2)            # handholte
    back=sig((6-z)*2);palm=sig((z-8.5)*2)
    for m in mcp:
        f=smin(f,ell(P,(m[0],m[1]+.6,m[2]-2.3),(2.1,2.6,1.75)),2)          # knokkels
        f-=.38*np.exp(-(seg2(P,[(92+(m[0]-97)*.35,3),(m[0],m[1]+2)])/.75)**2)*back*sig((3-Y)) # strekpezen
    for l in([(86,-10),(94,-9.6),(101.5,-13.5)],[(108,-8.5),(99,-6.6),(89,-3.8)],[(107.5,-8),(100.6,-5.2),(97,0),(96,5)]):
        f+=.7*np.exp(-(seg2(P,l)/.7)**2)*palm
    nails=[]
    R=[2.75,2.85,2.7,2.4]
    def digit(pts,r,dors,nl):
        nonlocal f
        g=None
        for i in range(3 if len(pts)==4 else 2):
            c=cap(P,pts[i],pts[i+1],r*(1-.09*i),r*(1-.09*(i+1)));g=c if g is None else smin(g,c,.6)
        d=A(*dors);d/=np.linalg.norm(d)
        for j,q in enumerate(pts[1:-1]):
            q=A(*q);ax=A(*pts[j+2])-A(*pts[j]);ax/=np.linalg.norm(ax);w=(P-q)@ax;side=(P-q)@d
            g=smin(g,ell(P,q+d*.42,(r*.9,)*3),1.4)                                    # vingerkootje
            g=g+.32*np.exp(-(w/.6)**2)*sig(-side*2)*(np.abs(g)<4)                    # plooi binnenkant
            g=g+.22*(np.exp(-((w-.9)/.45)**2)+np.exp(-((w+.9)/.45)**2))*sig((side-1)*3)*(np.abs(g)<4)
        a,b=A(*pts[-2]),A(*pts[-1]);t=(b-a)/np.linalg.norm(b-a);fr=frame(d,t);rt=r*.76
        c=b-t*rt*.4+fr[2]*rt*.8
        nails.append((c,(rt*.7,rt*1.15,rt*.42),fr));f=smin(f,g,1.0)
    for m,t,r in zip(mcp,tip,R):
        m,t=A(*m),A(*t);p1=m+(t-m)*.48;p1[2]=m[2]+.5;p2=m+(t-m)*.77;p2[2]=m[2]+2.1
        digit([m,p1,p2,t],r,(0,.12,-1),1)
    digit([(100,2,8.6),(110.5,-4.5,10.2),(117,-9.2,11),(122.6,-13.6,11.8)],3.1,(.35,.3,-.9),1)
    f=smax(f,Y-9.3,1.6)
    n=np.full(f.shape,9.)
    for c,r,fr in nails:n=np.minimum(n,ell(P,c,r,fr))
    return mesh(f,lo,s),mesh(n,lo,s)
# ---------- voet: lokaal (l: + = buitenkant, h: hoogte, f: naar voren)
def foot():
    lo=(-19,-1.5,-22);s=1.35;P=grid(lo,(21,35,54),s);l,h,F=P[...,0],P[...,1],P[...,2]
    f=ell(P,(0,37,-1),(9.9,27,10))
    f=smin(f,ell(P,(.3,8,-8.5),(8.6,9.6,10)),4)                        # hiel
    f=smin(f,cap(P,(0,36,-8.2),(.2,13,-14.2),2.9,3.6),2.2)              # achillespees
    for sx in(-1,1):f=smax(f,-ell(P,(sx*7.4,24,-10.5),(2.6,10,3)),3) # kuiltjes naast de pees
    f=smin(f,ell(P,(-7.2,21.5,1),(3.3,5,4.4)),4);f=smin(f,ell(P,(7.4,18.5,-2),(3.3,5.4,4)),4) # enkels
    mt=[(-9,5.6,30),(-3,5.2,32),(2.3,4.8,30.5),(7,4.4,28),(11.2,4,24.5)];r0=[5.2,4.2,4,3.8,3.8]
    st=[(-4,17,6),(-2,18,8),(1,17,7.5),(4,14,5),(6,9,-2)]
    for a,b,r in zip(st,mt,r0):f=smin(f,cap(P,a,b,7 if r!=3.8 else 5,r),3)
    f=smax(f,-ell(P,(-13,-1,11),(8.5,7.5,13)),4)                       # voetboog
    top=sig((h-6)*1.5)
    for a,b in zip(st,mt):f=f-.32*np.exp(-(np.where((F>8),np.abs(l-(a[0]+(b[0]-a[0])*(F-a[2])/(b[2]-a[2]))),9)/1.0)**2)*top*sig(F-10)*sig(b[2]-F)
    tp=[(-8.2,4.2,45.5),(-1.4,3.1,47),(4.3,2.9,43.6),(9.3,2.8,39.4),(13.8,2.6,34)];rt=[4.3,3,2.8,2.65,2.6]
    toes=None;nails=[]
    for i,(m,t,r) in enumerate(zip(mt,tp,rt)):
        m,t=A(*m),A(*t);k=m+(t-m)*.55;k[1]=m[1]+(.6 if i==0 else 1.5)
        g=smin(cap(P,m,k,r*.92,r*.86),cap(P,k,t,r*.86,r*.95),1)
        toes=g if toes is None else smin(toes,g,.35)
        d=(t-k)/np.linalg.norm(t-k);fr=frame((0,1,.55),d);nails.append((t+fr[2]*r*.70+fr[1]*r*.12,(r*.68,r*.72,r*.36),fr))
    f=smin(f,toes,1.6);f=smax(f,-h,1.5);f=smax(f,h-33,1.6)
    n=np.full(f.shape,9.)
    for c,r,fr in nails:n=np.minimum(n,ell(P,c,r,fr))
    out=[]
    a=np.deg2rad(17)
    for v,t in(mesh(f,lo,s),mesh(n,lo,s)):
        L,H,Q=v.T;out.append((np.c_[30+L*np.cos(a)+Q*np.sin(a),-235+H,-4-L*np.sin(a)+Q*np.cos(a)],t))
    return out
hm,hn=hand();fm,fn=foot()
raw=json.load(open('mesh_base.json'));B=base64.b64decode(raw['d']);buf=b'';meta=[]
def add(k,b,m,v,t):
    global buf
    meta.append([k,b,m,len(buf),len(v),len(t)]);buf+=v.astype('<i2').tobytes()+t.astype('<u2').tobytes()
for k,b,m,o,nv,nt in raw['m']:
    if k in('hand','voet'):continue
    v=np.frombuffer(B,'<i2',nv*3,o).reshape(-1,3);t=np.frombuffer(B,'<u2',nt*3,o+nv*6).reshape(-1,3)
    if k=='_core':
        bad=((np.abs(v[:,0])>75*80)&(v[:,1]<13*80))|(v[:,1]<-198*80);t=t[~bad[t].any(1)]
    add(k,b,m,v,t)
for k,(v,t) in(('hand',hm),('hand_n',hn),('voet',fm),('voet_n',fn)):
    v=v*A(-1,1,1);a,b,c=(v[t[:,i]] for i in range(3))
    if np.einsum('ij,ij->i',a,np.cross(b,c)).sum()<0:t=t[:,::-1]
    print(k,len(v),v.min(0).round(),v.max(0).round());add(k,0,0,np.round(v*80),t)
json.dump(dict(m=meta,d=base64.b64encode(buf).decode()),open('mesh.json','w'));print(len(buf)//1024,'KB')
