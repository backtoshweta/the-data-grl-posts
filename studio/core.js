import * as THREE from 'three';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
export {THREE};
export const W=540,H=960;
export const C={teal:'#0F4C5C',orange:'#C65D21',gold:'#E0A526',off:'#F7F1E5',ink:'#16282E',aqua:'#3FB8C9'};
export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const ease=x=>1-Math.pow(1-clamp(x),3);
export const easeIO=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export const lerp=(a,b,k)=>a+(b-a)*k;
export const seg=(t,a,b)=>clamp((t-a)/(b-a));
export const cues=[];
export function stage({bg=0x05141a,bloom=0.9,radius=0.6,threshold=0.15,fov=40,exposure=1.0,fog=null}={}){
  const renderer=new THREE.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
  renderer.setPixelRatio(1);renderer.setSize(W,H,false);renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=exposure;
  const scene=new THREE.Scene();scene.background=new THREE.Color(bg);if(fog)scene.fog=new THREE.FogExp2(fog[0],fog[1]);
  const camera=new THREE.PerspectiveCamera(fov,W/H,.1,200);
  const composer=new EffectComposer(renderer);composer.addPass(new RenderPass(scene,camera));
  if(bloom>0)composer.addPass(new UnrealBloomPass(new THREE.Vector2(W,H),bloom,radius,threshold));
  composer.addPass(new OutputPass());
  return {renderer,scene,camera,render:()=>composer.render()};
}
// ---------- overlay timeline ----------
class Overlay{
  constructor(){this.root=document.getElementById('ov');this.items=[];this.labels=[]}
  add(s){
    const el=document.createElement('div');el.className='it';
    if(s.anim==='words'){el.innerHTML=s.html.split(/(\s+)/).map(w=>/^\s+$/.test(w)?w:`<span class="w">${w}</span>`).join('')}
    else el.innerHTML=s.html;
    Object.assign(el.style,{left:(s.x??28)+'px',top:s.y+'px',width:(s.w??484)+'px',opacity:0},s.style||{});
    if(s.center)el.style.textAlign='center';
    this.root.appendChild(el);s.el=el;s.words=[...el.querySelectorAll('.w')];
    s.dur=s.dur??.5;s.out=s.out??.3;s.dy=s.dy??24;
    if(s.sfx!==false)cues.push({t:s.t0,type:s.sfx||(s.anim==='words'?'tick':'whoosh')});
    this.items.push(s);return s;
  }
  label(obj,html,style,t0,t1,cam,offset=[0,0,0]){
    const el=document.createElement('div');el.className='lbl';el.innerHTML=html;Object.assign(el.style,style||{});this.root.appendChild(el);
    this.labels.push({obj,el,t0,t1,cam,offset});
  }
  update(t){
    for(const s of this.items){
      const vis=t>=s.t0&&t<=s.t1;const outk=s.t1-t<s.out?clamp((s.t1-t)/s.out):1;
      if(!vis){s.el.style.opacity=0;continue}
      const k=ease((t-s.t0)/s.dur);
      if(s.anim==='words'){
        s.el.style.opacity=outk;
        s.words.forEach((w,i)=>{const kk=ease((t-s.t0-i*(s.stagger??.07))/.4);w.style.opacity=kk;w.style.transform=`translateY(${(1-kk)*18}px)`;w.style.filter=`blur(${(1-kk)*6}px)`});
      }else if(s.anim==='type'){
        const full=s.html;const n=Math.floor(clamp((t-s.t0)/(s.dur))*full.length);s.el.textContent=full.slice(0,n)+((t*2|0)%2&&n<full.length?'▌':'');s.el.style.opacity=outk;
      }else if(s.anim==='scale'){
        s.el.style.opacity=k*outk;s.el.style.transform=`scale(${.85+.15*k})`;s.el.style.transformOrigin=s.origin||'left center';
      }else if(s.anim==='wipe'){
        s.el.style.opacity=outk;s.el.style.clipPath=`inset(0 ${100-100*k}% 0 0)`;
      }else{ // rise
        s.el.style.opacity=k*outk;s.el.style.transform=`translateY(${(1-k)*s.dy}px)`;s.el.style.filter=`blur(${(1-k)*5}px)`;
      }
    }
    const v=new THREE.Vector3();
    for(const L of this.labels){
      const vis=t>=L.t0&&t<=L.t1;if(!vis){L.el.style.opacity=0;continue}
      L.obj.getWorldPosition(v);v.x+=L.offset[0];v.y+=L.offset[1];v.z+=L.offset[2];v.project(L.cam);
      L.el.style.left=((v.x+1)/2*W)+'px';L.el.style.top=((1-v.y)/2*H)+'px';
      L.el.style.opacity=Math.min(ease((t-L.t0)/.4),clamp((L.t1-t)/.3))*(L.obj.userData.alpha??1);
    }
  }
}
export const ov=new Overlay();
export function brand({tag,tagBg=C.orange,tagFg='#fff',dur,barColor=C.orange,handColor='#fff'}){
  const r=document.getElementById('ov');
  const b=document.createElement('div');b.className='bar';b.style.background=barColor;r.appendChild(b);
  const h=document.createElement('div');h.className='hand';h.style.color=handColor;h.textContent='@the_data_grl';r.appendChild(h);
  let tg=null;if(tag){tg=document.createElement('div');tg.className='tag';tg.textContent=tag;tg.style.background=tagBg;tg.style.color=tagFg;r.appendChild(tg)}
  return t=>{b.style.width=(540*t/dur)+'px';if(tg)tg.style.opacity=t<0.2?t/0.2:1}
}
export function particles(scene,{n=600,spread=[14,24,20],color=0xE0A526,size=.05,opacity=.7}={}){
  const g=new THREE.BufferGeometry();const p=new Float32Array(n*3);
  for(let i=0;i<n;i++){p[i*3]=(Math.random()-.5)*spread[0];p[i*3+1]=(Math.random()-.5)*spread[1];p[i*3+2]=-Math.random()*spread[2]+4}
  g.setAttribute('position',new THREE.BufferAttribute(p,3));
  const m=new THREE.PointsMaterial({color,size,transparent:true,opacity,depthWrite:false,blending:THREE.AdditiveBlending});
  const pts=new THREE.Points(g,m);scene.add(pts);return pts;
}
// deterministic random
let _s=7;export const rnd=()=>{_s=(_s*16807)%2147483647;return (_s-1)/2147483646};
