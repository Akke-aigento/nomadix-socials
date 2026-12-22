const NS={navy:'#00145B',deep:'#0A1033',deep2:'#141B47',coral:'#FD7B5B',soft:'#FFE3DA',cream:'#FFF7F2',green:'#1FA971'};
const mug=(c,s)=>`<path d="M34 -57h9q22 0 22 19t-22 19h-9" fill="none" stroke="${c}" stroke-width="11"/><path d="M-38 -70h76v48q0 22-22 22h-32q-22 0-22-22z" fill="${c}"/><path d="M-38 -46h76v13h-76z" fill="${s}"/><path d="M-38 -70h15v70q-15-2-15-22z" fill="#fff" opacity=".22"/><ellipse cx="0" cy="-70" rx="38" ry="7" fill="#00145B" opacity=".28"/>`;
const vase=(x,y,c)=>`<g transform="translate(${x} ${y})"><path d="M-14 -92h28v18q26 18 26 44 0 30-24 30h-32q-24 0-24-30 0-26 26-44z" fill="${c}"/><path d="M-14 -92h10v20q-24 18-22 44 2 20 10 28-24 0-24-30 0-26 26-44z" fill="#fff" opacity=".2"/></g>`;
const fold=(x,y,cs)=>cs.map((c,i)=>`<rect x="${x-50}" y="${y-24*(i+1)}" width="100" height="22" rx="10" fill="${c}"/><rect x="${x-50}" y="${y-24*(i+1)+14}" width="100" height="8" rx="4" fill="#00145B" opacity=".12"/>`).join('');
const leaf=(x,y,r,l,c)=>`<path transform="translate(${x} ${y}) rotate(${r})" d="M0 0q-${l*.32} -${l*.5} 0 -${l}q${l*.32} ${l*.5} 0 ${l}" fill="${c}"/>`;
const plant=(x,y,s,a,b)=>`<g transform="translate(${x} ${y}) scale(${s})">${leaf(0,-70,-52,120,b)}${leaf(0,-70,48,125,b)}${leaf(0,-70,-24,165,a)}${leaf(0,-70,22,170,a)}${leaf(0,-70,0,150,b)}<path d="M-46 -80h92l-12 80h-68z" fill="#FD7B5B"/><path d="M-50 -88h100v18h-100z" fill="#E9633F"/></g>`;
let aw='';for(let i=0;i<8;i++){const x=20+i*78,c=i%2?'#fff':'#FD7B5B';aw+=`<path d="M${x} 130h78v96a39 34 0 0 1-78 0z" fill="${c}"/><path d="M${x} 214h78v12a39 34 0 0 1-78 0z" fill="#00145B" opacity=".08"/>`}
let slats='';for(let i=0;i<9;i++)slats+=`<rect x="${98+i*56}" y="668" width="48" height="212" fill="#fff"/>`;
let tiles='';const tc=['#FD7B5B','#FFC9B8','#C9D0EE','#FFC9B8','#C9D0EE','#FD7B5B'];tc.forEach((c,i)=>tiles+=`<rect x="${14+(i%3)*44}" y="${14+(i/3|0)*50}" width="38" height="44" rx="8" fill="${c}"/>`);
let cards='';[0,1,2].forEach(i=>{const x=1362+i*140;cards+=`<rect x="${x}" y="322" width="124" height="190" rx="16" fill="#FFF7F2"/><rect x="${x+8}" y="330" width="108" height="104" rx="12" fill="${['#FFE3DA','#DDE2F6','#FFE3DA'][i]}"/><rect x="${x+12}" y="448" width="74" height="10" rx="5" fill="#00145B" opacity=".75"/><rect x="${x+12}" y="468" width="44" height="9" rx="4" fill="#8A93B8"/><rect x="${x+12}" y="486" width="100" height="16" rx="8" fill="${i==0?'#FF6933':'#C9D0EE'}"/>`});
document.getElementById('world').innerHTML=`
<defs>
<linearGradient id="wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9E1"/><stop offset="1" stop-color="#FFF7F2"/></linearGradient>
<linearGradient id="wr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1033"/><stop offset="1" stop-color="#1B2460"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="#FD7B5B" stop-opacity=".55"/><stop offset="1" stop-color="#FD7B5B" stop-opacity="0"/></radialGradient>
<radialGradient id="lamp"><stop offset="0" stop-color="#FFD98A" stop-opacity=".75"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF9075"/><stop offset="1" stop-color="#F96D4B"/></linearGradient>
<pattern id="dt" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="2.4" fill="#fff" opacity=".1"/></pattern>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#00145B" flood-opacity=".22"/></filter>
</defs>
<rect x="-900" y="-1200" width="1860" height="2080" fill="url(#wl)"/><rect x="960" y="-1200" width="1900" height="2080" fill="url(#wr)"/><rect x="960" y="-1200" width="1900" height="2080" fill="url(#dt)"/>
<rect x="-900" y="880" width="1860" height="1600" fill="#FFCFBF"/><rect x="960" y="880" width="1900" height="1600" fill="#00145B"/>
<rect x="-900" y="880" width="1860" height="10" fill="#F7B29D"/><rect x="960" y="880" width="1900" height="10" fill="#2A3690"/>
<!-- winkel -->
<circle cx="330" cy="430" r="260" fill="url(#lamp)"/>
<rect x="60" y="226" width="14" height="660" fill="#00145B"/><rect x="590" y="226" width="14" height="660" fill="#00145B"/>
${aw}<rect x="8" y="112" width="648" height="26" rx="13" fill="#00145B"/>
<path d="M330 240v64" stroke="#00145B" stroke-width="7"/><path d="M270 352q6-52 60-52t60 52z" fill="#00145B"/><ellipse cx="330" cy="354" rx="26" ry="12" fill="#FFD98A"/>
<rect x="90" y="650" width="520" height="230" fill="#F3C4B4"/>${slats}<rect x="70" y="630" width="560" height="34" rx="12" fill="#00145B"/>
<path d="M208 630l22-70h40l22 70z" fill="#3B4687"/>
<g transform="translate(168 446) rotate(-4 80 60)"><rect width="164" height="128" rx="18" fill="#0A1033"/><rect x="7" y="7" width="150" height="114" rx="12" fill="#fff"/><g id="tiles">${tiles}</g><g id="ok"><rect x="7" y="7" width="150" height="114" rx="12" fill="#1FA971"/><path d="M54 66l20 20 38-42" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g></g>
<g id="rec"><path d="M0 0h62v96l-8 -7-8 7-8-7-8 7-8-7-8 7-7-7-7 7z" fill="#fff"/><rect x="10" y="14" width="42" height="6" rx="3" fill="#00145B" opacity=".6"/><rect x="10" y="28" width="30" height="5" rx="2" fill="#8A93B8"/><rect x="10" y="40" width="36" height="5" rx="2" fill="#8A93B8"/><rect x="10" y="58" width="42" height="9" rx="4" fill="#FD7B5B"/></g>
<rect x="500" y="572" width="94" height="58" rx="12" fill="#26307A"/><rect x="512" y="580" width="70" height="7" rx="3" fill="#0A1033"/>
${plant(20,880,1.15,'#2B8F66','#1F7350')}
<!-- webshop -->
<circle cx="1570" cy="420" r="380" fill="url(#gl)"/>
<g filter="url(#sh)"><rect x="1334" y="236" width="456" height="330" rx="26" fill="#fff"/></g><path d="M1334 288v-26a26 26 0 0 1 26-26h404a26 26 0 0 1 26 26v26z" fill="#FD7B5B"/><circle cx="1362" cy="262" r="8" fill="#fff"/><circle cx="1386" cy="262" r="8" fill="#FFC9B8"/><circle cx="1410" cy="262" r="8" fill="#FFC9B8"/><rect x="1440" y="250" width="250" height="24" rx="12" fill="#fff" opacity=".9"/><path d="M1718 252h9l7 20h24l6-14h-32" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="1737" cy="280" r="4" fill="#fff"/><circle cx="1755" cy="280" r="4" fill="#fff"/>
${cards}<g transform="translate(1412 424) scale(.78)">${mug('#FD7B5B','#fff')}</g>${vase(1564,430,'#00145B')}${fold(1704,424,['#FD7B5B','#fff','#00145B'])}
<g id="cur"><path d="M0 0l0 52 14-12 10 24 13-6-10-23 19-2z" fill="#fff" stroke="#00145B" stroke-width="5" stroke-linejoin="round"/></g>
<g id="toast"><rect x="-96" y="-38" width="192" height="76" rx="38" fill="#1FA971"/><path d="M-22 0l16 16 30-32" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>
<ellipse cx="1560" cy="884" rx="150" ry="13" fill="#0A1033" opacity=".5"/>
<path id="boxback" d="M1454 748h212v24h-212z" fill="#A9603F"/>
<g id="mugB"></g>
<rect x="1450" y="760" width="220" height="122" rx="6" fill="#E9A77F"/><rect x="1540" y="760" width="40" height="122" fill="#FD7B5B"/><rect x="1450" y="760" width="220" height="12" fill="#00145B" opacity=".12"/>
<path id="fl" fill="#F2B892"/><path id="fr" fill="#F2B892"/>
<g transform="translate(1850 880)">${plant(0,0,1.05,'#3E5BD6','#2C43A8')}</g>
<!-- rek -->
<ellipse cx="960" cy="886" rx="330" ry="14" fill="#00145B" opacity=".25"/>
<rect x="690" y="270" width="270" height="604" fill="#FFC4B2"/><rect x="960" y="270" width="270" height="604" fill="#2A3690"/>
${vase(748,580,'#00145B')}${fold(850,580,['#fff','#FD7B5B','#fff','#00145B'])}${fold(1075,580,['#FD7B5B','#fff','#FD7B5B'])}${vase(1172,580,'#FD7B5B')}
${fold(752,730,['#00145B','#fff','#FD7B5B'])}${fold(1170,730,['#fff','#C9D0EE'])}${vase(1170,682,'#FFC9B8')}
<g transform="translate(748 874)">${plant(0,0,.62,'#2B8F66','#1F7350')}</g>${vase(1175,874,'#fff')}
${[440,590,740].map(y=>`<rect x="690" y="${y-10}" width="540" height="18" fill="#fff"/><rect x="690" y="${y+8}" width="540" height="9" fill="#00145B" opacity=".14"/>`).join('')}
<path d="M690 884V262h540v622" fill="none" stroke="#fff" stroke-width="22" stroke-linejoin="round"/>
<path d="M679 251h562v22h-562z" fill="#fff"/>
<g id="mugC"></g>
<!-- tasje -->
<ellipse id="shad" cx="960" cy="892" rx="120" ry="13" fill="#00145B" opacity=".35"/>
<g id="bag"></g>
<g id="mugA"></g><g id="mugBf"></g><g id="hands"></g>`;
const $=i=>document.getElementById(i);
$('mugA').innerHTML=mug('#FD7B5B','#fff');$('mugB').innerHTML=$('mugBf').innerHTML=mug('#fff','#FD7B5B');$('mugC').innerHTML=mug('#FD7B5B','#fff');
// tasje: vorm nagetrokken van het logo, met armen, benen en ogen
function bagSVG({x=960,y=890,s=.44,sq=1,rot=0,hl,hr,blink=0,look=[0,0],happy=0,tail=0,step=0}){
 const sx=1/Math.sqrt(sq), W=(px,py)=>{let a=(px-520)*s*sx,b=(py-1090)*s*sq,r=rot*Math.PI/180;return [x+a*Math.cos(r)-b*Math.sin(r),y+a*Math.sin(r)+b*Math.cos(r)]};
 const L=W(300,560),R=W(768,600);
 const arm=(p,h,d)=>{const mx=(p[0]+h[0])/2,my=(p[1]+h[1])/2,len=Math.hypot(h[0]-p[0],h[1]-p[1]);const b=Math.max(12,70-len*.18);
  return `<path d="M${p[0]} ${p[1]}Q${mx+d*b*.35} ${my+b} ${h[0]} ${h[1]}" fill="none" stroke="#00145B" stroke-width="17" stroke-linecap="round"/><circle cx="${h[0]}" cy="${h[1]}" r="15" fill="#fff" stroke="#00145B" stroke-width="7"/>`};
 const eye=ex=>happy>.5?`<path d="M${ex-17} 640q17-26 34 0" fill="none" stroke="#00145B" stroke-width="13" stroke-linecap="round"/>`:`<ellipse cx="${ex+look[0]*10}" cy="${632+look[1]*8}" rx="13" ry="${17*(1-blink*.88)}" fill="#00145B"/>`;
 const m=happy>.5?`<path d="M462 676q53 12 106 0q-4 66-53 66t-53-66z" fill="#FD7B5B"/>`:`<path d="M468 690q47 44 94 0" fill="none" stroke="#FD7B5B" stroke-width="30" stroke-linecap="round"/>`;
 $('bag').innerHTML=`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s*sx} ${s*sq}) translate(-520 -1090)">
 <path d="M430 860V${1066-step*40}h-34M600 860V${1066+step*0}h34" fill="none" stroke="#00145B" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="rotate(${tail} 600 860)"><path d="M650 800Q700 872 768 869Q818 872 818 920Q814 980 740 977Q640 968 560 880Z" fill="#F96D4B"/></g>
 <path d="M375 293L757 354Q800 362 793 405L743 690Q728 780 675 840Q640 885 575 893Q540 900 505 898C370 893 268 790 273 660L327 335Q335 290 375 293Z" fill="url(#bg)"/>
 <path d="M375 293L402 297Q372 300 366 340L312 662C308 770 380 860 470 895C350 878 268 785 273 660L327 335Q335 290 375 293Z" fill="#fff" opacity=".2"/>
 <ellipse cx="438" cy="377" rx="40" ry="38" fill="#fff"/><ellipse cx="674" cy="411" rx="40" ry="38" fill="#fff"/>
 <path d="M438 362C450 235 480 150 580 150C680 152 702 250 675 396" fill="none" stroke="#00145B" stroke-width="42" stroke-linecap="round"/>
 <circle cx="515" cy="667" r="126" fill="#fff"/>${eye(470)}${eye(560)}${m}
 <circle cx="425" cy="690" r="17" fill="#FFC9B8"/><circle cx="605" cy="690" r="17" fill="#FFC9B8"/></g>`;
 $('hands').innerHTML=arm(L,hl||W(215,760),-1)+arm(R,hr||W(850,790),1);
 return {W};
}
const put=(id,x,y,r=0,s=1,o=1)=>{const e=$(id);e.setAttribute('transform',`translate(${x} ${y}) rotate(${r}) scale(${s})`);e.setAttribute('opacity',o)};
function flaps(a){ // 0 dicht, 1 open
 const k=a*200-0;const p=(x,d)=>{const r=(180-a*230)*Math.PI/180*d;const l=106;const ang=d>0?(a*230-0)*Math.PI/180:(a*230)*Math.PI/180;const ex=x+d*l*Math.cos(ang),ey=760-l*Math.sin(ang)*.75;return `M${x} 760L${ex} ${ey}l0 12L${x} 772z`};
 $('fl').setAttribute('d',p(1450,1));$('fr').setAttribute('d',p(1670,-1));
}
