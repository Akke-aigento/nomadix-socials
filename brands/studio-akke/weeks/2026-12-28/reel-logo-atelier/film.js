// Het atelier. De zeshoek uit het logo is een kubus schuin van boven: hij klapt open, de ruit wordt een website.
// Een getal p (0 tot 1) stuurt alles: camera, licht, kleur, bouw.
import * as THREE from '/three.js';
const V=(x,y,z)=>new THREE.Vector3(x,y,z),C=c=>new THREE.Color(c),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t;
const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},veer=(a,b,x)=>{x=cl((x-a)/(b-a));const y=x-1;return x<=0?0:1+2.4*y*y*y+1.4*y*y};
const TEAL='#14B8A6',CYAN='#06B6D4',SKY='#0EA5E9',NAVY='#0B1A2E',WY=48,WZ=-6;
export function maak(canvas,{sites,doel,elke,rust}){
  const R=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
  R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  const S=new THREE.Scene();S.background=C(NAVY);const cam=new THREE.PerspectiveCamera(18,1,1,400);
  const hemi=new THREE.HemisphereLight('#ffffff','#9fb4c4',1.5),zon=new THREE.DirectionalLight('#fff',2.4);S.add(hemi,zon,zon.target);
  zon.castShadow=true;const gsm=Math.min(screen.width,screen.height)<700;zon.shadow.mapSize.setScalar(gsm?1024:2048);Object.assign(zon.shadow.camera,{left:-12,right:12,top:12,bottom:-12,near:1,far:70});zon.shadow.bias=-.0006;zon.shadow.normalBias=.04;zon.shadow.radius=4;zon.target.position.set(0,4,0);
  const mats={},M=c=>mats[c]||(mats[c]=new THREE.MeshLambertMaterial({color:c}));
  const sch=(m,o=S,r=true)=>{m.castShadow=true;m.receiveShadow=r;o.add(m);return m};
  const doos=(o,x,y,z,w,h,d,c)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),c.isMaterial?c:M(c));m.position.set(x,y+h/2,z);return sch(m,o)};
  const cil=(o,x,y,z,a,b,h,c,n=24)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(b,a,h,n),c.isMaterial?c:M(c));m.position.set(x,y+h/2,z);return sch(m,o)};
  const rond=(w,h,r,d)=>{const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:8})};
  const groep=(x=0,y=0,z=0,o=S)=>{const g=new THREE.Group();g.position.set(x,y,z);o.add(g);return g};
  // --- lijnen van het logo
  const cg=new THREE.CylinderGeometry(1,1,1,12),bg=new THREE.SphereGeometry(1,20,14),UP=V(0,1,0),tv=V(0,0,0);
  const lijn=(c)=>{const m=new THREE.Mesh(cg,new THREE.MeshBasicMaterial({color:c}));S.add(m);return m};
  const leg=(m,a,b,r)=>{tv.subVectors(b,a);const l=tv.length();m.visible=l>.01&&r>.002;m.position.addVectors(a,b).multiplyScalar(.5);m.scale.set(r,l,r);m.quaternion.setFromUnitVectors(UP,tv.normalize())};
  const kleur=(x,y)=>C(TEAL).lerp(C(x>0?SKY:CYAN),cl(.5+x*.05-y*.05));
  const rand=[[[-5,10,-5],[5,10,-5]],[[5,10,-5],[5,0,-5]],[[5,0,-5],[5,0,5]],[[5,0,5],[-5,0,5]],[[-5,0,5],[-5,10,5]],[[-5,10,5],[-5,10,-5]]];
  rand.forEach(([a,b],i)=>{const m=lijn(kleur((a[0]+b[0]-a[2]-b[2])/2,(a[1]+b[1])/2-5));leg(m,V(...a),V(...b),.36);const k=new THREE.Mesh(bg,m.material);k.position.set(...a);k.scale.setScalar(i<4?.72:.36);S.add(k)});
  const hoek=lijn(CYAN);
  // binnenste kubus = later de werktafel
  const H=[];for(const x of[-1,1])for(const y of[-1,1])for(const z of[-1,1])H.push([x,y,z]);
  const tafel=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){const d=H[i].reduce((s,v,k)=>s+(v!==H[j][k]),0);if(d===1){const nabij=q=>H[q].every(v=>v===1),ver=q=>H[q].every(v=>v===-1);tafel.push({a:H[i],b:H[j],in:nabij(i)||nabij(j)||ver(i)||ver(j),m:lijn(kleur((H[i][0]+H[j][0])*3,0))})}}
  // --- kamer
  const vloer=groep(),muurA=groep(),muurB=groep();
  doos(vloer,0,-.5,0,10,.5,10,'#F0CFA0');for(let i=-4;i<5;i++)doos(vloer,i*1.11,0,0,.035,.012,10,'#DDB680').castShadow=false;
  const tap=new THREE.Mesh(new THREE.CylinderGeometry(3.7,3.7,.07,6),M('#FFF4E2'));tap.position.set(.4,.05,1.3);sch(tap,vloer);const tap2=new THREE.Mesh(new THREE.CylinderGeometry(3.2,3.2,.08,6),M('#F58CA3'));tap2.position.set(.4,.06,1.3);sch(tap2,vloer);
  const WA='#1AA596',WB='#0F8791';doos(muurA,0,0,-5.2,10.4,10,.4,WA);doos(muurA,0,0,-4.95,10,.45,.1,'#EFFBF8');
  // linkermuur met een echt raam: de zon valt erdoor
  doos(muurB,-5.2,0,0,.4,3.2,10,WB);doos(muurB,-5.2,7.6,0,.4,2.4,10,WB);doos(muurB,-5.2,3.2,-3.6,.4,4.4,2.8,WB);doos(muurB,-5.2,3.2,3.9,.4,4.4,2.2,WB);doos(muurB,-4.95,0,0,.1,.45,10,'#EFFBF8');
  const rw='#EFFBF8';doos(muurB,-5.05,3.1,.3,.6,.2,5.3,rw);doos(muurB,-5.05,7.5,.3,.5,.2,5.3,rw);doos(muurB,-5.05,3.2,-2.25,.5,4.4,.2,rw);doos(muurB,-5.05,3.2,2.85,.5,4.4,.2,rw);doos(muurB,-5.1,3.2,.3,.2,4.4,.14,rw);doos(muurB,-5.1,5.3,.3,.2,.14,5,rw);
  // --- inrichting: alles veert op zijn beurt binnen
  const pop=[],bij=(t,g)=>{pop.push([t,g]);return g};
  const blad=bij(.165,groep(.4,2.62,1.4));doos(blad,0,0,0,6,.2,3.3,'#FFF8EC');
  for(const[x,r,c]of[[-1.3,.25,'#F0476D'],[2.1,-.35,'#FFB648']]){const g=bij(.17,groep(x,0,3.9));g.rotation.y=r;doos(g,0,1.5,0,1.5,.2,1.4,c);doos(g,0,1.7,.65,1.5,1.7,.16,c);for(const a of[-.6,.6])for(const b of[-.55,.55])doos(g,a,0,b,.12,1.5,.12,NAVY)}
  const lap=bij(.18,groep(1.9,2.82,1.5));doos(lap,0,0,0,1.6,.08,1.05,'#C5D3DC');const ls=doos(lap,0,0,-.55,1.6,1.05,.07,NAVY);ls.rotation.x=-.25;
  const lamp=bij(.185,groep(3.9,0,-3.6));cil(lamp,0,0,0,.6,.5,.15,NAVY);cil(lamp,0,0,0,.05,.05,5.4,NAVY,8);cil(lamp,0,5,0,.85,.45,1,'#FFD36B');
  const plant=bij(.19,groep(-3.9,0,-3.8));cil(plant,0,0,0,.5,.68,1.05,'#F0476D');const kruin=groep(0,1,0,plant);for(let i=0;i<9;i++){const g=groep(0,0,0,kruin);g.rotation.set(0,i*2.4,.28+(i%3)*.27);const q=new THREE.Mesh(bg,M(i%2?'#2F9E5B':'#46BE73'));q.scale.set(.1,1.05+(i%3)*.2,.34);q.position.y=1.15;sch(q,g)}
  const kast=bij(.195,groep(-4.6,0,4));doos(kast,0,1.1,0,.7,.14,1.6,'#FFF8EC');doos(kast,0,2.3,0,.7,.14,1.6,'#FFF8EC');for(const z of[-.72,.72])doos(kast,0,0,z,.6,2.4,.1,'#FFF8EC');['#F0476D','#FFB648','#6C5CE7','#1D8FE1'].forEach((c,i)=>doos(kast,0,1.24,-.5+i*.24,.5,.7+(i%2)*.18,.18,c));
  ['#F0476D','#12B5A6','#FF8A3D'].forEach((c,i)=>{cil(kast,0,2.44,-.48+i*.48,.2,.2,.42,'#E7EEF2',16);cil(kast,0,2.86,-.48+i*.48,.18,.18,.03,c,16)});
  // kalender en klok op de linkermuur
  const kc=document.createElement('canvas');kc.width=256;kc.height=300;const kt=new THREE.CanvasTexture(kc);kt.colorSpace=THREE.SRGBColorSpace;
  const kal=bij(.2,groep(-4.93,5.6,-3.7));doos(kal,0,-.95,0,.08,1.9,1.6,'#fff');const kv=new THREE.Mesh(new THREE.PlaneGeometry(1.6,1.9),new THREE.MeshLambertMaterial({map:kt}));kv.position.x=.06;kv.rotation.y=Math.PI/2;kv.receiveShadow=true;kal.add(kv);
  const klok=bij(.2,groep(-4.9,8.8,.3));const ks=new THREE.Mesh(new THREE.CylinderGeometry(.75,.75,.14,40),M('#fff'));ks.rotation.z=Math.PI/2;sch(ks,klok);const wijz=(l,b)=>{const g=groep(.1,0,0,klok);doos(g,0,0,0,.05,l,b,NAVY);return g},w1=wijz(.58,.06),w2=wijz(.38,.09);
  // elke werkdag een koffietas erbij
  const tas=[];for(let i=0;i<9;i++){const g=groep(-2.2+(i%5)*.52,2.82,.35+(i>4?.55:0));cil(g,0,0,0,.15,.18,.32,i%3?'#fff':'#F58CA3',18);const o=new THREE.Mesh(new THREE.TorusGeometry(.1,.03,8,16),M(i%3?'#fff':'#F58CA3'));o.position.set(-.2,.17,0);sch(o,g);tas.push(g)}
  // gesprek: twee tekstballonnen
  const praat=[[-1.5,5.7,1.9,'#fff',1,NAVY],[2,6.9,1.3,'#F0476D',-1,'#fff']].map(([x,y,z,c,k,t],i)=>{const g=groep(x,y,z);g.rotation.y=.62;sch(new THREE.Mesh(rond(2.9,1.6,.4,.22),M(c)),g);const s=new THREE.Shape();s.moveTo(-.35,0);s.lineTo(.35,0);s.lineTo(.3*k,-.6);const p=new THREE.Mesh(new THREE.ExtrudeGeometry(s,{depth:.22,bevelEnabled:false}),M(c));p.position.set(-.6*k,-.75,0);sch(p,g);[2,1.4].forEach((w,j)=>{const q=new THREE.Mesh(rond(w,.18,.09,.06),M(t));q.position.set((w-2)/2,.24-j*.45,.2);g.add(q)});g.userData.t=.18+i*.022;return g});
  // --- de site zelf
  const site=groep(),pm=new THREE.MeshLambertMaterial({color:TEAL}),grijs=C('#C4D1DA'),rol={acc:C('#F0476D'),bleek:C('#FFE1E7'),ink:C(NAVY),kaart:C('#fff'),zacht:C('#B9C6D0')},rm={};
  for(const k in rol)rm[k]=new THREE.MeshLambertMaterial({color:grijs});
  const PW=5.8,PH=3.9,plaat=sch(new THREE.Mesh(rond(PW,PH,.16,.16),pm),site);plaat.position.z=-.16;
  const bl=[];// blok: mesh, plek, plek na omdraaien, moment
  const blok=(m,x,y,t,om=0,z=0)=>{site.add(m);m.traverse(q=>{if(q.isMesh&&!q.userData.vlak){q.castShadow=true;q.receiveShadow=true}});const a=bl.length*2.4;bl.push({m,x,y,t,om,z,van:V(Math.cos(a)*3.4,-5.2+Math.sin(a*1.7),4.5+Math.sin(a)*1.4),rz:Math.sin(a*3)*2.2});return m};
  const B=(w,h,r,k,d=.09)=>new THREE.Mesh(rond(w,h,Math.min(r,h/2-.001),d),rm[k]);
  blok(B(PW-.24,2.52,.1,'bleek',.05),0,.47,.285);
  const lg=B(.3,.3,.03,'acc');lg.rotation.z=Math.PI/4;const lgg=new THREE.Group();lgg.add(lg);blok(lgg,-2.52,1.48,.295,0,.05);
  [.9,1.5,2.1].forEach((x,i)=>blok(B(.42,.09,.04,'ink',.05),x+.2,1.48,.3+i*.006,0,.05));
  const tc=document.createElement('canvas');tc.width=1024;tc.height=330;const tt=new THREE.CanvasTexture(tc);tt.colorSpace=THREE.SRGBColorSpace;tt.anisotropy=8;
  const tm=new THREE.Mesh(new THREE.PlaneGeometry(2.8,.9),new THREE.MeshBasicMaterial({map:tt,transparent:true}));tm.userData.vlak=1;const tg=new THREE.Group();tg.add(tm);blok(tg,-1.27,.72,.33,2.75,.1);
  blok(B(2.3,.1,.05,'zacht',.05),-1.5,.1,.345,2.75,.05);blok(B(1.8,.1,.05,'zacht',.05),-1.75,-.1,.355,2.75,.05);blok(B(1.05,.32,.16,'acc',.12),-2.12,-.48,.37,2.75,.05);
  const foto=new THREE.Group();const fb=B(2.4,1.7,.14,'kaart',.08);foto.add(fb);const zs=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,.08,36),rm.acc);zs.rotation.x=Math.PI/2;zs.position.set(.5,.3,.12);foto.add(zs);
  const heuv=(pts,k,z)=>{const s=new THREE.Shape();s.moveTo(-1.12,-.77);pts.forEach(q=>s.quadraticCurveTo(...q));s.lineTo(1.12,-.77);const m=new THREE.Mesh(new THREE.ExtrudeGeometry(s,{depth:.07,bevelEnabled:false}),rm[k]);m.position.z=z;foto.add(m)};heuv([[-.9,.3,-.4,.1],[.1,-.15,.4,-.3],[.8,-.3,1.12,0]],'zacht',.1);heuv([[-.7,-.5,-.2,-.35],[.4,.1,1.12,-.2]],'ink',.18);blok(foto,1.38,.38,.385,-2.75,.05);
  [-1.88,0,1.88].forEach((x,i)=>{const g=new THREE.Group();g.add(B(1.78,.86,.1,'kaart',.08));const k=B(.4,.4,.1,i===1?'ink':'acc',.08);k.position.set(-.58,.08,.08);const a=B(.8,.1,.05,'ink',.05);a.position.set(.2,.16,.08);const b=B(.62,.08,.04,'zacht',.05);b.position.set(.11,-.06,.08);g.add(k,a,b);blok(g,x,-1.34,.4+i*.012)});
  const teken=n=>{const x=tc.getContext('2d');x.clearRect(0,0,1024,330);x.fillStyle=NAVY;x.textBaseline='middle';const f=s=>x.font=`800 ${s}px Manrope,system-ui,sans-serif`;let r=[n],s=190;f(s);if(x.measureText(n).width>1000&&n.includes(' ')){const w=n.split(' ');let best=1e9;for(let i=1;i<w.length;i++){const q=[w.slice(0,i).join(' '),w.slice(i).join(' ')],b=Math.max(...q.map(v=>x.measureText(v).width));if(b<best){best=b;r=q}}s=158}
    f(s);const b=Math.max(...r.map(v=>x.measureText(v).width));if(b>1000)f(s=Math.floor(s*1000/b));r.forEach((v,i)=>x.fillText(v,6,165+(i-(r.length-1)/2)*s*1.02));tt.needsUpdate=true};
  let kd=-1;const kalender=d=>{if(d===kd)return;kd=d;const x=kc.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,256,300);x.fillStyle='#F0476D';x.fillRect(0,0,256,74);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font='800 40px Manrope,sans-serif';x.fillText('dag',128,40);x.fillStyle=NAVY;x.font='800 190px Manrope,sans-serif';x.fillText(d,128,196);kt.needsUpdate=true};
  // --- de tien echte sites op de punten van de zeshoek
  const PX=6.6,PY=3.9,plek=[[0,2.5],[1,1.5],[1,.5],[1,-.5],[1,-1.5],[0,-2.5],[-1,-1.5],[-1,-.5],[-1,.5],[-1,1.5]],ld=new THREE.TextureLoader();
  const pan=sites.map((s,i)=>{const g=groep(plek[i][0]*PX,WY+plek[i][1]*PY,WZ+.2),w=5.6,h=3.3;const k=new THREE.Mesh(rond(w+.24,h+.24,.2,.16),new THREE.MeshBasicMaterial({color:'#24405F'}));k.position.z=-.2;g.add(k);
    const t=ld.load(s.src,t=>{const r=t.image.width/t.image.height,v=w/h;if(r>v){t.repeat.x=v/r;t.offset.x=(1-v/r)/2}else{t.repeat.y=r/v;t.offset.y=1-r/v}vuil=9});t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t}));g.add(m);return g});
  const ring=plek.map((q,i)=>{const r=plek[(i+1)%plek.length];return{a:V(q[0]*PX,WY+q[1]*PY,WZ-.4),b:V(r[0]*PX,WY+r[1]*PY,WZ-.4),m:lijn(kleur(q[0]*4,q[1]*2)),e:V(0,0,0)}});
  // --- wolken en sterren
  const wolk=[[-13,13,-14,1.5],[12,15,-16,1.9],[-10,24,-20,1.6],[9,9,-20,1.3],[13,29,-14,1.4],[-12,36,-16,1.7]].map(([x,y,z,s],i)=>{const g=groep(x,y,z);const m=new THREE.MeshBasicMaterial({color:'#fff'});[[0,0,1.5],[1.6,-.2,1.1],[-1.6,-.25,1.05],[.7,.7,1.05],[-.7,.55,.95]].forEach(q=>{const b=new THREE.Mesh(bg,m);b.position.set(q[0]*s,q[1]*s,0);b.scale.set(q[2]*s,q[2]*s*.8,q[2]*s*.4);g.add(b)});return{g,m,x}});
  const sp=[];let zd=7;const rn=()=>(zd=zd*16807%2147483647)/2147483647;for(let i=0;i<420;i++)sp.push((rn()-.5)*170,(rn()-.5)*110+15,-50-rn()*40);const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));const ster=new THREE.Points(sg,new THREE.PointsMaterial({color:'#9FE9E4',size:.34,transparent:true,depthWrite:false}));S.add(ster);
  // --- regie: p, azimut, hoogte, kijkpunt, breedte en hoogte die in beeld moet, lens
  const K=[[0,45,35.264,0,5,0,18,18,9],[.09,45,35.264,0,5,0,18,18,9],[.19,35,24,.1,4.3,.4,12.5,11.5,20],[.265,31,20,.2,4.2,.4,12,11,20],[.34,27,17,-.3,4.9,-.8,11.2,10,22],[.44,20,12,0,5.2,-1.6,9.8,8.4,22],[.53,26,14,0,5.2,-1.6,9.8,8.6,22],[.62,30,20,.2,5.5,-1,12,12,24],[.70,16,4,0,26,-3,13,13,28],[.785,0,0,0,WY,WZ,20.2,24.4,30],[.88,-4,-1,0,WY,WZ,20.2,24.4,30],[1,-7,-3,0,WY,WZ,20.2,24.4,30]];
  const LU=[[0,NAVY],[.1,NAVY],[.155,'#0F6F7C'],[.185,'#BDEDE5'],[.45,'#BDEDE5'],[.5,0],[.6,0],[.64,'#FFCFB8'],[.675,'#4A4B86'],[.74,'#12294A'],[.8,NAVY],[1.2,NAVY]].map(a=>[a[0],a[1]?C(a[1]):null]);
  const bleek=C('#FFD9E0'),bleekD=bleek.clone(),lu=C(NAVY),accD=C('#F0476D'),wit=C('#fff');
  let om=0,omD=0,vuil=9,W=1,HH=1,dpr=1,cur=0,mx=0,my=0,px=0,py=0,laatst=0,traag=0,beurt=0;
  const q1=new THREE.Quaternion().setFromEuler(new THREE.Euler(-Math.PI/2,0,0)),q2=new THREE.Quaternion(),qa=new THREE.Quaternion(),e1=new THREE.Euler(),A=V(0,0,0),Bv=V(0,0,0);
  const maat=()=>{W=innerWidth;HH=canvas.clientHeight||innerHeight;R.setPixelRatio(dpr);R.setSize(W,HH,false);vuil=9};
  dpr=Math.min(devicePixelRatio||1,gsm?2:1.75);addEventListener('resize',maat);maat();
  addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&!rust){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5}},{passive:true});
  function stel(p,t,dt){
    // kleur van de bezoeker en indeling
    const k=1-Math.exp(-dt*7);rol.acc.lerp(accD,k);bleek.lerp(bleekD,k);rol.bleek.copy(bleek).lerp(wit,.35);om+=(omD-om)*k;
    const verf=ss(.44,.5,p),nacht=ss(.64,.76,p);for(const n in rm){rm[n].color.copy(grijs).lerp(rol[n],n==='ink'?mix(.45,1,verf):n==='kaart'?mix(.6,1,verf):verf);rm[n].emissive.copy(rm[n].color);rm[n].emissiveIntensity=nacht*.8}
    // werkdagen: per dag trekt de zon een keer over
    const dg=cl((p-.26)/.4)*9,d=Math.min(9,1+Math.floor(dg)),bezig=p>.26&&p<.66,f=bezig?dg%1:.5,boog=Math.sin(Math.PI*f),aan=ss(.12,.2,p);
    kalender(d);zon.position.set(-17*Math.cos(Math.PI*mix(.1,.9,f)),12+11*boog,mix(3,11,boog));zon.color.set('#FFB27A').lerp(wit,Math.min(1,boog*1.4));zon.intensity=mix(.8,2.25,Math.min(1,boog*1.7))*aan*(1-nacht);hemi.intensity=mix(mix(.8,2+.4*boog,aan),.7,nacht);
    w1.rotation.x=-dg*Math.PI*8;w2.rotation.x=-dg*Math.PI*4;
    let i=0;while(i<LU.length-2&&p>LU[i+1][0])i++;lu.copy(LU[i][1]||bleek).lerp(LU[i+1][1]||bleek,ss(LU[i][0],LU[i+1][0],p));if(bezig)lu.multiplyScalar(mix(.93,1,Math.min(1,boog*2)));S.background.copy(lu);
    // kamer
    const g=x=>Math.max(.0001,x),v=veer(.105,.15,p),a=veer(.12,.17,p),b=veer(.13,.18,p);vloer.scale.set(g(v),1,g(v));vloer.visible=v>0;muurA.scale.y=g(a);muurA.visible=a>0;muurB.scale.y=g(b);muurB.visible=b>0;
    leg(hoek,V(-5,0,-5),V(-5,10*cl(a),-5),.2);for(const[t0,o]of pop){const s=veer(t0-.02,t0+.02,p);o.visible=s>0;o.scale.setScalar(g(s))}
    kruin.scale.setScalar(mix(.75,1.35,ss(.26,.64,p)));tas.forEach((o,j)=>{const s=veer(j/9,j/9+.05,cl((p-.26)/.4)+.001);o.visible=s>0&&p>.2;o.scale.setScalar(g(s))});
    praat.forEach(o=>{const s=veer(o.userData.t,o.userData.t+.022,p)*(1-ss(.262,.28,p));o.visible=s>.01;o.scale.setScalar(g(s))});
    // binnenste zeshoek wordt tafel
    const u=ss(.09,.17,p),c=[mix(0,.4,u),mix(5,1.36,u),mix(0,1.4,u)],h=[mix(3.333,2.75,u),mix(3.333,1.3,u),mix(3.333,1.4,u)];
    for(const q of tafel){A.set(c[0]+q.a[0]*h[0],c[1]+q.a[1]*h[1],c[2]+q.a[2]*h[2]);Bv.set(c[0]+q.b[0]*h[0],c[1]+q.b[1]*h[1],c[2]+q.b[2]*h[2]);leg(q.m,A,Bv,q.in?.11*u:mix(.28,.11,u))}
    // ruit -> blad op tafel -> browservenster -> live
    const n1=ss(.1,.17,p),n2=ss(.255,.295,p),n3=ss(.625,.77,p);
    site.position.set(mix(mix(0,-.3,n1),.3,n2),mix(5,3,n1),mix(mix(0,1.3,n1),-2.3,n2));site.position.y=mix(mix(site.position.y,5.5,n2),WY,n3);site.position.y+=Math.sin(Math.PI*n2)*.8;site.position.x*=1-n3;site.position.z=mix(site.position.z,WZ+.35,n3)+Math.sin(Math.PI*n3)*3.4;
    qa.setFromEuler(e1.set(0,Math.sin(Math.PI*n3)*.35,Math.sin(Math.PI*2*n3)*.07));site.quaternion.copy(q1).slerp(q2,n2).premultiply(qa);
    plaat.scale.set(mix(mix(5/PW,.36,n1),1,n2),mix(mix(5/PH,.4,n1),1,n2),1);pm.color.set(CYAN).lerp(wit,ss(.13,.2,p));pm.emissive.copy(pm.color);pm.emissiveIntensity=Math.max(1-ss(.12,.17,p),nacht*.8);
    for(const q of bl){const s=cl((p-q.t)/.045),e=1-Math.pow(1-s,3);q.m.visible=s>0;const x=q.x+q.om*om+(q.om<0?.15*om:0),y=q.y;q.m.position.set(mix(q.van.x,x,e),mix(q.van.y,y,e)+Math.sin(Math.PI*e)*1.2,mix(q.van.z,q.z,e)+(q.om?Math.sin(Math.PI*cl(om))*(q.om<0?1:.4):0));q.m.rotation.z=(1-e)*q.rz;q.m.scale.setScalar(g(Math.min(1,s*3)))}
    // sterrenbeeld van sites
    pan.forEach((o,j)=>{const s=veer(.715+j*.0065,.75+j*.0065,p);o.visible=s>0;o.scale.setScalar(g(s));o.position.z=WZ+.2-(1-cl(s))*7});
    ring.forEach((q,j)=>{const s=ss(.765+j*.007,.785+j*.007,p);q.e.lerpVectors(q.a,q.b,s);leg(q.m,q.a,q.e,.17*(s>0?1:0))});
    const wo=ss(.185,.22,p)*(1-ss(.69,.75,p));wolk.forEach((q,j)=>{q.g.visible=wo>0;q.m.color.copy(lu).lerp(wit,wo*.8);q.g.position.x=q.x+(p-.4)*(j%2?-9:9)});ster.material.opacity=Math.max(1-ss(.11,.15,p),ss(.67,.76,p))*.8;ster.visible=ster.material.opacity>0;
    // camera
    i=0;while(i<K.length-2&&p>K[i+1][0])i++;const x=K[i],y=K[i+1],e=ss(x[0],y[0],p),m=j=>mix(x[j],y[j],e),T=V(m(3),mix(m(4),site.position.y,ss(.63,.67,p)),m(5)),lens=m(8),as=W/HH,st=as<=1,fw=.9,fh=.62;
    const az=(m(1)+px*7)*Math.PI/180,el=(m(2)-py*5)*Math.PI/180,tn=Math.tan(lens*Math.PI/360),D=Math.max((st&&i>8?24.4:m(7))/2/(tn*fh),(st&&i>8?20.2:m(6))/2/(tn*as*fw));
    cam.fov=lens;cam.aspect=as;cam.position.set(T.x+D*Math.sin(az)*Math.cos(el),T.y+D*Math.sin(el),T.z+D*Math.cos(az)*Math.cos(el));cam.near=Math.max(1,D-45);cam.far=D+140;cam.lookAt(T);cam.setViewOffset(W,HH,0,-HH*.07,W,HH);
  }
  function teken1(p,dt=1){cur=p;stel(p,0,dt);R.render(S,cam)}
  function tik(t){requestAnimationFrame(tik);const dt=Math.min(.05,(t-laatst)/1000||.016);const ruw=t-laatst;laatst=t;if(uit||document.hidden)return;const d=doel();if(d>=1.12)return;
    const was=cur;cur+=(Math.min(1.08,d)-cur)*(rust?1:1-Math.exp(-dt*6));px+=(mx-px)*.07;py+=(my-py)*.07;const rust2=Math.abs(cur-was)<1e-5&&Math.abs(mx-px)<.002&&Math.abs(my-py)<.002;elke(cur);
    if(rust2&&vuil<=0)return;vuil=rust2?vuil-1:Math.max(vuil,2);stel(cur,t,dt);R.render(S,cam);
    // oudere toestellen: scherpte zakt vanzelf tot het vlot loopt
    if(!rust2&&ruw<200){traag=mix(traag,ruw,.08);if(++beurt>40&&traag>25&&dpr>.8){dpr=Math.max(.8,dpr*.8);beurt=0;traag=16;maat()}}}
  let uit=false;teken('Jouw zaak');document.fonts?.load('800 100px Manrope').then(()=>{teken(naam);kd=-1;vuil=9});let naam='Jouw zaak';cur=doel();requestAnimationFrame(tik);
  return{zet(o){if(o.naam!==naam){naam=o.naam;teken(naam)}accD.set(o.kleur);bleekD.set(o.kleur).lerp(wit,.72);omD=o.om?1:0;vuil=90},stop(){uit=true},beeld(p,dt=9){uit=true;teken1(p,dt)},info:()=>R.info.render};
}
