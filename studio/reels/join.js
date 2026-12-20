export default function(K){
const {THREE,C,ease,easeIO,seg,lerp,ov,rnd}=K;
const D=27;
const S=K.stage({bg:0x04161c,bloom:.8,radius:.55,threshold:.12,fov:38,fog:[0x04161c,.045]});
const {scene,camera}=S;
scene.add(new THREE.AmbientLight(0x9fd8e0,.55));
const key=new THREE.DirectionalLight(0xffe2c0,1.6);key.position.set(4,8,6);scene.add(key);
const rim=new THREE.PointLight(0x3fb8c9,40,30);rim.position.set(-5,2,-3);scene.add(rim);
// floor grid
const grid=new THREE.GridHelper(80,80,0x1f7f8f,0x0d3b45);grid.position.y=-3.2;grid.material.transparent=true;grid.material.opacity=.55;scene.add(grid);
const dust=K.particles(scene,{n:700,spread:[24,16,40],size:.045,opacity:.55});
function cube(color,emi){
  const g=new THREE.BoxGeometry(1.1,.78,.78);
  const m=new THREE.MeshStandardMaterial({color,emissive:emi,emissiveIntensity:.55,roughness:.35,metalness:.2,transparent:true});
  const mesh=new THREE.Mesh(g,m);
  const e=new THREE.LineSegments(new THREE.EdgesGeometry(g),new THREE.LineBasicMaterial({color:0xffffff,transparent:true,opacity:.6}));mesh.add(e);
  scene.add(mesh);return mesh;
}
const P=[],V=[],ys=[1.6,.5,-.6,-1.7];
for(let i=0;i<4;i++){const c=cube(0x1d8fa3,0x0f4c5c);c.userData={x:-1.65,y:ys[i],d:i*.12};P.push(c)}
const vy=[1.95,1.25,.5,-1.7],vowner=[0,0,1,-1];
for(let i=0;i<4;i++){const c=cube(0xd9772f,0x6b2a08);c.scale.set(.82,.82,.82);c.userData={x:1.65,y:vy[i],d:.25+i*.12};V.push(c)}
const ghosts=[2,3].map(i=>{const c=cube(0x4a5a60,0x0a1418);c.scale.set(.82,.82,.82);c.material.opacity=0;c.children[0].material.opacity=0;c.position.set(1.65,ys[i],0);c.userData.alpha=0;return c});
const dup=cube(0x1d8fa3,0x0f4c5c);dup.material.opacity=0;dup.children[0].material.opacity=0;
// beams
function beam(){const m=new THREE.MeshBasicMaterial({color:0xffc35a,transparent:true});const b=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,1,8),m);b.rotation.z=Math.PI/2;scene.add(b);return b}
const pairs=[[0,0],[0,1],[1,2]];const beams=pairs.map(beam);
const gbeams=[0,1].map(beam);
function setBeam(b,a,c,k,op=1){const ax=a.position.x+.55,bx=c.position.x-.45;const L=(bx-ax)*k;b.scale.y=Math.max(.001,L);b.position.set(ax+L/2,lerp(a.position.y,c.position.y,.5*k+0)+0,0);
  // tilt toward target
  const dy=c.position.y-a.position.y;b.rotation.z=Math.PI/2-Math.atan2(dy,bx-ax);b.position.y=a.position.y+dy*k/2;b.material.opacity=op*(k>0?1:0)}
function setA(m,a){m.material.opacity=a;m.children[0].material.opacity=.6*a;m.userData.alpha=a}
// labels
P.forEach((p,i)=>ov.label(p,`Patient ${i+1}`,{color:'#e8fbff',font:'10px IDB'},1.2,19.9,camera,[0,-.55,0]));
const vl=['Visit A · P1','Visit B · P1','Visit C · P2','Visit D · P5'];
V.forEach((v,i)=>ov.label(v,vl[i],{color:'#ffe6cf',font:'10px IDB'},1.4,19.9,camera,[0,-.55,0]));
ghosts.forEach(g=>ov.label(g,'NULL',{color:'#c9d4d6',font:'11px Mono'},10.6,15.0,camera,[0,0,0]));
// text
const big={font:'46px/0.98 Anton',color:'#fff',letterSpacing:'.5px',textTransform:'uppercase'};
ov.add({t0:.15,t1:3.4,y:170,html:'You joined two tables.',anim:'words',style:big});
ov.add({t0:1.55,t1:3.4,y:228,html:'Your row count changed.',anim:'words',style:{...big,color:C.gold}});
const title={font:'44px Anton',color:C.gold,letterSpacing:'1px'},sub={font:'19px/1.3 IDM',color:'#d9f2f5'};
ov.add({t0:3.5,t1:9.0,y:165,html:'INNER JOIN',anim:'wipe',style:title});
ov.add({t0:3.8,t1:9.0,y:222,html:'Keeps only rows that match.',anim:'words',style:sub});
const cnt=(t0,t1,txt)=>ov.add({t0,t1,y:720,x:150,w:240,center:true,html:txt,anim:'scale',origin:'center',style:{font:'30px IDB',color:'#fff',background:'rgba(198,93,33,.92)',borderRadius:'14px',padding:'10px 0'}});
cnt(6.2,9.0,'= 3 rows');
ov.add({t0:9.1,t1:15.0,y:165,html:'LEFT JOIN',anim:'wipe',style:title});
ov.add({t0:9.4,t1:15.0,y:222,html:'Keeps every patient, match or not.',anim:'words',style:sub});
cnt(11.6,15.0,'= 5 rows');
ov.add({t0:15.1,t1:20.0,y:165,html:'WATCH THE FAN-OUT',anim:'wipe',style:title});
ov.add({t0:15.5,t1:20.0,y:222,html:'1 patient + 2 visits = 2 rows.',anim:'words',style:sub});
ov.add({t0:17.0,t1:20.0,y:770,x:40,w:460,center:true,html:'COUNT(DISTINCT patient_id)',anim:'type',dur:1.4,style:{font:'21px Mono',color:C.gold,background:'rgba(4,22,28,.85)',border:'1px solid rgba(224,165,38,.6)',borderRadius:'10px',padding:'12px 0'}});
ov.add({t0:20.1,t1:24.1,y:300,html:'MY TAKE',anim:'rise',w:120,style:{font:'12px IDB',letterSpacing:'2px',color:'#fff',background:C.teal,padding:'6px 12px',borderRadius:'20px'}});
ov.add({t0:20.3,t1:24.1,y:350,html:'In healthcare data, a duplicated patient isn\'t a typo.',anim:'words',style:{font:'30px/1.15 IDB',color:'#fff'}});
ov.add({t0:21.6,t1:24.1,y:470,html:'It\'s a wrong number.',anim:'words',style:{font:'italic 40px Lora',color:C.gold}});
ov.add({t0:24.2,t1:D,y:330,html:'Save this before your next JOIN.',anim:'words',style:{font:'34px/1.1 IDB',color:'#fff'}});
ov.add({t0:24.8,t1:D,y:440,html:'Next: anti-joins, or how to find patients with no follow-up.',anim:'words',style:{font:'19px/1.35 IDM',color:'#bfe7ee'}});
const br=K.brand({tag:'DATA MADE SIMPLE',dur:D});
return {duration:D,
update(t){
  br(t);
  // camera: rush-in, slow orbit, push to P1 in fan-out, pull back at end
  const cz=lerp(22,15.5,easeIO(seg(t,0,2.4)));
  let cx=Math.sin(t*.22)*1.1, cy=lerp(1.4,.6,easeIO(seg(t,0,3))), tz=cz, lx=0, ly=lerp(1.1,0,easeIO(seg(t,2.6,4.0)));
  const f=easeIO(seg(t,15,16.6))*(1-easeIO(seg(t,19.4,20.6)));
  cx=lerp(cx,-.3,f);cy=lerp(cy,1.1,f);tz=lerp(cz,13.8,f);ly=lerp(ly,1.0,f);
  const e=easeIO(seg(t,20,21.5));tz=lerp(tz,19,e);cy=lerp(cy,3,e);
  camera.position.set(cx,cy,tz);camera.lookAt(lx,ly,0);
  dust.rotation.y=t*.02;dust.position.y=Math.sin(t*.3)*.2;
  grid.position.z=(t*.8)%1;
  // cubes fly in
  [...P,...V].forEach((c,i)=>{const k=ease(seg(t,c.userData.d,c.userData.d+1.1));c.position.set(c.userData.x,c.userData.y,lerp(-26,0,k));c.rotation.y=(1-k)*2.4+Math.sin(t*.8+i)*.06;c.rotation.x=Math.sin(t*.6+i)*.04});
  // INNER: dim non matches
  const inner=seg(t,4.6,5.4)*(1-seg(t,9.0,9.6));
  const dimP=[2,3],dimV=[3];
  P.forEach((p,i)=>setA(p,dimP.includes(i)?lerp(1,.12,inner):1));
  V.forEach((v,i)=>setA(v,dimV.includes(i)?lerp(1,.12,Math.max(inner,seg(t,9.2,9.8)*(1-seg(t,20,21)))):1));
  pairs.forEach(([a,b],i)=>setBeam(beams[i],P[a],V[b],ease(seg(t,4.2+i*.3,5.0+i*.3)),1-seg(t,20,20.8)));
  // LEFT: ghosts
  const g=ease(seg(t,10.2,11.0))*(1-seg(t,15,15.6));
  ghosts.forEach((gh,i)=>{setA(gh,g*.7);gh.position.z=lerp(-3,0,g)});
  gbeams.forEach((b,i)=>setBeam(b,P[2+i],ghosts[i],g,.45*g));
  // FAN-OUT: P1 duplicate
  const fo=ease(seg(t,15.6,16.8))*(1-seg(t,20,20.8));
  setA(dup,fo);dup.position.set(-1.65,lerp(1.6,2.3,fo),0);P[0].position.y=lerp(1.6,1.1,fo);
  dup.rotation.y=P[0].rotation.y;
  // my take: everything recedes
  const mt=seg(t,20,21.2);[...P,...V,dup].forEach(c=>{c.position.z-=mt*14;c.material.opacity*=1-.7*mt});
},
render(){S.render()}};
}
