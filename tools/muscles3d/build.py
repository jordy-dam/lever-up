import numpy as np, json, base64
from PIL import Image, ImageDraw
from scipy.ndimage import zoom, gaussian_filter, map_coordinates, distance_transform_edt, binary_closing, binary_fill_holes
from scipy.interpolate import RBFInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import Delaunay
from skimage import measure
g=np.load('g.npy'); S=4
G=zoom(g,S,order=1); H,W=G.shape
sx=(g.shape[1]-1)/(W-1); sy=(g.shape[0]-1)/(H-1)
L=measure.label(G>.62,connectivity=1)
rs=[r for r in measure.regionprops(L) if r.area>192]
CF,CB=158.5,531.5
# id -> pieces on viewer-left half (key, [component ids], side)
F={'nek':[2],'trap_v':[3],'delt_v':[5],'borst':[7],'serratus':[24],'biceps':[17],'brachialis':[21],'pronator':[35],'brachiorad':[32],
'onderarm_b':[40],'hand':[64,70,72],'rectus':[27],'obliq':[28],'onderbuik':[54],'tfl':[52],'quad':[56],'adduct':[58],'knie':[84,86],'tibialis':[92],'soleus_v':[94],'voet':[102]}
B={'trap':[0],'delt_a':[9],'infra':[11],'teres':[13],'lat':[25],'erector':[36],'obliq_a':[42],'glut':[55],'glut_o':[62],
'tri_lat':[19],'tri_lang':[15],'elleboog':[30],'brachiorad_a':[38],'ecrb':[46],'ecrl':[48],'ext_dig':[44],'ecu':[50],'fcu':[60],
'vastus':[66],'bicfem':[80],'semi':[74],'gracilis':[83],'gastro_l':[88],'gastro_m':[90],'peroneus':[96],'soleus':[99],'fdl':[101]}
MID={'nek','rectus','onderbuik'}
# --- domain: half-body in u>=0 (u=distance from midline), y down; res R px/unit
R=4; UW,YH=130,490
def comp_mask(ids,c):   # sample component mask into (u,y) grid, viewer-left => u=c-x
    m=np.isin(L,[rs[i].label for i in ids])
    return m
yy,uu=np.mgrid[0:YH*R,0:UW*R]/R
def samp(arr,x,y): return map_coordinates(arr.astype(float),[y/sy,x/sx],order=1)
def fieldF(ids): return samp(comp_mask(ids,CF)*np.clip(G,0,1),CF-uu,yy)
# front silhouette
allF=[i for v in F.values() for i in v]
sil=fieldF(allF)>.4
pad=20
s2=np.pad(np.concatenate([sil[:,::-1],sil],1),pad)
disk=np.hypot(*np.mgrid[-9:10,-9:10])<=9
s2=binary_closing(s2,disk); s2=binary_fill_holes(s2)[pad:-pad,pad:-pad]
sil2=s2[:,UW*R:]
# keep finger gaps of the original
hand=(yy>258)&(uu>88); sil2[hand]=sil[hand]
f=lambda cx,cy:((CF-(cx+100)/4),(cy+100)/4)
im=Image.fromarray(sil2.astype('uint8')*255);d=ImageDraw.Draw(im)
def line(pts,w): d.line([(p[0]*R,p[1]*R) for p in pts],fill=0,width=w)
line([f(331,372),f(331,420),f(330,480),f(325,560)],6)
d.rectangle([0,256*R,5,YH*R],fill=0)
sil2=np.asarray(im)>0
lab=measure.label(sil2);sil2=lab==np.argmax(np.bincount(lab.ravel())[1:])+1
silcut=sil2.copy(); sil2[8*R:37*R]=sil2[37*R]
# Poisson inflate on 1px-ish grid
q=2; m=sil2[::q,::q]; idx=-np.ones(m.shape,int); idx[m]=np.arange(m.sum()); n=m.sum()
ys,xs=np.nonzero(m); rows=[];cols=[];vals=[]; diag=np.full(n,4.)
for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
    a,b=ys+dy,xs+dx; b=np.where(b<0,0,b)
    ok=(a>=0)&(a<m.shape[0])&(b<m.shape[1]); j=np.full(n,-1); j[ok]=idx[a[ok],b[ok]]
    k=j>=0; rows.append(np.nonzero(k)[0]);cols.append(j[k]);vals.append(-np.ones(k.sum()))
rows.append(np.arange(n));cols.append(np.arange(n));vals.append(diag)
h=q/R
u=spsolve(coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols)))).tocsc(),np.full(n,2*h*h))
P=np.zeros(m.shape);P[m]=u
D=np.sqrt(zoom(P,q,order=1)[:YH*R,:UW*R]); D[~sil2]=0
def tab(y,t): t=np.array(t,float); return np.interp(y,t[:,0],t[:,1])
arm=np.zeros_like(uu); # arm weight: outside a dividing line
div=np.interp(yy,[60,75,100,122,160,240,300],[70,58,52,50,52,58,62]); arm=1/(1+np.exp(-(uu-div)/3)); arm[yy>300]=0
mF=tab(yy,[(30,1),(60,.95),(80,.78),(105,.86),(125,.84),(140,.74),(175,.78),(210,.72),(240,.74),(262,.95),(290,1.12),(325,1.05),(343,1.1),(360,.9),(400,.85),(440,1.0),(452,1.25),(466,2.6),(478,2.6)])
mB=tab(yy,[(30,1),(60,1.0),(85,.82),(110,.86),(140,.76),(185,.62),(205,.72),(235,1.0),(258,1.12),(275,1.1),(310,1.0),(340,.95),(375,1.4),(400,1.2),(435,.95),(460,1.1),(478,1.2)])
cz=tab(yy,[(30,3),(60,-2),(90,-2),(120,0),(180,2),(230,0),(270,0),(340,1),(380,-4),(440,-5),(478,-5)])
aF=tab(yy,[(60,.95),(120,1.0),(150,1.05),(200,1.0),(232,.85),(245,.6),(300,.75)])
aB=tab(yy,[(60,.95),(120,1.1),(150,1.05),(200,.95),(232,.8),(245,.55),(300,.75)])
aC=tab(yy,[(60,-2),(120,-2),(165,-1),(230,6),(290,11)])
mF=mF*(1-arm)+aF*arm; mB=mB*(1-arm)+aB*arm; cz=cz*(1-arm)+aC*arm
sm=lambda a:gaussian_filter(a,6)
mF,mB,cz=sm(mF),sm(mB),sm(cz)
def fld(a,u,y): return map_coordinates(a,[np.asarray(y)*R,np.abs(u)*R],order=1,mode='nearest')
D2=D*D
def z_at(u,y,back):
    e=np.maximum(fld(silE,u,y)/R,1e-3)
    d=np.sqrt(np.maximum(gaussD2(u,y),0)*np.maximum(e-.9,0)/e)+.5
    return fld(cz,u,y)+(-fld(mB,u,y) if back else fld(mF,u,y))*d
gaussD2=lambda u,y: fld(D2,u,y)
def surf(u,y,back,eps=.5):
    z=z_at(u,y,back); sg=-1 if back else 1
    zx=(z_at(u+eps,y,back)-z_at(u-eps,y,back))/(2*eps); zy=(z_at(u,y+eps,back)-z_at(u,y-eps,back))/(2*eps)
    # clamp slopes
    k=np.hypot(zx,zy); c=np.minimum(1,6/np.maximum(k,1e-6)); zx*=c;zy*=c
    nn=np.stack([-zx*sg,-zy*sg,np.full_like(z,sg)],-1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    return z,nn
# --- back -> front warp (landmarks from both silhouettes)
sb=lambda cx,cy:(CB-(cx+1620)/4,(cy+100)/4)
lm=[ # (front crop pt),(back crop pt)
((467,45),(428,50)),((535,32),(505,30)),((466,110),(424,100)),((346,165),(292,188)),
((300,178),(250,197)),((240,225),(170,250)),((221,300),(145,330)),((240,362),(148,368)),
((197,440),(113,470)),((331,362),(250,340)),((328,420),(262,460)),((300,545),(247,505)),
((195,523),(102,558)),((294,575),(204,602)),((150,620),(58,655)),((290,660),(196,660)),((132,812),(43,858)),((206,828),(108,866)),
((336,390),(262,412)),((360,520),(300,540)),((368,590),(330,630)),((364,690),(330,718)),((350,720),(313,790)),
((322,900),(300,862)),((316,1010),(269,1050)),((330,1140),(285,1160)),((355,1225),(303,1300)),
((331,1410),(275,1440)),((352,1310),(295,1350)),((350,1540),(290,1550)),((383,1665),(308,1740)),((452,1660),(395,1737)),
((482,1440),(438,1450)),((470,1345),(420,1330)),((490,1225),(462,1180)),((505,1105),(480,1090)),((527,930),(495,965)),
((535,560),(505,560)),((535,300),(505,300)),((535,760),(505,735)),((535,150),(505,150)),((420,1500),(365,1500)),((410,1270),(368,1290))]
src=np.array([sb(*b) for a,b in lm]); dst=np.array([f(*a) for a,b in lm])
# mirror for symmetry
mir=np.array([-1,1]); warp=RBFInterpolator(np.r_[src,src*mir],np.r_[dst,dst*mir],kernel='thin_plate_spline',smoothing=1.0)
def contour_mask(mask):
    p=np.pad(mask,2).astype(float); p=gaussian_filter(p,1.6)
    cs=[c for c in measure.find_contours(p,.5) if len(c)>25]
    return cs
def resample(c,step):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; k=max(8,int(s[-1]/step)); t=np.linspace(0,s[-1],k,endpoint=False)
    return np.stack([np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])],1)
silE=distance_transform_edt(np.concatenate([np.zeros((sil2.shape[0],0)),sil2],1))
out=[];vis=np.zeros((YH*R,2*UW*R,3),'uint8')
def make(key,mask,back,mid,puff):
    """mask in full u grid: columns u=-UW..UW"""
    x0=UW*R
    e=distance_transform_edt(mask)/R
    maxe=e.max()
    cs=contour_mask(mask); V=[];T=[];off=0
    mk=gaussian_filter(np.pad(mask,2).astype(float),1.6)>.5
    lab=measure.label(mk)
    for l in range(1,lab.max()+1):
        comp=lab==l
        if comp.sum()<.25*np.bincount(lab.ravel())[1:].max() and key not in('hand','knie'): continue
        ed=distance_transform_edt(comp)
        pts=[];ringid=[];loops=[];cnt=0
        for k,(iso,step) in enumerate(((.5,1.3),(1.6,1.4),(3.6,1.6),(7,2.0),(12,2.4))):
            for c in measure.find_contours(ed,iso):
                if len(c)<12: continue
                r=resample(c,step*R); pts.append(r); ringid+= [k]*len(r); loops.append((cnt,cnt+len(r),k)); cnt+=len(r)
        gs=3.2*R; gy,gx=np.mgrid[0:comp.shape[0]:gs*.87,0:comp.shape[1]:gs]; gx[1::2]+=gs/2
        gp=np.stack([gy.ravel(),gx.ravel()],1); ee=map_coordinates(ed,gp.T,order=1,mode='constant'); gp=gp[ee>12+gs*.55]
        pts=np.concatenate(pts+[gp]); ringid=np.array(ringid+[9]*len(gp))
        tri=Delaunay(pts).simplices
        ok=np.ones(len(tri),bool)
        for w in((1/3,1/3,1/3),(.5,.5,0),(0,.5,.5),(.5,0,.5)):
            c=sum(pts[tri[:,i]]*w[i] for i in range(3)); ok&=map_coordinates(ed,c.T,order=1)>(.6 if w[2]==1/3 else .0)
        tri=tri[ok]
        a,b,c=(pts[tri[:,i]] for i in range(3)); ar=(b[:,1]-a[:,1])*(c[:,0]-a[:,0])-(b[:,0]-a[:,0])*(c[:,1]-a[:,1])
        tri=tri[np.abs(ar)>1e-3];ar=ar[np.abs(ar)>1e-3]; tri[ar<0]=tri[ar<0][:,::-1]
        uv=np.stack([(pts[:,1]-2-x0)/R,(pts[:,0]-2)/R],1); ev=map_coordinates(ed,pts.T,order=1)/R
        ev[ringid==0]=0
        z,nn=surf(uv[:,0],uv[:,1],back)
        from scipy.ndimage import gaussian_filter1d as g1
        for a_,b_,k_ in loops:
            if k_<3:
                sg_=[1.8,1.6,1.2][k_]; z[a_:b_]=g1(z[a_:b_],sg_,mode='wrap'); nn[a_:b_]=g1(nn[a_:b_],sg_,axis=0,mode='wrap')
        nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        Rr=min(6.5,max(1.5,maxe)); t=np.clip(ev/Rr,0,1); h=puff*min(1,maxe/6)*np.sqrt(1-(1-t)**2)
        if key=='rectus':
            gr=1-.55*np.exp(-(uv[:,0]/1.3)**2)
            for yy0 in(152,170,189): gr*=1-.45*np.exp(-((uv[:,1]-yy0-abs(uv[:,0])*.06)/1.4)**2)
            h*=gr
        P0=np.c_[uv,z]
        th=np.minimum(4.5,1.2+.3*np.abs(z-fld(cz,uv[:,0],uv[:,1])))*np.sqrt(1-(1-np.clip(ev/3,0,1))**2)
        O=P0+nn*h[:,None]; I=P0-nn*(th+.5)[:,None]
        n=len(pts)
        V.append(np.r_[O,I])
        # boundary edges
        E={}
        for tr in tri:
            for i in range(3):
                k=(tr[i],tr[(i+1)%3]); 
                if (k[1],k[0]) in E: del E[(k[1],k[0])]
                else: E[k]=1
        side=[]
        for (i,j) in E: side+=[[j,i,i+n],[j,i+n,j+n]]
        Tt=np.r_[tri,tri[:,::-1]+n,np.array(side)]
        if back: Tt=Tt[:,::-1]
        T.append(Tt+off); off+=2*n
        sl=(slice(None),slice(None))
    V=np.concatenate(V);T=np.concatenate(T)
    V=V.copy(); V[:,1]=240-V[:,1]   # y up; u: viewer-left positive -> x=-u
    V[:,0]*=-1
    a=V[T[:,0]];b=V[T[:,1]];c=V[T[:,2]]
    if np.einsum('ij,ij->i',a,np.cross(b,c)).sum()<0: T=T[:,::-1]
    out.append(dict(k=key,b=int(back),m=int(mid),V=V,T=T)); return V
Uf=np.arange(-UW*R,UW*R)/R; YY,UU=np.meshgrid(np.arange(YH*R)/R,Uf,indexing='ij')
def front_mask(ids): return samp(comp_mask(ids,CF),CF-UU,YY)>.5
sym=np.concatenate([sil2[:,::-1],sil2],1)
puffs={'borst':4.5,'biceps':4,'quad':4,'glut':5,'delt_v':3.5,'delt_a':3.5,'gastro_l':3.5,'gastro_m':3.5,'nek':1.5,'hand':1.2,'voet':1,'onderbuik':1.2,'rectus':3,'knie':1.5}
for k,ids in F.items():
    M=front_mask(ids)
    if k not in MID: M&=UU>0
    make(k,M,False,k in MID,puffs.get(k,2.4))
    if k in('hand','voet'): make(k,M,True,False,puffs[k])
for k,ids in B.items():
    m=np.zeros((YH*R,2*UW*R),bool)
    M=comp_mask(ids,CB)
    if k=='glut': M=M&(np.arange(W)*sx<CB-1.6)
    for c in measure.find_contours(gaussian_filter(M.astype(float),1.2),.5):
        if len(c)<30: continue
        p=warp(np.stack([CB-c[:,1]*sx,c[:,0]*sy],1))
        im=Image.new('1',(2*UW*R,YH*R));ImageDraw.Draw(im).polygon([((a+UW)*R,b*R) for a,b in p],fill=1); m|=np.asarray(im)
    m&=sym
    if k in('trap','erector','semi'): m&=UU>.9
    make(k,m,True,False,puffs.get(k,2.4))
# core body
def core():
    s=6; Vs=[];Ts=[]
    dd=np.concatenate([D[:,:0:-1],D],1)
    ed=distance_transform_edt(np.concatenate([silcut[:,:0:-1],silcut],1))/R
    step=8; ys=np.arange(0,YH*R,step); xs=np.arange(-UW*R+8,UW*R-8,step)
    A,X=np.meshgrid(ys/R,xs/R,indexing='ij'); in_=map_coordinates(ed,[A.ravel()*R,(X.ravel()*R+UW*R-1)],order=1)>1.2
    in_=in_.reshape(A.shape); id_=-np.ones(A.shape,int); id_[in_]=np.arange(in_.sum()); n=in_.sum()
    u,y=X[in_],A[in_]; e=map_coordinates(ed,[y*R,u*R+UW*R-1],order=1)
    V=[]
    for back in(False,True):
        z,_=surf(u,y,back);c=fld(cz,u,y); V.append(np.c_[-u,240-y,c+(z-c)*np.clip(1-3.2/np.maximum(abs(z-c),3.3),0,1)])
    q=[]
    for i in range(A.shape[0]-1):
        for j in range(A.shape[1]-1):
            a,b,c,d=id_[i,j],id_[i,j+1],id_[i+1,j],id_[i+1,j+1]
            if min(a,b,c,d)>=0: q+=[[a,b,c],[b,d,c]]
    q=np.array(q); out.append(dict(k='_core',b=0,m=1,V=np.r_[V[0],V[1]],T=np.r_[q,q[:,::-1]+n]))
core()
buf=b'';meta=[]
for o in out:
    v=np.round(o['V']*80).astype('<i2');t=o['T'].astype('<u2')
    meta.append([o['k'],o['b'],o['m'],len(buf),len(v),len(t)]); buf+=v.tobytes()+t.tobytes()
json.dump(dict(m=meta,d=base64.b64encode(buf).decode()),open('mesh.json','w'))
print(len(meta),len(buf)//1024,'KB'); 
for o in out: print(o['k'],o['b'],len(o['V']),np.round(o['V'].min(0)),np.round(o['V'].max(0)))
