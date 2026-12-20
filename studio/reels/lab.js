export default function(K){
const {THREE,C,ease,easeIO,seg,lerp,ov}=K;
const D=29;
const S=K.stage({bg:0xF4EFE6,bloom:0,fov:40,exposure:1.0,fog:[0xF4EFE6,.035]});
const {scene,camera,renderer}=S;renderer.toneMapping=THREE.NoToneMapping;
scene.add(new THREE.HemisphereLight(0xffffff,0xd9cbb5,1.6));
const sun=new THREE.DirectionalLight(0xffffff,1.6);sun.position.set(5,10,6);scene.add(sun);
// floor dots
const fg=new THREE.PlaneGeometry(120,120);const fm=new THREE.MeshStandardMaterial({color:0xEFE8DC,roughness:1});const floor=new THREE.Mesh(fg,fm);floor.rotation.x=-Math.PI/2;floor.position.y=-1.4;scene.add(floor);
const dots=new THREE.GridHelper(120,120,0xd8cdbb,0xe3d9c9);dots.position.y=-1.39;scene.add(dots);
// path
const P=[[0,0,6],[2.2,0,0],[-2.0,0,-6],[2.2,0,-12],[-2.0,0,-18],[2.0,0,-24],[0,0,-30]].map(a=>new THREE.Vector3(...a));
const curve=new THREE.CatmullRomCurve3(P,false,'catmullrom',.3);
const tube=new THREE.Mesh(new THREE.TubeGeometry(curve,300,.05,8,false),new THREE.MeshStandardMaterial({color:0x0F4C5C,roughness:.5,transparent:true,opacity:.35}));scene.add(tube);
const lit=new THREE.Mesh(new THREE.TubeGeometry(curve,300,.045,8,false),new THREE.MeshBasicMaterial({color:0xC65D21}));scene.add(lit);
lit.geometry.setDrawRange(0,0);const litCount=lit.geometry.index.count;
// stations
const glass=(c=0xffffff)=>new THREE.MeshStandardMaterial({color:c,roughness:.15,metalness:0,transparent:true,opacity:.72});
const teal=new THREE.MeshStandardMaterial({color:0x0F4C5C,roughness:.4}),orange=new THREE.MeshStandardMaterial({color:0xC65D21,roughness:.4}),gold=new THREE.MeshStandardMaterial({color:0xE0A526,roughness:.35,emissive:0x5a3c00,emissiveIntensity:.3});
function base(){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.CylinderGeometry(1.05,1.15,.22,48),glass(0xffffff));b.position.y=-1.1;g.add(b);
 const ring=new THREE.Mesh(new THREE.TorusGeometry(1.08,.025,8,64),teal);ring.rotation.x=Math.PI/2;ring.position.y=-.98;g.add(ring);return g}
const st=[];
// 1 tube with barcode
{const g=base();const t=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,1.5,32),glass(0xdff1f4));t.position.y=-.2;g.add(t);
 const cap=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,.28,32),orange);cap.position.y=.66;g.add(cap);
 const blood=new THREE.Mesh(new THREE.CylinderGeometry(.19,.19,.9,32),new THREE.MeshStandardMaterial({color:0x9b2c2c,roughness:.3}));blood.position.y=-.47;g.add(blood);
 for(let i=0;i<9;i++){const bar=new THREE.Mesh(new THREE.BoxGeometry(.012+(i%3)*.012,.42,.01),new THREE.MeshBasicMaterial({color:0x16282E}));bar.position.set(-.12+i*.03,-.1,.225);g.add(bar)}st.push(g)}
// 2 analyzer
{const g=base();const b=new THREE.Mesh(new THREE.BoxGeometry(1.4,1.0,1.0),glass(0xffffff));b.position.y=-.4;g.add(b);
 const sc=new THREE.Mesh(new THREE.PlaneGeometry(.6,.32),new THREE.MeshBasicMaterial({color:0x0F4C5C}));sc.position.set(-.25,-.2,.51);g.add(sc);
 const tr=new THREE.Mesh(new THREE.BoxGeometry(1.0,.08,.4),teal);tr.position.set(0,.14,.15);g.add(tr);
 for(let i=0;i<4;i++){const tb=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,.36,16),i==1?orange:glass(0xdff1f4));tb.position.set(-.36+i*.24,.36,.15);g.add(tb)}g.userData.spin=null;st.push(g)}
// 3 LIS database
{const g=base();for(let i=0;i<3;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.34,48),i==1?glass(0xdff1f4):teal);d.position.y=-.75+i*.42;g.add(d)}
 const chk=new THREE.Mesh(new THREE.TorusGeometry(.22,.05,8,32),gold);chk.position.set(0,.55,0);g.add(chk);g.userData.spin=chk;st.push(g)}
// 4 LOINC code tag
{const g=base();const tag=new THREE.Mesh(new THREE.BoxGeometry(1.5,.72,.08),glass(0xffffff));tag.position.y=-.25;g.add(tag);
 const edge=new THREE.LineSegments(new THREE.EdgesGeometry(tag.geometry),new THREE.LineBasicMaterial({color:0x0F4C5C}));edge.position.copy(tag.position);g.add(edge);
 const hole=new THREE.Mesh(new THREE.TorusGeometry(.07,.025,8,24),orange);hole.position.set(-.6,-.25,.05);g.add(hole);g.userData.spin=null;g.userData.tag=tag;st.push(g)}
// 5 HL7 message envelope/card stack
{const g=base();for(let i=0;i<3;i++){const c=new THREE.Mesh(new THREE.BoxGeometry(1.3,.06,.9),i==2?orange:glass(0xffffff));c.position.y=-.85+i*.14;c.rotation.y=i*.12;g.add(c)}
 const arrow=new THREE.Mesh(new THREE.ConeGeometry(.18,.4,4),teal);arrow.position.set(0,-.15,0);arrow.rotation.z=-Math.PI/2;g.add(arrow);g.userData.spin=arrow;st.push(g)}
// 6 phone / portal
{const g=base();const ph=new THREE.Mesh(new THREE.BoxGeometry(.8,1.5,.08),teal);ph.position.y=-.15;g.add(ph);
 const scr=new THREE.Mesh(new THREE.PlaneGeometry(.68,1.3),new THREE.MeshBasicMaterial({color:0xF7F1E5}));scr.position.set(0,-.15,.045);g.add(scr);
 const r1=new THREE.Mesh(new THREE.PlaneGeometry(.5,.1),new THREE.MeshBasicMaterial({color:0xE0A526}));r1.position.set(0,.2,.05);g.add(r1);
 for(let i=0;i<3;i++){const r=new THREE.Mesh(new THREE.PlaneGeometry(.5,.05),new THREE.MeshBasicMaterial({color:0xc9d6d9}));r.position.set(0,-.05-i*.15,.05);g.add(r)}g.userData.spin=null;st.push(g)}
const T=[.06,.2,.36,.52,.68,.84];
st.forEach((g,i)=>{const p=curve.getPointAt(T[i]);g.position.set(p.x,0,p.z);g.userData.p=p;scene.add(g)});
// packet
const pk=new THREE.Mesh(new THREE.SphereGeometry(.16,32,32),new THREE.MeshBasicMaterial({color:0xE0A526}));scene.add(pk);
const halo=new THREE.Mesh(new THREE.SphereGeometry(.3,32,32),new THREE.MeshBasicMaterial({color:0xE0A526,transparent:true,opacity:.25}));pk.add(halo);
const pl=new THREE.PointLight(0xE0A526,6,4);pk.add(pl);
// ---- overlay ----
const ink='#16282E';
ov.add({t0:.15,t1:3.3,y:165,html:'Your lab result doesn\'t just appear in your app.',anim:'words',style:{font:'36px/1.12 IDB',color:ink}});
ov.add({t0:1.7,t1:3.3,y:295,html:'Here\'s the trip it takes.',anim:'words',style:{font:'italic 40px Lora',color:C.orange}});
const steps=[['01','Barcode','The tube is labeled and tied to your order.'],['02','Analyzer','A machine measures it. Say, glucose: 98 mg/dL.'],['03','LIS','The lab system checks the result and releases it.'],
['04','LOINC code','A standard code so every system agrees which test it is.'],['05','HL7 message','The result travels as a structured message.'],['06','EHR → portal','It lands in your chart, then on your phone.']];
const ST=[3.4,6.4,9.4,12.4,15.4,18.4];
steps.forEach(([n,h,b],i)=>{const t0=ST[i],t1=ST[i]+3;
  ov.add({t0,t1,y:150,html:`<span style="font:14px Mono;color:${C.orange};letter-spacing:2px">STOP ${n} / 06</span>`,anim:'rise',style:{}});
  ov.add({t0:t0+.05,t1,y:176,html:h,anim:'wipe',style:{font:'44px Anton',color:C.teal,letterSpacing:'.5px'}});
  ov.add({t0:t0+.3,t1,y:236,html:b,anim:'words',style:{font:'20px/1.35 IDM',color:ink}});});
const code={font:'16px/1.4 Mono',color:'#F7F1E5',background:C.teal,borderRadius:'10px',padding:'12px 14px',boxSizing:'border-box'};
ov.add({t0:13.2,t1:15.3,y:660,html:'LOINC 2345-7 = Glucose',anim:'type',dur:.9,style:code});
ov.add({t0:16.2,t1:18.3,y:660,html:'OBX|1|NM|2345-7^Glucose^LN||98|mg/dL|70-99|N',anim:'type',dur:1.3,style:{...code,fontSize:'14px'}});
ov.add({t0:16.4,t1:18.3,y:730,html:'One line of an HL7 v2 result message (simplified)',anim:'rise',style:{font:'12px IDM',color:'#5d6b6f'}});
ov.add({t0:21.5,t1:25.6,y:240,w:130,html:'MY TAKE',anim:'rise',style:{font:'12px IDB',letterSpacing:'2px',color:'#fff',background:C.teal,padding:'6px 12px',borderRadius:'20px'}});
ov.add({t0:21.7,t1:25.6,y:290,html:'Every hop is a place data can get dropped or mis-mapped.',anim:'words',style:{font:'32px/1.15 IDB',color:ink}});
ov.add({t0:23.1,t1:25.6,y:420,html:'When a result looks off, trace the path before you trust the number.',anim:'words',style:{font:'italic 24px/1.35 Lora',color:C.orange}});
ov.add({t0:25.7,t1:D,y:250,html:'Healthcare Data, Decoded',anim:'words',style:{font:'italic 42px/1.1 Lora',color:C.teal}});
ov.add({t0:26.2,t1:D,y:360,html:'Save this. Next: what\'s actually inside an HL7 message.',anim:'words',style:{font:'22px/1.35 IDM',color:ink}});
const br=K.brand({tag:'HEALTHCARE DATA, DECODED',tagBg:C.teal,dur:D,barColor:C.orange,handColor:ink});
const tmp=new THREE.Vector3();
return {duration:D,
update(t){
  br(t);
  // packet progress: holds at stations, moves between
  let u;
  if(t<3.4)u=lerp(0,T[0]*.5,ease(seg(t,1.0,3.2)));
  else if(t<21.4){const k=Math.min(5,Math.floor((t-3.4)/3));const lt=(t-3.4)-k*3;
    const from=k==0?T[0]*.5:T[k-1];u=lerp(from,T[k],easeIO(seg(lt,0,1.1)))}
  else u=lerp(T[5],1,easeIO(seg(t,21.4,23)));
  u=Math.min(u,1);curve.getPointAt(u,tmp);pk.position.set(tmp.x,.15+Math.sin(t*4)*.05,tmp.z);
  lit.geometry.setDrawRange(0,Math.floor(litCount*u/3)*3);
  halo.scale.setScalar(1+.2*Math.sin(t*5));
  // stations pop in and react
  st.forEach((g,i)=>{const a=ease(seg(t,ST[i]-1.4,ST[i]-.4));g.scale.setScalar(lerp(.001,1,a)*(1+.06*Math.exp(-Math.pow((t-ST[i]-1.1)*4,2))));g.rotation.y=Math.sin(t*.5+i)*.25+ (i===0? t*.3:0);
    if(g.userData.spin)g.userData.spin.rotation.y=t*2;});
  // camera follows packet
  const end=easeIO(seg(t,21.2,23.5));
  const cpos=new THREE.Vector3(pk.position.x+3.4,lerp(4.2,3.4,seg(t,0,3)),pk.position.z+8.6);
  const wide=new THREE.Vector3(10,20,-4);
  camera.position.lerpVectors(cpos,wide,end);
  const look=new THREE.Vector3(pk.position.x,-.6+lerp(0,1.0,0),pk.position.z).lerp(new THREE.Vector3(0,-1.4,-14),end);
  if(t<2.4){camera.position.z+=lerp(6,0,easeIO(seg(t,0,2.4)));}
  camera.lookAt(look.x,look.y-.0,look.z);
  // lower 3d frame so text sits above: shift view
  camera.setViewOffset(540,960,0,-110,540,960);
},
render(){S.render()}};
}
