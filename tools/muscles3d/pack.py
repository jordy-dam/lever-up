"""mesh.json (build.py + limbs.py) -> assets/muscles3d/body.bin: uint32 lengte, JSON-kop, daarna int16-punten en uint16-driehoeken."""
import json,base64,struct,sys,numpy as np
raw=json.load(open('mesh.json'));B=base64.b64decode(raw['d'])
G=dict(trap_v='upper_back',delt_v='front_delt',borst='chest',biceps='biceps',brachialis='biceps',pronator='forearms',brachiorad='forearms',onderarm_b='forearms',
rectus='abs',obliq='obliques',onderbuik='hip_flexors',tfl='hip_flexors',quad='quads',soleus_v='calves',trap='upper_back',delt_a='rear_delt',infra='upper_back',teres='lats',lat='lats',
erector='lower_back',obliq_a='obliques',glut='glutes',glut_o='glutes',tri_lat='triceps',tri_lang='triceps',elleboog='triceps',brachiorad_a='forearms',ecrb='forearms',ecrl='forearms',
ext_dig='forearms',ecu='forearms',fcu='forearms',vastus='quads',bicfem='hamstrings',semi='hamstrings',gastro_l='calves',gastro_m='calves',peroneus='calves',soleus='calves',fdl='calves')
buf=b'';meta=[]
for k,b,m,o,nv,nt in raw['m']:
    v=np.frombuffer(B,'<i2',nv*3,o).reshape(-1,3);t=np.frombuffer(B,'<u2',nt*3,o+nv*6).reshape(-1,3)
    if k=='_core':  # onzichtbaar binnenlichaam: punten samenvoegen op een grover raster
        q=np.round(v/(4.0*80)).astype(int);u,inv=np.unique(q,axis=0,return_inverse=True);inv=inv.ravel()
        c=np.zeros((len(u),3));n=np.bincount(inv);[np.add.at(c[:,i],inv,v[:,i]) for i in range(3)];v=(c/n[:,None]).round().astype('<i2')
        t=inv[t].astype('<u2');t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])];t=np.unique(t,axis=0)
    used=np.unique(t);mp=np.zeros(len(v),int);mp[used]=np.arange(len(used));v=v[used];t=mp[t]
    meta.append([k,G.get(k,''),m,len(buf),len(v),len(t)]);buf+=v.astype('<i2').tobytes()+t.astype('<u2').tobytes()
h=json.dumps(meta,separators=(',',':')).encode();h+=b' '*(-(len(h)+4)%4)
open(sys.argv[1],'wb').write(struct.pack('<I',len(h))+h+buf)
print(sorted(set(G.values())),len(set(G.values())),(len(buf)+len(h))//1024,'KB')
