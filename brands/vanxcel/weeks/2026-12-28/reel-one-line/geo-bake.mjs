import {createRequire} from 'module';import fs from 'fs';import * as t from 'topojson-client';import {geoConicConformal,geoPath,geoGraticule} from 'd3-geo';
const q=createRequire(import.meta.url);const w=q('world-atlas/countries-50m.json');
const V={Belgium:1,Germany:1,Austria:2,Slovenia:3,Croatia:3,'Bosnia and Herz.':4,Montenegro:5,Albania:6,Greece:8,Turkey:13,Georgia:22,Azerbaijan:43,Kazakhstan:55,Kyrgyzstan:80,Tajikistan:90,Uzbekistan:95,Bulgaria:123};
const p=geoConicConformal().parallels([38,50]).rotate([-42,0]).center([0,45]).scale(6371).translate([0,0]).clipExtent([[-6000,-6200],[6000,6200]]);
const path=geoPath(p).digits(1);const g=w.objects.countries.geometries;
const land=path(t.merge(w,g));const seaN='';
const C=g.filter(x=>V[x.properties.name]).map(x=>{const f=t.feature(w,x);return{n:x.properties.name.replace('Bosnia and Herz.','Bosnia'),d:V[x.properties.name],c:path.centroid(f).map(Math.round),a:Math.round(path.area(f)),p:path(f)}}).sort((a,b)=>a.d-b.d);
console.log(C.length,C.map(c=>c.n+c.a));
const L=JSON.parse(fs.readFileSync(process.argv[2]+'/brands/vanxcel/media.json')).items.filter(x=>x.lat).sort((a,b)=>a.id<b.id?-1:1);
let pts=[],last;for(const x of L){const [a,b]=p([x.lon,x.lat]);if(last&&Math.hypot(a-last[0],b-last[1])<18)continue;last=[+a.toFixed(1),+b.toFixed(1),x.day,x.id.slice(-4)];pts.push(last)}
const h=p([5.73,50.64]);pts.push([+h[0].toFixed(1),+h[1].toFixed(1),126,'home']);
console.log(pts.length,Math.min(...pts.map(a=>a[0])),Math.max(...pts.map(a=>a[0])),Math.min(...pts.map(a=>a[1])),Math.max(...pts.map(a=>a[1])));
const pos={};for(const x of L){const [a,b]=p([x.lon,x.lat]);pos[x.id.slice(-4)]=[+a.toFixed(1),+b.toFixed(1),x.day]}
fs.writeFileSync(process.argv[3],'// Kaart: Natural Earth 50m (publiek domein) via world-atlas; punten uit media.json. Gemaakt met geo-bake.mjs\nwindow.MAP='+JSON.stringify({land,grat:path(geoGraticule().step([5,5]).extent([[-20,20],[110,70]])()),C,pts,pos}));
