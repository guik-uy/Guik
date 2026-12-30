// Biblioteca de los reels de humor (r07 en adelante): mismos personajes y trazo que r06-eso-aguanta.html.
// Cada reel define window.REEL = {dur, dibujar(t) -> svg} y llama a arrancar().
const K='#1C2233', SKIN='#F2B48A', AGUA='#35B4E6', AGUA2='#8FE0F7';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,p)=>a+(b-a)*p, pr=(t,a,b)=>cl((t-a)/(b-a));
const io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, out=p=>1-Math.pow(1-p,3);
const back=p=>p<=0?0:p>=1?1:1+2.7*Math.pow(p-1,3)+1.7*Math.pow(p-1,2);
const bounce=(t,t0,amp=1,f=3.2,d=6)=>t<t0?0:amp*Math.exp(-d*(t-t0))*Math.cos((t-t0)*f*6.283);
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const ST=`stroke="${K}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"`;
const limb=(d,w,c)=>`<path d="${d}" fill="none" stroke="${K}" stroke-width="${w+18}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const G=(x,y,s,r,c)=>`<g transform="translate(${x} ${y}) rotate(${r||0}) scale(${s})">${c}</g>`;
const T=(x,y,fs,txt,o='')=>`<text x="${x}" y="${y}" font-size="${fs}" fill="${K}" text-anchor="middle" ${o}>${txt}</text>`;
const boca=(t,v)=>{for(const[a,b]of v)if(t>=a&&t<=b)return .35+.65*Math.abs(Math.sin((t-a)*19.5));return 0};
const anchos={}, ancho=(l,fs)=>{if(!anchos[l]){const c=ancho.c||(ancho.c=document.createElement('canvas').getContext('2d'));c.font='900 100px Mont';anchos[l]=c.measureText(l).width-l.length*2}return anchos[l]*fs/100};

const mateSvg=(rot=0,yerba='#6FA447')=>`<g transform="rotate(${rot})"><path d="M8 -30L34 -84" stroke="${K}" stroke-width="17" stroke-linecap="round"/><path d="M8 -30L34 -84" stroke="#E9EEF3" stroke-width="7" stroke-linecap="round"/><path d="M-32 -34Q-46 34 0 38Q46 34 32 -34Z" fill="#8A4B2A" ${ST}/><ellipse cx="0" cy="-34" rx="33" ry="12" fill="${yerba}" ${ST}/></g>`;
const termoSvg=`<g transform="rotate(7 130 -300)"><rect x="92" y="-420" width="74" height="212" rx="20" fill="#13857F" ${ST}/><rect x="98" y="-462" width="62" height="50" rx="10" fill="${K}" ${ST}/><path d="M112 -398V-240" stroke="#5FD0C1" stroke-width="11" stroke-linecap="round"/></g>`;

// Personaje: origen en los pies. tipo: 'tipo' (calvo con bigote), 'abuela', 'nene'
function persona(t,o){
  const h=o.habla||0, resp=Math.sin(t*2.6+(o.fase||0))*4, sq=1+(o.sq||0), f=o.fase||0, bl=(t*.43+.1+f)%1<.035||o.cerrados?.12:1;
  const mira=o.mira||0, my=o.miraY||0, ce=(o.ceja||0)-h*8, cab=(o.cab||0)+Math.sin(t*2.6+.6+f)*1.6+h*3;
  const ab=o.tipo=='abuela', ne=o.tipo=='nene', piel=o.piel||SKIN, pelo=o.pelo||(ab?'#E3E5EC':ne?'#6B3F24':K);
  const izq=o.izq||[-168,-318+resp], der=o.der, manga=o.manga||(ab?(o.vestido||'#8E5BD0'):ne?'#FF7A2F':piel);
  const ojos=[-40,34].map(e=>`<ellipse cx="${e}" cy="-560" rx="23" ry="${27*bl}" fill="#fff" stroke="${K}" stroke-width="7"/><circle cx="${e+mira}" cy="${-558+my}" r="${bl<1?0:10}" fill="${K}"/><path d="M${e-26} ${-606+ce}Q${e} ${-618+ce} ${e+26} ${-606+ce}" stroke="${ab?'#A9AEBD':K}" stroke-width="15" stroke-linecap="round" fill="none"/>`).join('');
  const cabeza=`<g transform="rotate(${cab} 0 -440)">${ab?`<circle cx="0" cy="-690" r="50" fill="${pelo}" ${ST}/><path d="M-124 -520Q-140 -684 0 -684Q140 -684 124 -520Z" fill="${pelo}" ${ST}/>`:''}
   <path d="M-100 -545Q-100 -650 0 -650Q100 -650 100 -545Q104 -440 0 -438Q-104 -440 -100 -545Z" fill="${piel}" ${ST}/><ellipse cx="103" cy="-535" rx="21" ry="29" fill="${piel}" ${ST}/>
   ${ab?`<path d="M-104 -560Q-92 -650 0 -650Q92 -650 104 -560Q60 -626 0 -624Q-60 -626 -104 -560Z" fill="${pelo}" ${ST}/><circle cx="104" cy="-500" r="10" fill="#FFD93B" stroke="${K}" stroke-width="5"/>`:ne?'':`<path d="M88 -590Q112 -575 104 -550" stroke="${K}" stroke-width="15" stroke-linecap="round" fill="none"/>${o.sombrero?'':`<path d="M-26 -652Q-46 -704 -4 -692M2 -654Q4 -708 42 -682" ${ST} fill="none"/>`}`}
   ${ojos}${ab&&!o.sinLentes?[-40,34].map(e=>`<circle cx="${e}" cy="-558" r="37" fill="#BFEFFF" fill-opacity=".22" stroke="#D13C6B" stroke-width="9"/>`).join('')+'<path d="M-4 -560H-2" stroke="#D13C6B" stroke-width="9"/>':''}
   ${ne?`<path d="M-108 -588Q-112 -696 0 -696Q112 -696 108 -588Q0 -628 -108 -588Z" fill="#3558B8" ${ST}/><path d="M-100 -594Q-176 -600 -170 -574Q-120 -560 -60 -606Z" fill="#26418F" ${ST}/><path d="M108 -540Q124 -650 60 -684" fill="none" stroke="${K}" stroke-width="22" stroke-linecap="round"/><rect x="84" y="-570" width="42" height="72" rx="18" fill="#FFD93B" ${ST}/>`:''}
   <ellipse cx="-6" cy="${ab||ne?-478:-470}" rx="${22+h*8}" ry="${h*24}" fill="#6B1E2B" stroke="${K}" stroke-width="${h>.05?7:0}"/>${(ab||ne||o.sinBigote)&&h<=.05?`<path d="M-30 -480Q-6 ${ne?-480:-466} 20 -482" stroke="${K}" stroke-width="8" fill="none" stroke-linecap="round"/>`:''}
   ${ab||ne||o.sinBigote?'':`<path d="M-74 -474Q-58 -520 -4 -508Q52 -520 66 -474Q30 -482 -4 -488Q-36 -482 -74 -474Z" fill="#5A3A28" ${ST}/>`}${o.enBigote||''}
   <ellipse cx="-6" cy="-522" rx="${ab||ne?20:27}" ry="${ab||ne?16:21}" fill="#E99C72" ${ST}/>${o.sombrero||''}</g>`;
  const cuerpo=ab?`<path d="M-86 -432Q0 -458 86 -432Q120 -300 142 -84H-142Q-120 -300 -86 -432Z" fill="${o.vestido||'#8E5BD0'}" ${ST}/>${[[-60,-300],[20,-330],[70,-220],[-30,-200],[-90,-140],[30,-130],[96,-120]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="13" fill="${o.lunares||'#FFD6EA'}"/>`).join('')}<path d="M-46 -440Q0 -404 46 -440" fill="${piel}" ${ST}/>`
   :`<path d="M-108 -230H110L116 -118H16L2 -160L-12 -118H-112Z" fill="${o.pantalon||(ne?'#4A4F63':'#3558B8')}" ${ST}/><path d="M-86 -432Q0 -458 86 -432Q${ne?112:128} -340 ${ne?112:122} -222Q0 -176 -120 -222Q-128 -340 -86 -432Z" fill="${o.camisa||(ne?'#FF7A2F':'#fff')}" ${ST}/>${ne?`<path d="M-30 -436V-370M30 -436V-370" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M-56 -290H56L70 -226H-70Z" fill="#E0651E" stroke="${K}" stroke-width="7"/>`:`<path d="M-46 -444Q0 -388 46 -444" fill="${piel}" ${ST}/>${o.camisa?'':'<path d="M-30 -300l14 10M28 -318l10 16M-6 -262l16 3" stroke="#C98B4F" stroke-width="9" stroke-linecap="round"/>'}`}`;
  const brI=limb(`M-92 -398Q${lerp(-92,izq[0],.6)-50} ${lerp(-398,izq[1],.45)+(izq[1]<-440?60:20)} ${izq[0]} ${izq[1]}`,36,manga), brD=der?limb(`M92 -404Q${lerp(92,der[0],.6)+54} ${lerp(-404,der[1],.45)+(der[1]<-440?60:20)} ${der[0]} ${der[1]}`,36,manga):o.termo?termoSvg+limb('M92 -404Q204 -350 176 -286Q160 -256 108 -270',36,manga):limb('M92 -404Q170 -340 142 -226',36,manga);
  const mano=(p,x)=>`<circle cx="${p[0]}" cy="${p[1]}" r="21" fill="${piel}" stroke="${K}" stroke-width="8"/>`;
  return `<g transform="translate(${o.x} ${o.y}) scale(${(o.s||1.17)/Math.sqrt(sq)*(o.espejo?-1:1)} ${(o.s||1.17)*sq})">
   ${o.sinPiernas?'':`${limb('M-48 -170V-24',ab?34:42,ne?'#4A4F63':piel)}${limb('M50 -170V-24',ab?34:42,ne?'#4A4F63':piel)}${[-50,54].map(c=>`<path d="M${c-42} -4Q${c-42} -34 ${c} -34Q${c+38} -34 ${c+38} -4Z" fill="${ab?'#FF8FB1':ne?'#fff':'#13B5A5'}" ${ST}/>`).join('')}`}
   ${o.detras||''}${cuerpo}${o.cuello||''}${cabeza}${brD}${der?`<g transform="translate(${der[0]} ${der[1]})">${o.enDer||''}</g>`+mano(der):''}${brI}<g transform="translate(${izq[0]+12} ${izq[1]-10})">${o.enIzq||''}</g>${o.enIzq||o.izq?mano(izq):`<circle cx="${izq[0]}" cy="${izq[1]}" r="21" fill="${piel}" stroke="${K}" stroke-width="8"/>`}</g>`}

function gato(t,o){ // m: 0 mira de costado, 1 mira fijo a cámara
  const m=o.m??1, bl=(t*.7+.2)%1<.05?.1:1, lx=(o.dx??-7)*(1-m), c=Math.sin(t*2.4)*14, F='#4A4F63', h=o.habla||0;
  return `<g transform="translate(${o.x} ${o.y}) scale(${o.s||1})"><path d="M44 -14Q104 -10 98 -62Q${94+c} -96 ${116+c} -108" fill="none" stroke="${K}" stroke-width="33" stroke-linecap="round"/><path d="M44 -14Q104 -10 98 -62Q${94+c} -96 ${116+c} -108" fill="none" stroke="${F}" stroke-width="16" stroke-linecap="round"/>
  <path d="M-54 0Q-64 -104 0 -112Q64 -104 54 0Z" fill="${F}" ${ST}/><path d="M-24 0Q-28 -58 0 -62Q28 -58 24 0Z" fill="#fff"/><path d="M-34 -92Q0 -74 34 -92" stroke="#13B5A5" stroke-width="13" fill="none" stroke-linecap="round"/>
  <path d="M-62 -128L-60 -206L-22 -178H22L60 -206L62 -128Q58 -88 0 -88Q-58 -88 -62 -128Z" fill="${F}" ${ST}/>${[-27,27].map(e=>`<ellipse cx="${e}" cy="-138" rx="20" ry="${20*bl}" fill="#FFF7C2"/><ellipse cx="${e+lx}" cy="${-138+lerp(o.dy??5,0,m)}" rx="${lerp(9,6,m)}" ry="${15*bl}" fill="${K}"/><path d="M${e-22} ${-138-lerp(24,11,m)}H${e+22}" stroke="${F}" stroke-width="${lerp(2,17,m)}"/>`).join('')}<path d="M-8 -116H8L0 -107Z" fill="#F59AA5"/>${h?`<ellipse cx="0" cy="-99" rx="9" ry="${9*h}" fill="#6B1E2B" stroke="${K}" stroke-width="4"/>`:`<path d="M-12 -101Q0 ${lerp(-96,-106,m)} 12 -101" stroke="${K}" stroke-width="5" fill="none" stroke-linecap="round"/>`}</g>`}
const pato=(x,y,r,s=1)=>G(x,y,s,r,`<path d="M-70 -20Q-84 -66 -46 -54Q-20 -46 4 -56Q-14 -124 40 -128Q92 -126 84 -72Q80 -52 66 -44Q84 26 0 26Q-60 26 -70 -20Z" fill="#FFD93B" ${ST}/><path d="M80 -92Q120 -92 116 -74Q104 -62 80 -68Z" fill="#FF7A2F" ${ST}/><circle cx="50" cy="-92" r="8" fill="${K}"/><path d="M-36 -20Q-10 6 22 -20" ${ST} fill="none"/>`);
const gotaP=(x,y,r,c=AGUA)=>`<path d="M${x} ${y-r*1.9}Q${x+r*1.25} ${y} ${x} ${y+r}Q${x-r*1.25} ${y} ${x} ${y-r*1.9}Z" fill="${c}" stroke="${K}" stroke-width="6" stroke-linejoin="round"/>`;
function goteo(t,x,y0,y1,per,fase=0,c=AGUA){const u=(((t+fase)%per)+per)%per/per,D=Math.min(.42/per*.9,.4),cae=pr(u,.45,.45+D);if(u<.45)return gotaP(x,y0+8*pr(u,0,.45),17*Math.max(.05,pr(u,0,.45)),c);if(cae<1)return gotaP(x,lerp(y0+8,y1,cae*cae),17,c);
  const q=pr(u,.45+D,1);return q<.6?[-1,0,1].map(k=>`<circle cx="${x+k*83*q}" cy="${y1-90*q*(1-q*1.5)}" r="${9*(1-q)}" fill="${c}" stroke="${K}" stroke-width="4"/>`).join(''):''}
const olas=(t,y,a,f,x0=-200,x1=1280)=>{let d=`M${x0} ${y}`;for(let x=x0;x<=x1;x+=20)d+=`L${x} ${y+Math.sin(x*.012+t*2.6+f)*a+Math.sin(x*.027-t*1.7+f)*a*.5}`;return d};

// Globos: [desde, hasta, líneas, xCentro, y, cuerpo, [puntaX, puntaY]]. La punta sale por abajo, o de costado si queda a la altura del globo.
function globos(t,L){return L.map(([a,b,txt,cx,y,fs,[px,py]])=>{if(t<a||t>=b)return'';const w=Math.max(...txt.map(l=>ancho(l,fs)))+96,h=txt.length*fs*1.08+66,p=a?back(pr(t,a,a+.24)):1;cx=cl(cx,50+w/2,1030-w/2);const by=y+h,x0=cx-w/2,x1=cx+w/2;let cola,tapa;
  if(py>by+20){const q=cl(px,x0+80,x1-80);cola=`M${q-44} ${by-14}L${px} ${Math.min(py,by+150)}L${q+44} ${by-14}Z`;tapa=`M${q-36} ${by-12}H${q+36}`}else{const d=px>cx?1:-1,e=d>0?x1:x0,m=cl(py,y+66,by-66);cola=`M${e-d*14} ${m-34}L${px} ${py}L${e-d*14} ${m+34}Z`;tapa=`M${e-d*12} ${m-26}V${m+26}`}
  return `<g transform="translate(${px} ${py}) scale(${p}) translate(${-px} ${-py})"><path d="${cola}" fill="#fff" stroke="${K}" stroke-width="11" stroke-linejoin="round"/><rect x="${x0}" y="${y}" width="${w}" height="${h}" rx="52" fill="#fff" stroke="${K}" stroke-width="11"/><path d="${tapa}" stroke="#fff" stroke-width="20"/>${txt.map((l,j)=>T(cx,y+33+fs*(.86+j*1.08),fs,l)).join('')}</g>`}).join('')}
const titulo=(l,y=322,fs=67,c=K)=>l.map((s,j)=>`<text x="540" y="${y+j*fs*1.12}" font-size="${fs}" fill="${c}" text-anchor="middle">${s}</text>`).join('');
// Cierre común: sube un líquido y queda el pedido + el @. t0: cuándo entran los textos
function cierre(t,t0,lineas,pie,{y=690,fs=128,hl='#FFD93B',col='#fff',kp='#13857F'}={}){if(t<t0-.1)return'';const a=k=>back(pr(t,t0+k,t0+.35+k)),n=lineas.length,p=1+.025*Math.max(0,Math.sin((t-t0-1.7)*5))*(t>t0+1.7),yb=y+n*fs*1.05+110;
  return lineas.map((l,j)=>`<g transform="translate(90 ${y+j*fs*1.05}) scale(${a(j*.12)})"><text font-size="${fs}" fill="${j==n-1?hl:col}">${l}</text></g>`).join('')+`<g transform="translate(540 ${yb}) scale(${a(.75)*p})"><rect x="-450" y="-88" width="900" height="176" rx="88" fill="#fff" ${ST}/><image href="img/r06-simbolo.png" x="-412" y="-58" width="116" height="116"/><text x="-268" y="-12" font-size="40" fill="${kp}" letter-spacing="0">SEGUINOS</text><text x="-268" y="42" font-size="49" fill="${K}">@a.servicios.integrales</text></g><text x="540" y="${yb+168}" font-size="42" fill="${col}" text-anchor="middle" style="font-weight:700" letter-spacing="0" opacity="${pr(t,t0+1.1,t0+1.4)}">${pie}</text>`}
// líquido que llena la pantalla: y del nivel, color y burbujas
const liquido=(t,y,c,op=1,a=11)=>{const d=olas(t,y,a,0);return `<path d="${d}V2200H-200Z" fill="${c}" fill-opacity="${op}"/><path d="${d}" fill="none" stroke="${K}" stroke-width="9"/><path d="${olas(t,y+24,a*.8,.4)}" fill="none" stroke="#fff" stroke-width="8" opacity=".7" stroke-dasharray="130 90 40 70"/>`};
const burbujas=(t,y,op)=>{let w='';for(let k=0;k<16;k++){const u=(t*.32+rnd(k))%1;w+=`<circle cx="${60+rnd(k+30)*960+Math.sin(t*3+k)*12}" cy="${lerp(1980,y+40,u)}" r="${8+rnd(k+60)*20}" fill="none" stroke="#fff" stroke-width="5" opacity="${op}"/>`}return w};
const cam=(z,x,y,sh=0)=>`translate(${540+sh} 960) scale(${z}) translate(${-x} ${-y})`;
function arrancar(){(async()=>{await document.fonts.load('900 100px Mont');await document.fonts.load('700 100px Mont');await document.fonts.ready;const im=new Image();im.src='img/r06-simbolo.png';await im.decode().catch(()=>{});
  window.DUR=REEL.dur;window.renderAt=t=>{document.getElementById('s').innerHTML=REEL.dibujar(t)};renderAt(+(new URLSearchParams(location.search).get('t')||0));window.__ready=true;
  if(location.search.includes('play')){const t0=performance.now();(function f(){renderAt(((performance.now()-t0)/1000)%DUR);requestAnimationFrame(f)})()}})()}
// tamaño de letra máximo para que todas las líneas entren en w px
const fit=(ls,w,fs)=>Math.min(fs,...ls.map(l=>fs*w/ancho(l,fs)));
const notaM=(x,y,r,o,c=K)=>`<g transform="translate(${x} ${y}) rotate(${r})" opacity="${o}"><path d="M14 0V-62L52 -74V-14" fill="none" stroke="${c}" stroke-width="11" stroke-linejoin="round"/><ellipse cx="0" cy="2" rx="18" ry="13" fill="${c}"/><ellipse cx="38" cy="-12" rx="18" ry="13" fill="${c}"/></g>`;
