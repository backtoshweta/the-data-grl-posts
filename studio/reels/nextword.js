export default function(K){
const {THREE,C,ease,easeIO,seg,lerp,ov}=K;
const D=25;
const S=K.stage({bg:0x050a12,bloom:.75,radius:.5,threshold:.22,fov:42,exposure:1.05});
const {scene,camera}=S;
scene.add(new THREE.AmbientLight(0xffffff,.4));
// core: wireframe icosahedron + inner glow
const core=new THREE.Group();scene.add(core);
const ico=new THREE.Mesh(new THREE.IcosahedronGeometry(1.5,2),new THREE.MeshBasicMaterial({color:0x3fb8c9,wireframe:true,transparent:true,opacity:.55}));core.add(ico);
const ico2=new THREE.Mesh(new THREE.IcosahedronGeometry(1.0,1),new THREE.MeshBasicMaterial({color:0xE0A526,wireframe:true,transparent:true,opacity:.6}));core.add(ico2);
const glow=new THREE.Mesh(new THREE.SphereGeometry(.32,32,32),new THREE.MeshBasicMaterial({color:0xffb347}));core.add(glow);
// stream particles converging
const N=1400,pos=new Float32Array(N*3),seed=[];
for(let i=0;i<N;i++){const r=6+Math.random()*10,a=Math.random()*Math.PI*2,b=(Math.random()-.5)*Math.PI;seed.push([r,a,b,Math.random()])}
const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pos,3));
const pts=new THREE.Points(pg,new THREE.PointsMaterial({color:0xE0A526,size:.045,transparent:true,opacity:.6,blending:THREE.AdditiveBlending,depthWrite:false}));scene.add(pts);
const pts2=K.particles(scene,{n:500,spread:[30,40,40],color:0x3fb8c9,size:.04,opacity:.4});
// token chips
function chip(txt,col){
  const cv=document.createElement('canvas');cv.width=512;cv.height=160;const g=cv.getContext('2d');
  g.fillStyle='rgba(8,20,28,0.92)';g.strokeStyle=col;g.lineWidth=6;
  g.beginPath();g.roundRect(6,6,500,148,40);g.fill();g.stroke();
  g.fillStyle='#fff';g.font='bold 66px "IDB"';g.textAlign='center';g.textBaseline='middle';g.fillText(txt,256,84);
  const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;
  const m=new THREE.Mesh(new THREE.PlaneGeometry(1.9,.6),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:0,depthWrite:false}));scene.add(m);return m;
}
const toks=[['hospital','#E0A526',[-1.15,.75,1.2]],['ICU','#3FB8C9',[1.3,.25,1.0]],['clinic','#3FB8C9',[-1.3,-.8,1.3]],['moon','#8a8f98',[1.2,-1.35,.9]]].map(([t,c,p])=>{const m=chip(t,c);m.userData.p=p;return m});
// --- overlay ---
const hook={font:'36px/1.12 IDB',color:'#fff'};
ov.add({t0:.15,t1:3.2,y:170,html:'At its core, a language model doesn\'t look up answers.',anim:'words',style:hook});
ov.add({t0:1.6,t1:3.2,y:268,html:'It guesses the next word.',anim:'words',style:{font:'italic 44px/1.1 Lora',color:C.gold}});
const sent={font:'24px/1.35 Mono',color:'#fff',background:'rgba(5,10,18,.78)',border:'1px solid rgba(63,184,201,.5)',borderRadius:'12px',padding:'14px 18px',boxSizing:'border-box'};
ov.add({t0:3.3,t1:8.5,y:165,html:'The patient was admitted to the ____',anim:'type',dur:1.6,style:sent,sfx:'tick'});
ov.add({t0:4.6,t1:8.5,y:745,html:'Every possible next word gets a score.',anim:'words',style:{font:'24px/1.25 IDB',color:'#fff'}});
// bars
const barsWrap=ov.add({t0:8.5,t1:13.0,y:590,html:'',anim:'rise',style:{background:'rgba(5,10,18,.86)',borderRadius:'14px',padding:'10px 16px',boxSizing:'border-box'}});
const rows=[['hospital',62,C.gold],['ICU',24,C.aqua],['clinic',13,C.aqua],['moon','<1',"#8a8f98"]];
barsWrap.el.innerHTML=rows.map(([n,v,c],i)=>`<div style="display:flex;align-items:center;margin:10px 0;font:18px IDB;color:#fff"><div style="width:96px">${n}</div><div style="flex:1;height:22px;background:rgba(255,255,255,.08);border-radius:11px;overflow:hidden"><div class="bf" data-v="${v==='<1'?1:v}" style="height:100%;width:0;background:${c};border-radius:11px;box-shadow:0 0 14px ${c}"></div></div><div style="width:58px;text-align:right;font:18px Mono">${v}%</div></div>`).join('')+'<div style="font:12px IDM;color:#8fa3a8;margin-top:6px">Illustrative numbers</div>';
const bfs=[...barsWrap.el.querySelectorAll('.bf')];
const sent2=ov.add({t0:8.5,t1:13.0,y:165,html:'The patient was admitted to the <span id="slot" style="color:#E0A526;border-bottom:2px solid #E0A526">____</span>',anim:'rise',style:sent,sfx:false});
ov.add({t0:13.1,t1:17.6,y:165,html:'The patient was admitted to the hospital for chest pain.',anim:'type',dur:2.6,style:sent,sfx:'tick'});
ov.add({t0:13.4,t1:17.6,y:700,html:'Then it does it again.',anim:'words',style:{font:'34px IDB',color:'#fff'}});
ov.add({t0:14.6,t1:17.6,y:752,html:'And again. One word at a time.',anim:'words',style:{font:'italic 30px Lora',color:C.gold}});
ov.add({t0:15.6,t1:17.6,y:810,html:'(Technically "tokens": pieces of words.)',anim:'rise',style:{font:'14px IDM',color:'#8fa3a8'}});
ov.add({t0:17.7,t1:21.6,y:250,w:150,html:'MY TAKE',anim:'rise',style:{font:'12px IDB',letterSpacing:'2px',color:'#fff',background:C.teal,padding:'6px 12px',borderRadius:'20px'}});
ov.add({t0:17.9,t1:21.6,y:300,html:'It picks what\'s likely, not what\'s true.',anim:'words',style:{font:'36px/1.12 IDB',color:'#fff'}});
ov.add({t0:19.0,t1:21.6,y:400,html:'So it can sound sure and still be wrong. In healthcare, check before you trust.',anim:'words',style:{font:'21px/1.4 IDM',color:'#cfe3e7'}});
ov.add({t0:21.7,t1:D,y:300,html:'AI, without the hype.',anim:'words',style:{font:'italic 46px Lora',color:C.gold}});
ov.add({t0:22.2,t1:D,y:380,html:'Follow for the next one: what is a token, really?',anim:'words',style:{font:'22px/1.35 IDM',color:'#fff'}});
const br=K.brand({tag:'AI WITHOUT THE HYPE',tagBg:C.teal,dur:D,barColor:C.gold});
const slotDone={v:false};
return {duration:D,
update(t){
  br(t);
  // camera slow dolly + orbit
  const z=lerp(16,10.5,easeIO(seg(t,0,3.2)))+Math.sin(t*.25)*.4;
  const pull=easeIO(seg(t,17.6,19))*(1-0);
  camera.position.set(Math.sin(t*.18)*1.2,lerp(.2,.6,seg(t,0,25)),z+pull*5);camera.lookAt(0,lerp(0,-.4,seg(t,3,4)),0);
  // particles converge into core during hook, then orbit
  const conv=easeIO(seg(t,0,2.6));const p=pg.attributes.position.array;
  for(let i=0;i<N;i++){const [r,a,b,s]=seed[i];const rr=lerp(r,1.7+s*1.6,conv);const aa=a+t*(.25+s*.35);
    p[i*3]=Math.cos(aa)*Math.cos(b)*rr;p[i*3+1]=Math.sin(b)*rr*.8+Math.sin(t+s*9)*.1;p[i*3+2]=Math.sin(aa)*Math.cos(b)*rr}
  pg.attributes.position.needsUpdate=true;pts2.rotation.y=t*.015;
  // core pulse; extra pulses on tokens
  let pulse=0;for(const tk of [13.4,14.1,14.8,15.5,16.2])pulse+=Math.exp(-Math.pow((t-tk)*7,2));
  const sc=1+.06*Math.sin(t*2)+.25*pulse+.3*Math.exp(-Math.pow((t-10.6)*5,2));core.scale.setScalar(sc*lerp(.3,1,ease(seg(t,.2,2.6))));
  ico.rotation.y=t*.3;ico.rotation.x=t*.12;ico2.rotation.y=-t*.5;ico2.rotation.z=t*.2;
  glow.material.color.setHSL(.1,1,lerp(.5,.65,pulse));
  core.position.y=lerp(0,-.5,seg(t,3,4))-lerp(0,.6,easeIO(seg(t,8.5,9.5)))*(1-seg(t,13,14));
  // token chips emerge 4.8-8.5, then winner flies at 10.6
  toks.forEach((m,i)=>{const k=ease(seg(t,4.9+i*.35,5.7+i*.35));const [x,y,zz]=m.userData.p;
    let a=k;let px=lerp(0,x,k),py=lerp(-.5,y,k),pz=zz+Math.sin(t*1.3+i)*.15;
    if(t>8.5){const f=ease(seg(t,8.6,9.4));py=lerp(y,y+.2,f)}
    if(i>0)a*=1-.75*ease(seg(t,10.2,10.8)); // losers dim
    if(i===0){const w=easeIO(seg(t,10.6,11.6));px=lerp(px,0,w);py=lerp(py,4.8,w);pz=lerp(pz,3,w);a*=1-seg(t,11.3,11.7)}
    a*=1-seg(t,12.6,13);m.position.set(px,py,pz);m.lookAt(camera.position);m.material.opacity=a;m.scale.setScalar(.85*(i===0?1+.15*Math.sin(t*4)*seg(t,9.5,10.6):1))});
  // bars
  bfs.forEach((b,i)=>{b.style.width=(+b.dataset.v*ease(seg(t,9.0+i*.15,10.0+i*.15)))+'%'});
  const slot=document.getElementById('slot');if(slot){slot.textContent=t>=11.5?'hospital':'____'}
  pts.material.opacity=.6*(1-.7*seg(t,17.6,18.6));const dn=easeIO(seg(t,17.4,18.6));core.position.y-=dn*2.6;
},
render(){S.render()}};
}
