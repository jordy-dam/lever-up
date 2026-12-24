/* 3D-spierkaart: een blijvend canvas dat na elke render() weer in de pagina wordt gehangen.
   Horizontaal slepen draait, verticaal slepen scrolt de pagina, tikken kiest een spiergroep. */
import * as T from "./three.module.min.js";
const REDUCE=matchMedia("(prefers-reduced-motion: reduce)").matches;
const MIX=[0,.34,.5,.67,.84,1];
let R,scene,cam,body,cv,parts=[],opt=null,rot=0,goal=null,raf=0,last=0,ready=null,ro;

async function build(){
  const res=await fetch(new URL("./body.bin",import.meta.url));
  if(!res.ok)throw new Error("body.bin "+res.status);
  const buf=await res.arrayBuffer(),hl=new DataView(buf).getUint32(0,true),off=4+hl;
  const meta=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,hl)));
  cv=document.createElement("canvas");cv.setAttribute("aria-hidden","true");
  R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true});
  R.setPixelRatio(Math.min(devicePixelRatio||1,2));
  scene=new T.Scene();cam=new T.PerspectiveCamera(24,1,10,5000);body=new T.Group();scene.add(body);
  scene.add(new T.HemisphereLight("#eef2ff","#25325a",1.7));
  [["#ffffff",2.1,-160,220,260],["#b9c8ff",.8,260,40,60]].forEach(a=>{const l=new T.DirectionalLight(a[0],a[1]);l.position.set(a[2],a[3],a[4]);scene.add(l);});
  for(const [k,g,mid,o,nv,nt] of meta){
    const q=new Int16Array(buf.slice(off+o,off+o+nv*6)),ix=new Uint16Array(buf.slice(off+o+nv*6,off+o+nv*6+nt*6));
    for(const s of mid?[1]:[1,-1]){
      const p=new Float32Array(q.length);let cx=0,cz=0;
      for(let i=0;i<q.length;i+=3){p[i]=q[i]/80*s;p[i+1]=q[i+1]/80;p[i+2]=q[i+2]/80;cx+=p[i];cz+=p[i+2];}
      const id=ix.slice();if(s<0)for(let i=0;i<id.length;i+=3){const t=id[i];id[i]=id[i+1];id[i+1]=t;}
      const geo=new T.BufferGeometry();geo.setAttribute("position",new T.BufferAttribute(p,3));geo.setIndex(new T.BufferAttribute(id,1));geo.computeVertexNormals();
      const core=k==="_core",m=new T.Mesh(geo,new T.MeshStandardMaterial({color:core?"#111d3a":"#5d6c96",roughness:.65,side:core?T.DoubleSide:T.FrontSide}));
      body.add(m);if(!core)parts.push({m,g,plain:!g,n:new T.Vector3(mid?0:cx/nv*.25,0,cz/nv).normalize()});
    }
  }
  /* polsen, enkels en hals: donker binnenlichaam */
  const dark=new T.MeshStandardMaterial({color:"#111d3a",roughness:1});
  [[0,201,3,15.5,10,15.5],[91.5,11,6.8,6.8,12,3.6],[-91.5,11,6.8,6.8,12,3.6],[30,-201,-5,7.6,12,7.4],[-30,-201,-5,7.6,12,7.4]].forEach(a=>{const c=new T.Mesh(new T.CylinderGeometry(1,1,1,24),dark);c.position.set(a[0],a[1],a[2]);c.scale.set(a[3],a[4],a[5]);body.add(c);});
  let d=null;
  cv.addEventListener("pointerdown",e=>{if(!e.isPrimary)return;d={x:e.clientX,y:e.clientY,r:rot,mv:false};goal=null;cv.setPointerCapture(e.pointerId);});
  cv.addEventListener("pointermove",e=>{if(!d)return;const dx=e.clientX-d.x;if(Math.hypot(dx,e.clientY-d.y)>8)d.mv=true;if(d.mv){rot=d.r+dx*.011;kick();}});
  cv.addEventListener("pointerup",e=>{if(!d)return;const tap=!d.mv;d=null;if(tap)opt.onpick(hit(e));else opt.onview(Math.cos(rot)>=0?"front":"back");});
  cv.addEventListener("pointercancel",()=>{d=null;});
  ro=new ResizeObserver(size);
}
const ray=new T.Raycaster();
function hit(e){
  const b=cv.getBoundingClientRect();
  /* een vinger is breder dan een kleine spier: zoek ook vlak naast het punt */
  for(const [ox,oy] of [[0,0],[7,0],[-7,0],[0,7],[0,-7],[12,0],[-12,0]]){
    ray.setFromCamera(new T.Vector2((e.clientX+ox-b.left)/b.width*2-1,1-(e.clientY+oy-b.top)/b.height*2),cam);
    const h=ray.intersectObjects(parts.map(p=>p.m),false)[0];
    if(h){const g=parts.find(p=>p.m===h.object).g;if(g)return g;}
  }
  return null;
}
function size(){
  const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;
  R.setSize(w,h,false);cam.aspect=w/h;const t=Math.tan(cam.fov*Math.PI/360);
  cam.position.set(0,-14,Math.max(232/t,134/(t*cam.aspect)));cam.lookAt(0,-14,0);cam.updateProjectionMatrix();draw();
}
const kick=()=>{if(!raf){last=performance.now();raf=requestAnimationFrame(tick);}};
const draw=()=>{body.rotation.y=rot;R.render(scene,cam);};
function tick(now){
  raf=0;const dt=Math.min(.1,(now-last)/1000);last=now;
  if(goal!==null){let d=goal-rot;d=Math.atan2(Math.sin(d),Math.cos(d));if(REDUCE||Math.abs(d)<.004){rot=goal;goal=null;}else rot+=d*(1-Math.exp(-dt*9));}
  draw();if(goal!==null)raf=requestAnimationFrame(tick);
}
function paint(){
  const css=getComputedStyle(document.documentElement),acc=new T.Color(css.getPropertyValue("--accent").trim()||"#c6f432"),base=new T.Color("#45537c"),plain=new T.Color("#5b6992"),bg=new T.Color("#1b2a4d"),red=new T.Color(css.getPropertyValue("--hot").trim()||"#d9604f");
  parts.forEach(p=>{
    const l=p.g?opt.level(p.g):0,on=p.g&&p.g===opt.sel,c=(p.plain?plain:base).clone();
    const hot=!!(p.g&&opt.hot&&opt.hot(p.g));
    if(hot)c.copy(red);else if(l)c.lerp(acc,MIX[l]);
    if(on&&!l&&!hot)c.set("#eef2fb");
    if(opt.sel&&!on)c.lerp(bg,.62);
    /* rust nodig: lichte gloed, gedempt zodra een andere spier gekozen is */
    p.m.material.emissive.copy(red);p.m.material.emissiveIntensity=hot&&(!opt.sel||on)?.35:0;
    p.m.material.color.copy(c);p.m.position.copy(p.n).multiplyScalar(on?4:0);
  });
}
export async function mount(el,o){
  opt=o;if(!ready)ready=build();await ready;
  if(!el.isConnected)return;
  opt=o;el.replaceChildren(cv);ro.disconnect();ro.observe(cv);
  if(goal===null&&(Math.cos(rot)>=0)!==(o.view==="front"))rot=o.view==="front"?0:Math.PI;
  paint();size();
}
export function update(o){if(!R||!opt)return;const v=opt.view;Object.assign(opt,o);paint();if(o.view&&o.turn!==false&&(o.view!==v||o.turn))goal=o.view==="front"?0:Math.PI;kick();}
