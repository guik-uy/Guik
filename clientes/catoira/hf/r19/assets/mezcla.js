// mezcla.js · reels r19-r21: los personajes de los reels de humor (reel/humor.js y reel/r12-humedad.html, mismo trazo)
// dentro de composiciones de HyperFrames. Todo lo dibujado es función pura del tiempo t: la línea de tiempo de GSAP
// llama a pinta(t) desde un onUpdate, así cada cuadro que busca HyperFrames sale igual en la vista previa y en el render.
// Se copia a rNN/assets/mezcla.js (cp scripts/mezcla.js rNN/assets/).
const K='#1C2233', SKIN='#F2B48A', AGUA='#35B4E6', AGUA2='#8FE0F7', AMA='#FFD93B', TEAL='#13857F', ROJO='#E5484D';
const PET='#0a2c4e', NOCHE='#04141c', AGC='#5fd0c1', HUESO='#eef3f1';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,p)=>a+(b-a)*p, pr=(t,a,b)=>cl((t-a)/(b-a));
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, out=p=>1-Math.pow(1-p,3), eo=p=>p>=1?1:1-Math.pow(2,-10*p);
const back=p=>p<=0?0:p>=1?1:1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2);
const bounce=(t,t0,amp=1,f=3.2,d=6)=>t<t0?0:amp*Math.exp(-d*(t-t0))*Math.cos((t-t0)*f*6.283);
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const ST=`stroke="${K}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"`;
const limb=(d,w,c)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="${w+18}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const G=(x,y,s,r,c)=>`<g transform="translate(${x} ${y}) rotate(${r||0}) scale(${s})">${c}</g>`;
const boca=(t,v)=>{for(const[a,b]of v)if(t>=a&&t<=b)return .35+.65*Math.abs(Math.sin((t-a)*19.5));return 0};
const cam=(z,x,y,sh=0)=>`translate(${540+sh} 960) scale(${z}) translate(${-x} ${-y})`;
const olas=(t,y,a,f,x0=-200,x1=1280)=>{let d=`M${x0} ${y}`;for(let x=x0;x<=x1;x+=20)d+=`L${x} ${y+Math.sin(x*.012+t*2.6+f)*a+Math.sin(x*.027-t*1.7+f)*a*.5}`;return d};
const gotaP=(x,y,r,c=AGUA,s=K)=>`<path d="M${x} ${y-r*1.9}Q${x+r*1.25} ${y} ${x} ${y+r}Q${x-r*1.25} ${y} ${x} ${y-r*1.9}Z" fill="${c}" stroke="${s}" stroke-width="6" stroke-linejoin="round"/>`;

// ---------- quién habla: ventanas de boca sacadas de los tiempos de cada palabra (window.DLG, de scripts/mix-voz.py)
const VENT={};
function hab(q,t){if(!VENT[q])VENT[q]=(window.DLG||[]).filter(l=>l.q==q).flatMap(l=>l.w.map(w=>[w[1],w[2]]));return boca(t,VENT[q])}
const linea=i=>window.DLG[i], pal=(i,k)=>window.DLG[i].w[k][1];   // cuándo empieza la palabra k de la frase i

// ---------- persona: mismo dibujo que los reels de humor. Origen en los pies. tipo: 'tipo' (bigote), 'abuela', 'nene'
const termoSvg=`<g transform="rotate(7 130 -300)"><rect x="92" y="-420" width="74" height="212" rx="20" fill="#13857F" ${ST}/><rect x="98" y="-462" width="62" height="50" rx="10" fill="${K}" ${ST}/><path d="M112 -398V-240" stroke="#5FD0C1" stroke-width="11" stroke-linecap="round"/></g>`;
function persona(t,o){
  const h=o.habla||0, resp=Math.sin(t*2.6+(o.fase||0))*4, sq=1+(o.sq||0), f=o.fase||0, bl=(t*.43+.1+f)%1<.035||o.cerrados?.12:1;
  const mira=o.mira||0, my=o.miraY||0, ce=(o.ceja||0)-h*8, cab=(o.cab||0)+Math.sin(t*2.6+.6+f)*1.6+h*3;
  const ab=o.tipo=='abuela', ne=o.tipo=='nene', piel=o.piel||SKIN, pelo=o.pelo||(ab?'#E3E5EC':ne?'#6B3F24':K);
  const izq=o.izq||[-168,-318+resp], der=o.der, manga=o.manga||(ab?(o.vestido||'#8E5BD0'):ne?'#FF7A2F':piel);
  const ojos=[-40,34].map(e=>`<ellipse cx="${e}" cy="-560" rx="23" ry="${27*bl}" fill="#fff" stroke="${K}" stroke-width="7"/><circle cx="${e+mira}" cy="${-558+my}" r="${bl<1?0:10}" fill="${K}"/><path d="M${e-26} ${-606+ce}Q${e} ${-618+ce} ${e+26} ${-606+ce}" stroke="${ab?'#A9AEBD':K}" stroke-width="15" stroke-linecap="round" fill="none"/>`).join('');
  const cabeza=`<g transform="rotate(${cab} 0 -440)">${ab?`<circle cx="0" cy="-690" r="50" fill="${pelo}" ${ST}/><path d="M-124 -520Q-140 -684 0 -684Q140 -684 124 -520Z" fill="${pelo}" ${ST}/>`:''}
   <path d="M-100 -545Q-100 -650 0 -650Q100 -650 100 -545Q104 -440 0 -438Q-104 -440 -100 -545Z" fill="${piel}" ${ST}/><ellipse cx="103" cy="-535" rx="21" ry="29" fill="${piel}" ${ST}/>
   ${ab?`<path d="M-104 -560Q-92 -650 0 -650Q92 -650 104 -560Q60 -626 0 -624Q-60 -626 -104 -560Z" fill="${pelo}" ${ST}/><circle cx="104" cy="-500" r="10" fill="#FFD93B" stroke="${K}" stroke-width="5"/>`:ne?'':`<path d="M88 -590Q112 -575 104 -550" stroke="${K}" stroke-width="15" stroke-linecap="round" fill="none"/><path d="M-26 -652Q-46 -704 -4 -692M2 -654Q4 -708 42 -682" ${ST} fill="none"/>`}
   ${ojos}${ab&&!o.sinLentes?[-40,34].map(e=>`<circle cx="${e}" cy="-558" r="37" fill="#BFEFFF" fill-opacity=".22" stroke="#D13C6B" stroke-width="9"/>`).join('')+'<path d="M-4 -560H-2" stroke="#D13C6B" stroke-width="9"/>':''}
   ${ne?`<path d="M-108 -588Q-112 -696 0 -696Q112 -696 108 -588Q0 -628 -108 -588Z" fill="#3558B8" ${ST}/><path d="M-100 -594Q-176 -600 -170 -574Q-120 -560 -60 -606Z" fill="#26418F" ${ST}/><path d="M108 -540Q124 -650 60 -684" fill="none" stroke="${K}" stroke-width="22" stroke-linecap="round"/><rect x="84" y="-570" width="42" height="72" rx="18" fill="#FFD93B" ${ST}/>`:''}
   <ellipse cx="-6" cy="${ab||ne?-478:-470}" rx="${22+h*8}" ry="${h*24}" fill="#6B1E2B" stroke="${K}" stroke-width="${h>.05?7:0}"/>${(ab||ne)&&h<=.05?`<path d="M-30 -480Q-6 ${ne?-480:-466} 20 -482" stroke="${K}" stroke-width="8" fill="none" stroke-linecap="round"/>`:''}
   ${ab||ne?'':`<path d="M-74 -474Q-58 -520 -4 -508Q52 -520 66 -474Q30 -482 -4 -488Q-36 -482 -74 -474Z" fill="#5A3A28" ${ST}/>`}
   <ellipse cx="-6" cy="-522" rx="${ab||ne?20:27}" ry="${ab||ne?16:21}" fill="#E99C72" ${ST}/>${o.sombrero||''}${o.gotas?`${gotaP(96,-640,13,'#BFEFFF')}${gotaP(-92,-628,10,'#BFEFFF')}`:''}</g>`;
  const cuerpo=ab?`<path d="M-86 -432Q0 -458 86 -432Q120 -300 142 -84H-142Q-120 -300 -86 -432Z" fill="${o.vestido||'#8E5BD0'}" ${ST}/>${[[-60,-300],[20,-330],[70,-220],[-30,-200],[-90,-140],[30,-130],[96,-120]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="13" fill="${o.lunares||'#FFD6EA'}"/>`).join('')}<path d="M-46 -440Q0 -404 46 -440" fill="${piel}" ${ST}/>`
   :`<path d="M-108 -230H110L116 -118H16L2 -160L-12 -118H-112Z" fill="${o.pantalon||(ne?'#4A4F63':'#3558B8')}" ${ST}/><path d="M-86 -432Q0 -458 86 -432Q${ne?112:128} -340 ${ne?112:122} -222Q0 -176 -120 -222Q-128 -340 -86 -432Z" fill="${o.camisa||(ne?'#FF7A2F':'#fff')}" ${ST}/>${ne?`<path d="M-30 -436V-370M30 -436V-370" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M-56 -290H56L70 -226H-70Z" fill="#E0651E" stroke="${K}" stroke-width="7"/>`:`<path d="M-46 -444Q0 -388 46 -444" fill="${piel}" ${ST}/>${o.camisa?'':'<path d="M-30 -300l14 10M28 -318l10 16M-6 -262l16 3" stroke="#C98B4F" stroke-width="9" stroke-linecap="round"/>'}`}`;
  const brI=limb(`M-92 -398Q${lerp(-92,izq[0],.6)-50} ${lerp(-398,izq[1],.45)+(izq[1]<-440?60:20)} ${izq[0]} ${izq[1]}`,36,manga), brD=der?limb(`M92 -404Q${lerp(92,der[0],.6)+54} ${lerp(-404,der[1],.45)+(der[1]<-440?60:20)} ${der[0]} ${der[1]}`,36,manga):o.termo?termoSvg+limb('M92 -404Q204 -350 176 -286Q160 -256 108 -270',36,manga):limb('M92 -404Q170 -340 142 -226',36,manga);
  const mano=p=>`<circle cx="${p[0]}" cy="${p[1]}" r="21" fill="${piel}" stroke="${K}" stroke-width="8"/>`;
  return `<g transform="translate(${o.x} ${o.y}) scale(${(o.s||1.17)/Math.sqrt(sq)*(o.espejo?-1:1)} ${(o.s||1.17)*sq})">
   ${o.sinPiernas?'':`${limb('M-48 -170V-24',ab?34:42,ne?'#4A4F63':piel)}${limb('M50 -170V-24',ab?34:42,ne?'#4A4F63':piel)}${[-50,54].map(c=>`<path d="M${c-42} -4Q${c-42} -34 ${c} -34Q${c+38} -34 ${c+38} -4Z" fill="${ab?'#FF8FB1':ne?'#fff':'#13B5A5'}" ${ST}/>`).join('')}`}
   ${o.detras||''}${cuerpo}${cabeza}${brD}${der?`<g transform="translate(${der[0]} ${der[1]})">${o.enDer||''}</g>`+mano(der):''}${brI}<g transform="translate(${izq[0]+12} ${izq[1]-10})">${o.enIzq||''}</g>${mano(izq)}</g>`}

// gato Michi. m: 0 mira de costado, 1 mira fijo a cámara. dx/dy: hacia dónde mira cuando m=0
function gato(t,o){
  const m=o.m??1, bl=(t*.7+.2)%1<.05?.1:1, lx=(o.dx??-7)*(1-m), c=Math.sin(t*2.4)*14, F='#4A4F63', h=o.habla||0;
  return `<g transform="translate(${o.x} ${o.y}) scale(${o.s||1}) rotate(${o.r||0} 0 -100)"><path d="M44 -14Q104 -10 98 -62Q${94+c} -96 ${116+c} -108" fill="none" stroke="${K}" stroke-width="33" stroke-linecap="round"/><path d="M44 -14Q104 -10 98 -62Q${94+c} -96 ${116+c} -108" fill="none" stroke="${F}" stroke-width="16" stroke-linecap="round"/>
  <path d="M-54 0Q-64 -104 0 -112Q64 -104 54 0Z" fill="${F}" ${ST}/><path d="M-24 0Q-28 -58 0 -62Q28 -58 24 0Z" fill="#fff"/><path d="M-34 -92Q0 -74 34 -92" stroke="#13B5A5" stroke-width="13" fill="none" stroke-linecap="round"/>
  <g transform="rotate(${o.cab||0} 0 -120)"><path d="M-62 -128L-60 -206L-22 -178H22L60 -206L62 -128Q58 -88 0 -88Q-58 -88 -62 -128Z" fill="${F}" ${ST}/>${[-27,27].map(e=>`<ellipse cx="${e}" cy="-138" rx="20" ry="${20*bl}" fill="#FFF7C2"/><ellipse cx="${e+lx}" cy="${-138+lerp(o.dy??5,0,m)}" rx="${lerp(9,6,m)}" ry="${15*bl}" fill="${K}"/><path d="M${e-22} ${-138-lerp(24,11,m)}H${e+22}" stroke="${F}" stroke-width="${lerp(2,17,m)}"/>`).join('')}<path d="M-8 -116H8L0 -107Z" fill="#F59AA5"/>${h>.05?`<ellipse cx="0" cy="-99" rx="10" ry="${12*h}" fill="#6B1E2B" stroke="${K}" stroke-width="4"/>`:`<path d="M-12 -101Q0 ${lerp(-96,-106,m)} 12 -101" stroke="${K}" stroke-width="5" fill="none" stroke-linecap="round"/>`}</g></g>`}

// ---------- humedad y Carlos (de r12): la mancha sube desde el zócalo Z0
function humedad(t,{cx=430,W=340,H=360,op=1,sd=0,Z0=1430}){if(op<=0)return'';
  const alto=(u,k)=>H*k*Math.pow(Math.sin(Math.PI*u),.34)*(.88+.15*Math.sqrt(Math.abs(Math.sin(u*Math.PI*4.5+sd)))+.03*Math.abs(Math.sin(u*Math.PI*10+sd*2))+.01*Math.sin(t*2+u*9));
  const borde=(k,n=90)=>{const w=W*(1-(1-k)*.25);let d=`M${cx-w} ${Z0}`;for(let i=0;i<=n;i++){const u=i/n;d+=`L${(cx-w+2*w*u).toFixed(1)} ${(Z0-alto(u,k)).toFixed(1)}`}return d+`L${cx+w} ${Z0}Z`};
  let g=`<defs><linearGradient id="gH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A86A" stop-opacity=".42"/><stop offset="1" stop-color="#7E5B27" stop-opacity=".62"/></linearGradient></defs><path d="${borde(1)}" fill="url(#gH)"/>`;
  g+=[1,.72,.46].map((k,j)=>`<path d="${borde(k)}" fill="none" stroke="#7E5B27" stroke-width="${[8,6,5][j]}" stroke-linejoin="round" opacity="${[.75,.42,.32][j]}"/>`).join('');
  for(let k=0;k<14;k++){const u=.05+k*.065;g+=`<circle cx="${cx-W+2*W*u}" cy="${Z0-alto(u,1)+12+rnd(k+sd)*26}" r="${3+rnd(k+3)*4}" fill="#fff" opacity=".85"/>`}
  for(let k=0;k<12;k++){const u=.08+rnd(k+7)*.84;g+=`<circle cx="${cx-W+2*W*u}" cy="${Z0-8-rnd(k+11)*alto(u,.35)}" r="${3+rnd(k+5)*6}" fill="#3F4A2E" opacity=".3"/>`}
  return `<g opacity="${op}">${g}</g>`}
// la cara de Carlos, dibujada con crayola. habla: abre la boca; dibuja: 0..1 traza la sonrisa; susto: ojos chicos y boca en O
function carlos(t,x,y,k,o={}){const bl=o.cerrado||((t+(o.f||0))%2.3<.09)?.1:1,mx=o.mx||0,my=o.my||0,c=o.c||'#C62F3A',dr=o.dibuja??1,h=o.habla||0,su=o.susto||0;
  const ojo=e=>`<ellipse cx="${e}" cy="0" rx="34" ry="${38*bl}" fill="#fff" stroke="${c}" stroke-width="11"/>${bl>.5?`<circle cx="${e+mx}" cy="${my}" r="${lerp(14,8,su)}" fill="#1C2E70"/>`:''}`;
  const ce=o.ceja||0, L=300;
  const bocaS=h>.05||su>.3?`<ellipse cx="0" cy="${lerp(92,96,su)}" rx="${lerp(48,30,su)+h*6}" ry="${lerp(8+h*34,30,su)}" fill="#6B1E2B" stroke="${c}" stroke-width="11"/>`
    :`<path d="M-84 66Q0 ${150+(o.boca||0)} 84 66" fill="none" stroke="${c}" stroke-width="12" stroke-linecap="round" stroke-dasharray="${L}" stroke-dashoffset="${L*(1-dr)}"/>`;
  return G(x,y,k,o.r||0,`${ojo(-62)}${ojo(62)}<path d="M-98 ${-64+ce}Q-62 ${-84+ce*1.5} -28 ${-66-ce*.4}M28 ${-66-ce*.4}Q62 ${-84+ce*1.5} 98 ${-64+ce}" fill="none" stroke="${c}" stroke-width="10" stroke-linecap="round"/>${bocaS}${o.gotas?`${gotaP(120,-80,14,'#BFEFFF',c)}${gotaP(-128,-50,11,'#BFEFFF',c)}`:''}`)}
// pared con zócalo y piso de madera (r12)
function pared(Z0=1430,llave=false){let w=`<rect x="-400" y="-400" width="1880" height="${Z0+400}" fill="#F1DDB8"/>`;for(let x=-400;x<1480;x+=120)w+=`<rect x="${x}" y="-400" width="56" height="${Z0+400}" fill="#EDD6AE"/>`;
  if(llave)w+=`<rect x="902" y="960" width="74" height="110" rx="12" fill="#FBF6EC" ${ST}/><rect x="928" y="986" width="22" height="40" rx="6" fill="#E4DCCB" ${ST} stroke-width="6"/>`;
  w+=`<rect x="-400" y="${Z0}" width="1880" height="56" fill="#FBF6EC" ${ST}/><rect x="-400" y="${Z0+56}" width="1880" height="900" fill="#B9774A"/>${[1580,1690,1810,1940].map(y=>`<path d="M-400 ${y}H1480" stroke="#A3653D" stroke-width="8"/>`).join('')}<path d="M-400 ${Z0+56}H1480" stroke="${K}" stroke-width="9"/>`;
  return w}
const rodillo=(x,y,r)=>G(x,y,1,r,`<rect x="-82" y="-26" width="164" height="52" rx="22" fill="#FBF1DE" ${ST}/><path d="M-60 -10H60M-60 10H60" stroke="#E6D5B4" stroke-width="7" stroke-linecap="round"/>`);
// rodillo con su palo, de la mano (hx,hy) a la pared (rx,ry)
const rodilloPalo=(hx,hy,rx,ry)=>`<path d="M${hx} ${hy}L${rx} ${ry+26}" stroke="${K}" stroke-width="22" stroke-linecap="round"/><path d="M${hx} ${hy}L${rx} ${ry+26}" stroke="${ROJO}" stroke-width="10" stroke-linecap="round"/>`+rodillo(rx,ry,0);
const brillo=(x,y,s,o=1)=>`<g transform="translate(${x} ${y}) scale(${s})" opacity="${o}"><path d="M0 -40Q6 -6 40 0Q6 6 0 40Q-6 6 -40 0Q-6 -6 0 -40Z" fill="#fff" stroke="${K}" stroke-width="6" stroke-linejoin="round"/></g>`;

// ---------- vista técnica (identidad de Catoira): trazos claros sobre petróleo
const TL=`stroke="${HUESO}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"`;
const etq=(x,y,txt,al='start',o=1)=>`<text x="${x}" y="${y}" font-size="34" fill="${HUESO}" text-anchor="${al}" opacity="${o}" style="font-weight:800;letter-spacing:.06em">${txt}</text>`;
// hilos de vapor que suben y se desvanecen
function vapor(t,x,y,n=3,h=220,op=.85,c='#fff',w=13){let s='';for(let k=0;k<n;k++){const u=(t*.9+k/n)%1,yy=y-u*h,xx=x+(k-(n-1)/2)*46;let d=`M${xx} ${yy}`;for(let j=1;j<=6;j++)d+=`Q${xx+(j%2?22:-22)} ${yy-j*16+8} ${xx} ${yy-j*16}`;s+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${op*Math.sin(Math.PI*u)}"/>`}return s}

function vaho(t,x,y,n=2,L=190,c=HUESO){let s='';for(let k=0;k<n;k++){const u=(t*.55+k/n)%1,x0=x+u*70;let d='';for(let j=0;j<=24;j++){const q=j/24;d+=(j?'L':'M')+(x0+q*L*(.4+.6*u)).toFixed(1)+' '+(y+k*44+Math.sin(q*9+t*5+k*2)*13).toFixed(1)}s+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="10" stroke-linecap="round" opacity="${.9*Math.sin(Math.PI*u)}"/>`}return s}

// ---------- subtítulos: bloque caption-highlight del registro de HyperFrames, con el color de quien habla
const COLQ={carlos:['#C62F3A','#e0525c'],bigote:['#2b56b8','#3f73dc'],abuela:['#D13C6B','#e85a8a'],nene:['#E0651E','#ff8a3d'],rafi:['#0f7a74','#1d9e94'],gustavo:['#0f7a74','#1d9e94']};
const NOFIN=new Set(['la','el','los','las','de','en','que','y','un','una','con','se','por','al','lo','es','si','del','a','su','me','te','tu','le','ni']);
function gruposDe(L){const ws=L.w,G=[];let cur=[];
  ws.forEach((w,j)=>{cur.push(w);const corta=/[.,:;?!…]$/.test(w[0]),sig=ws[j+1],hueco=sig?sig[1]-w[2]:9,lleno=cur.length==3||cur.reduce((a,x)=>a+x[0].length+1,0)>=17;
    if(corta||hueco>=.15||lleno||!sig){if(lleno&&!corta&&hueco<.15&&cur.length>1&&NOFIN.has(cur[cur.length-1][0].toLowerCase())){G.push(cur.slice(0,-1));cur=[cur[cur.length-1]]}else{G.push(cur);cur=[]}}});
  if(cur.length)G.push(cur);return G}
function armarSubs(tl,caja,{acento=new Set(),no=[],cambia={}}={}){
  const limpio=t=>(cambia[t]||t).replace(/\.\.\.$/,'').replace(/[.,:;]+$/,''), base=t=>t.toLowerCase().replace(/[¿¡?!.,:;…]/g,'');
  (window.DLG||[]).forEach((L,li)=>{if(no.includes(li))return;const [c1,c2]=COLQ[L.q]||COLQ.rafi;
    const G=gruposDe(L);G.forEach((g,gi)=>{
      const el=document.createElement('div');el.className='cg';
      g.forEach(w=>{const s=document.createElement('span');s.className='cw';s.innerHTML='<i class="bg"></i><span class="tx"></span>';
        s.querySelector('.bg').style.background=`linear-gradient(135deg, ${c1}, ${c2})`;s.querySelector('.tx').textContent=limpio(w[0]).toUpperCase();el.appendChild(s)});
      caja.appendChild(el);
      const s0=Math.max(0,g[0][1]-.04), sig=G[gi+1]?G[gi+1][0][1]-.04:(window.DLG[li+1]?Math.min(window.DLG[li+1].s-.04,L.e+.45):L.e+.45), e=Math.min(sig,g[g.length-1][2]+.4);
      const largo=g.map(w=>w[0]).join(' ').length;if(largo>15)gsap.set(el,{scale:Math.max(.74,15/largo)});
      tl.set(el,{visibility:'visible'},s0);tl.fromTo(el,{opacity:0,y:14},{opacity:1,y:0,duration:.1,ease:'power2.out',immediateRender:false},s0);
      g.forEach((w,wi)=>{const bg=el.children[wi].querySelector('.bg'),k=acento.has(base(w[0]));
        tl.fromTo(bg,{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:Math.min(.12,Math.max(.04,w[2]-w[1])),ease:'power2.out',immediateRender:false},w[1]);
        if(k)tl.fromTo(el.children[wi],{scale:1},{scale:1.16,duration:.09,yoyo:true,repeat:1,ease:'power2.out',immediateRender:false},w[1]);
        if(wi<g.length-1){tl.to(bg,{opacity:0,duration:.07,ease:'power2.in'},g[wi+1][1]);}});
      tl.to(el,{opacity:0,duration:.07,ease:'power2.in'},e-.07);tl.set(el,{opacity:0,visibility:'hidden'},e)})})}

// ---------- recetas de GSAP (bloques del registro, adaptados)
function recetas(tl){
  const at=(sel,t,from,to)=>tl.fromTo(sel,from,Object.assign({immediateRender:false},to),t);
  const pop=(sel,t,d,s0)=>at(sel,t,{opacity:0,scale:s0??.6,y:24},{opacity:1,scale:1,y:0,duration:d||.32,ease:'back.out(2)'});
  const fade=(sel,t,d)=>tl.to(sel,{opacity:0,duration:d||.14,ease:'power2.in'},t);
  // whip-pan-cut: barrido horizontal con desenfoque (dir 1: el nuevo entra por la derecha)
  const whip=(fuera,dentro,t,dir=1)=>{tl.set(dentro,{opacity:1,clipPath:'none'},t);
    at(fuera,t,{x:0},{x:-1080*dir,duration:.42,ease:'power3.inOut'});at(dentro,t,{x:1080*dir},{x:0,duration:.42,ease:'power3.inOut'});
    tl.fromTo('#whip-n',{attr:{stdDeviation:'0 0'}},{attr:{stdDeviation:'18 0'},duration:.21,ease:'power3.in',immediateRender:false},t);
    tl.to('#whip-n',{attr:{stdDeviation:'0 0'},duration:.21,ease:'power3.out'},t+.21);tl.set(fuera,{opacity:0,x:0},t+.43)};
  // iris-reveal: el plano nuevo se abre en círculo desde (x,y), con un aro amarillo
  const iris=(fuera,dentro,t,x,y,d=.55)=>{tl.set(dentro,{opacity:1,x:0},t);
    at(dentro,t,{clipPath:`circle(0px at ${x}px ${y}px)`},{clipPath:`circle(1500px at ${x}px ${y}px)`,duration:d,ease:'power3.inOut'});
    at('#aro',t,{opacity:1,attr:{r:0,cx:x,cy:y}},{attr:{r:1500},duration:d,ease:'power3.inOut'});tl.set('#aro',{opacity:0},t+d);
    tl.set(fuera,{opacity:0},t+d);tl.set(dentro,{clipPath:'none'},t+d)};
  // count-up: un valor por cuadro (con proxy: GSAP convertiría "11.000" en 11)
  const cuenta=(sel,t0,dur,hasta,fmt)=>{const el=document.querySelector(sel),P={v:0};el.textContent=fmt(0);tl.to(P,{v:hasta,duration:dur,ease:'power3.out',onUpdate:()=>{el.textContent=fmt(Math.round(P.v))}},t0)};
  // golpe: la palabra cae grande y se asienta (caption-kinetic-slam)
  const golpe=(sel,t,d=.28)=>{at(sel,t,{opacity:0,scale:2.4,rotation:-6},{opacity:1,scale:1,rotation:-3,duration:d,ease:'expo.out'});tl.fromTo(sel,{y:0},{y:10,duration:.06,yoyo:true,repeat:1,immediateRender:false},t+d)};
  return {at,pop,fade,whip,iris,cuenta,golpe}}
// los dibujos esperan a la fuente (las medidas de los textos del SVG dependen de ella)
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};
window.__hf.buildReady.fuentes=Promise.all([document.fonts.load('900 100px MontserratV'),document.fonts.load('800 100px MontserratV')]).then(()=>document.fonts.ready);
