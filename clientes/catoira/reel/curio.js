// curio.js: motor de los reels de curiosidades (r13-r15). Va después de humor.js.
// Retención: guias/reels-que-enganchan.md, más las skills instaladas el 30/12 (.claude/skills):
//  - hyperframes: gancho ya en el cuadro 0, texto dentro de la zona segura (y 288-1248), subtítulos de 2-3 palabras que cortan
//    en pausas, 3-4 tipos de transición con motivo (barrido de 0,22 s con desenfoque, iris, corte con asentado), títulos quietos.
//  - motion-design: entradas que desaceleran con rebote (personalidad "Playful"), salidas más cortas, tres capas de movimiento.
const AMA='#FFD93B', TEAL='#13857F', ROJO='#E5484D', VERDE='#5BB85C';
const eo=p=>p>=1?1:1-Math.pow(2,-10*p);                // expo.out: llega rápido y aterriza largo
const limpia=w=>w.toLowerCase().replace(/[¿¡?!.,:…]/g,'');
const zoomG=(t,ts,a=.1)=>ts.reduce((z,g)=>z*(1+a*eo(pr(t,g-.03,g+.09))),1);   // acercón de golpe en la palabra

// ---------- subtítulos: 1-3 palabras; las cortas (y, de, las, una, que…) se pegan a la siguiente
const PEGA=new Set(['las','los','una','unos','unas','que','por','con','del','sin','les','sus','mil']);
const corto=w=>{const l=limpia(w);return l.length<=2||PEGA.has(l)};
function grupos(PAL){
  const G=[]; let g=null;
  PAL.forEach(([a,b,w],i)=>{
    if(!g){g={a,b,ws:[]};G.push(g)} g.ws.push(w); g.b=b;
    const sig=PAL[i+1], fin=/[.,:?!]$/.test(w), pausa=!sig||sig[0]-b>.16, n=g.ws.filter(x=>!corto(x)).length, ch=g.ws.join(' ').length;
    if(fin||pausa||(!corto(w)&&(n>=2||ch>=6||(sig&&corto(sig[2]))))) g=null });
  G.forEach((g,i)=>g.c=G[i+1]?Math.min(G[i+1].a-.04,g.b+.7):g.b+.5); return G}
function subs(t,G,{y=1214,hl=[],fs=88,no=[]}={}){
  const g=G.find(g=>t>=g.a-.05&&t<g.c); if(!g||no.some(([a,b])=>g.a>=a&&g.a<b))return'';
  const ws=g.ws.map(w=>w.replace(/\.\.\.$|[.,:]$/,'').toUpperCase()), f=fit([ws.join(' ')],880,fs), s=lerp(.84,1,back(pr(t,g.a-.05,g.a+.08)));
  const sp=ws.map(w=>`<tspan fill="${hl.includes(limpia(w))?AMA:'#fff'}">${w}</tspan>`).join(' ');
  return `<g transform="translate(540 ${y}) scale(${s})"><text y="8" font-size="${f}" text-anchor="middle" fill="${K}" stroke="${K}" stroke-width="${f*.2}" stroke-linejoin="round" opacity=".35">${ws.join(' ')}</text><text font-size="${f}" text-anchor="middle" stroke="${K}" stroke-width="${f*.17}" stroke-linejoin="round" paint-order="stroke">${sp}</text></g>`}

// ---------- cabecera fija: la pregunta del video arriba, quieta desde el cuadro 0 (*palabra* va en color)
function cabecera(num,lineas,col=ROJO){
  const fs=Math.min(64,...lineas.map(l=>64*840/ancho(l.replace(/\*/g,''),64))), h=lineas.length*fs*1.13+62, y0=322;
  const tx=lineas.map((l,j)=>`<text x="540" y="${y0+46+fs*.82+j*fs*1.13}" font-size="${fs}" text-anchor="middle" fill="${K}">${l.replace(/\*([^*]+)\*/g,`<tspan fill="${col}">$1</tspan>`)}</text>`).join('');
  const bt=`CURIOSIDADES DE TU CASA · #${num}`, bw=ancho(bt,30)+70;
  return `<rect x="62" y="${y0+10}" width="956" height="${h}" rx="38" fill="${K}" opacity=".3"/><rect x="62" y="${y0}" width="956" height="${h}" rx="38" fill="#fff" ${ST}/>${tx}<rect x="${540-bw/2}" y="${y0-30}" width="${bw}" height="60" rx="30" fill="${AMA}" ${ST}/><text x="540" y="${y0+11}" font-size="30" text-anchor="middle" fill="${K}" letter-spacing="1">${bt}</text>`}

// ---------- montaje: planos [{t0, tr:'whip'|'whipV'|'iris'|'corte', o:[x,y] del iris, dib:(tl,t)=>svg}]
function montaje(t,P){
  let i=0; for(let k=1;k<P.length;k++) if(t>=P[k].t0) i=k;
  const p=P[i], n=P[i+1], H=.11, L=560, d=(q,tl)=>q.dib(tl,t);
  const mueve=(svg,dx,dy,b)=>`<defs><filter id="mb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="${dy?0:b} ${dy?b:0}"/></filter></defs><g transform="translate(${dx} ${dy})" ${b>.6?'filter="url(#mb)"':''}>${svg}</g>`;
  // salida de un barrido: el plano acelera hacia afuera
  if(n&&(n.tr=='whip'||n.tr=='whipV')&&t>=n.t0-H){const u=pr(t,n.t0-H,n.t0),dd=-L*u*u;return n.tr=='whip'?mueve(d(p,t-p.t0),dd,0,30*u):mueve(d(p,t-p.t0),0,dd,30*u)}
  let w=d(p,t-p.t0);
  if(n&&n.tr=='corte'&&t>=n.t0-.1) w+=`<rect width="1080" height="1920" fill="#000" opacity=".4"/>`;   // pestañeo antes del corte
  const tl=t-p.t0;
  if((p.tr=='whip'||p.tr=='whipV')&&tl<H){const v=pr(tl,0,H),dd=L*(1-v)*(1-v);return p.tr=='whip'?mueve(w,dd,0,30*(1-v)):mueve(w,0,dd,30*(1-v))}
  if(p.tr=='corte'&&tl<.32){const z=lerp(1.07,1,eo(tl/.32));return `<g transform="translate(540 960) scale(${z}) translate(-540 -960)">${w}</g>`}
  if(p.tr=='iris'&&tl<.34&&i>0){const r=1500*eo(tl/.34),[ox,oy]=p.o||[540,860],q=P[i-1];
    return `${d(q,t-q.t0)}<defs><clipPath id="ci"><circle cx="${ox}" cy="${oy}" r="${r}"/></clipPath></defs><g clip-path="url(#ci)">${w}</g><circle cx="${ox}" cy="${oy}" r="${r}" fill="none" stroke="${K}" stroke-width="26"/><circle cx="${ox}" cy="${oy}" r="${r}" fill="none" stroke="${AMA}" stroke-width="12"/>`}
  return w}
// cámara de cada plano: empuje lento + acercones de golpe en palabras (tiempos absolutos)
const camP=(t,tl,{z0=1,z1=1.06,d=3,c=[540,860],g=[],a=.1}={})=>`translate(${c[0]} ${c[1]}) scale(${lerp(z0,z1,io(cl(tl/d)))*zoomG(t,g,a)}) translate(${-c[0]} ${-c[1]})`;
// entra con rebote (escala desde 0) en t0
const pop=(t,t0,x,y,svg,s=1,r=0)=>t<t0?'':G(x,y,s*back(pr(t,t0,t0+.3)),r,svg);
// cada fondo con su propio id: en el iris se dibujan dos planos a la vez y un id repetido pinta el plano nuevo con el degradé del viejo
const fondo=(c1,c2,cy=860)=>{const id='fg'+(c1+c2).replace(/#/g,'')+cy;return `<defs><radialGradient id="${id}" cx="540" cy="${cy}" r="1250" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`};
// rayos de historieta que giran despacio (capa de ambiente)
function rayos(t,cx,cy,c,op=.18,n=16){let d='';for(let k=0;k<n;k++){const a=(k/n)*6.283+t*.12,b=a+3.1416/n;d+=`M${cx} ${cy}L${cx+2400*Math.cos(a)} ${cy+2400*Math.sin(a)}L${cx+2400*Math.cos(b)} ${cy+2400*Math.sin(b)}Z`}return `<path d="${d}" fill="${c}" opacity="${op}"/>`}

// ---------- seguinos (mismo pill que el cierre de los reels de humor)
function seguinos(t,t0,y=1150){if(t<t0)return'';const a=back(pr(t,t0,t0+.35));return `<g transform="translate(540 ${y}) scale(${a})"><rect x="-450" y="-80" width="900" height="176" rx="88" fill="${K}" opacity=".3"/><rect x="-450" y="-88" width="900" height="176" rx="88" fill="#fff" ${ST}/><image href="img/r06-simbolo.png" x="-412" y="-58" width="116" height="116"/><text x="-268" y="-12" font-size="36" fill="${TEAL}" letter-spacing="0">SEGUINOS PARA MÁS</text><text x="-268" y="42" font-size="49" fill="${K}">@a.servicios.integrales</text></g>`}
// tercio inferior con nombre (entra de costado, sale más rápido)
function nombre(t,a,b,txt,sub,y=1330){const e=eo(pr(t,a,a+.35))*(1-pr(t,b-.18,b)**2);if(e<=0)return'';const w=Math.max(ancho(txt,52),ancho(sub||'',30))+90;
  return `<g transform="translate(${-w-40+(w+110)*e} ${y})"><rect x="0" y="0" width="${w}" height="${sub?130:96}" rx="18" fill="${K}"/><rect x="0" y="0" width="16" height="${sub?130:96}" rx="6" fill="${AMA}"/><text x="44" y="64" font-size="52" fill="#fff">${txt}</text>${sub?`<text x="44" y="108" font-size="30" fill="${AMA}" letter-spacing="2">${sub}</text>`:''}</g>`}
// sello que golpea (años, "MITO")
function sello(t,t0,x,y,txt,col=ROJO,r=-8,fs=150){if(t<t0)return'';const p=pr(t,t0,t0+.16),s=lerp(2.3,1,p*p)+bounce(t,t0+.16,.05,3,8),w=ancho(txt,fs)+90,h=fs*1.1;
  return `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" opacity="${cl(p*3)}"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="22" fill="#fff" fill-opacity=".9" stroke="${col}" stroke-width="16"/><rect x="${-w/2+16}" y="${-h/2+16}" width="${w-32}" height="${h-32}" rx="12" fill="none" stroke="${col}" stroke-width="5"/><text y="${fs*.36}" font-size="${fs}" text-anchor="middle" fill="${col}">${txt}</text></g>`}
// contador de años
const contador=(t,a,b,n0,n1)=>Math.round(lerp(n0,n1,io(pr(t,a,b))));
// hoja de calendario con el año
function calendario(t,x,y,s,txt,flip=0){return G(x,y,s,0,`<rect x="-190" y="-150" width="380" height="330" rx="26" fill="${K}" opacity=".25" transform="translate(12 14)"/><rect x="-190" y="-150" width="380" height="330" rx="26" fill="#fff" ${ST}/><path d="M-190 -60V-124Q-190 -150 -164 -150H164Q190 -150 190 -124V-60Z" fill="${ROJO}" ${ST}/>${[-110,110].map(a=>`<rect x="${a-12}" y="-182" width="24" height="64" rx="12" fill="#9AA3B5" ${ST}/>`).join('')}<text y="110" font-size="${fit([txt],330,150)}" text-anchor="middle" fill="${K}">${txt}</text>${flip>0?`<path d="M-190 ${-60+240*flip}H190V-60H-190Z" fill="#E9ECF2" ${ST} opacity="${1-flip*.3}"/>`:''}`)}
const flecha=(x1,y1,x2,y2,c,w=16)=>{const a=Math.atan2(y2-y1,x2-x1),hx=x2-34*Math.cos(a),hy=y2-34*Math.sin(a);return `<path d="M${x1} ${y1}L${hx} ${hy}" stroke="${K}" stroke-width="${w+14}" stroke-linecap="round"/><path d="M${x1} ${y1}L${hx} ${hy}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/><path d="M${x2} ${y2}L${hx+30*Math.cos(a+1.9)} ${hy+30*Math.sin(a+1.9)}L${hx+30*Math.cos(a-1.9)} ${hy+30*Math.sin(a-1.9)}Z" fill="${c}" ${ST}/>`};
// vapor: hilos ondulados que suben y se desvanecen
function vapor(t,x,y,n=3,h=220,op=.85,c='#fff'){let w='';for(let k=0;k<n;k++){const u=(t*.9+k/n)%1,yy=y-u*h,xx=x+(k-(n-1)/2)*46;let d=`M${xx} ${yy}`;for(let j=1;j<=6;j++)d+=`Q${xx+(j%2?22:-22)} ${yy-j*16+8} ${xx} ${yy-j*16}`;w+=`<path d="${d}" fill="none" stroke="${c}" stroke-width="13" stroke-linecap="round" opacity="${op*Math.sin(Math.PI*u)}"/>`}return w}
// olor: nubecitas verdes onduladas que suben
function olor(t,x,y,s=1,n=3,h=300,fase=0){let w='';for(let k=0;k<n;k++){const u=(t*.55+k/n+fase)%1,yy=y-u*h*s,xx=x+(k-(n-1)/2)*70*s+Math.sin(t*3+k*2)*14*s;let d=`M${xx} ${yy}`;for(let j=1;j<=5;j++)d+=`Q${xx+(j%2?30:-30)*s} ${yy-(j*26-13)*s} ${xx} ${yy-j*26*s}`;const o=Math.sin(Math.PI*u);w+=`<path d="${d}" fill="none" stroke="${K}" stroke-width="${30*s}" stroke-linecap="round" opacity="${o}"/><path d="${d}" fill="none" stroke="#8CCB3F" stroke-width="${16*s}" stroke-linecap="round" opacity="${o}"/>`}return w}
// moscas que dan vueltas
function moscas(t,cx,cy,r=120,n=3){let w='';for(let k=0;k<n;k++){const a=t*(2.2+k*.5)+k*2.1,x=cx+Math.cos(a)*r*(1+.3*Math.sin(t*1.7+k)),y=cy+Math.sin(a*1.3)*r*.55,al=Math.abs(Math.sin(t*40+k))*16+6;
  w+=`<g transform="translate(${x} ${y})"><ellipse cx="-8" cy="-12" rx="11" ry="${al}" fill="#fff" fill-opacity=".8" stroke="${K}" stroke-width="4" transform="rotate(-30)"/><ellipse cx="8" cy="-12" rx="11" ry="${al}" fill="#fff" fill-opacity=".8" stroke="${K}" stroke-width="4" transform="rotate(30)"/><ellipse cx="0" cy="0" rx="15" ry="11" fill="${K}"/></g>`}return w}
// lamparita (on 0..1)
function lampara(x,y,s,on){const r=on>0?`<g opacity="${on}">${[...Array(10)].map((_,k)=>{const a=k*.628;return `<path d="M${Math.cos(a)*120} ${-40+Math.sin(a)*120}L${Math.cos(a)*165} ${-40+Math.sin(a)*165}" stroke="${AMA}" stroke-width="16" stroke-linecap="round"/>`}).join('')}</g><circle cx="0" cy="-40" r="${110*on}" fill="${AMA}" opacity=".35"/>`:'';
  return G(x,y,s,0,`${r}<path d="M-38 30Q-40 0 -60 -24Q-84 -60 -70 -100Q-50 -146 0 -148Q50 -146 70 -100Q84 -60 60 -24Q40 0 38 30Z" fill="${on>.5?'#FFF3A6':'#E9EEF3'}" ${ST}/><path d="M-22 10Q-20 -40 0 -60Q20 -40 22 10" fill="none" stroke="${on>.5?'#E8A400':'#9AA3B5'}" stroke-width="7"/><rect x="-40" y="30" width="80" height="22" rx="8" fill="#9AA3B5" ${ST}/><rect x="-36" y="52" width="72" height="22" rx="8" fill="#9AA3B5" ${ST}/><path d="M-18 74H18L8 92H-8Z" fill="${K}"/>`)}
// boca de la pileta vista de arriba con remolino (dir 1 antihorario, -1 horario)
function remolino(t,x,y,r,dir,vel=1.6){let w=`<circle cx="0" cy="0" r="${r}" fill="${AGUA}"/>`;
  for(let k=0;k<4;k++){let d='';const a0=dir*t*vel*-1+k*1.5708;for(let j=0;j<=40;j++){const q=j/40,rr=r*(1-q*.86),a=a0+dir*-1*q*4.2;d+=(j?'L':'M')+(rr*Math.cos(a)).toFixed(1)+' '+(rr*Math.sin(a)).toFixed(1)}w+=`<path d="${d}" fill="none" stroke="${AGUA2}" stroke-width="${r*.09}" stroke-linecap="round"/>`}
  return G(x,y,1,0,`${w}<circle r="${r*.18}" fill="${K}"/><circle r="${r*.18}" fill="none" stroke="#9AA3B5" stroke-width="10"/><path d="M${-r*.12} 0H${r*.12}M0 ${-r*.12}V${r*.12}" stroke="#9AA3B5" stroke-width="7"/><circle r="${r}" fill="none" ${ST}/>`)}
// flecha curva que gira alrededor (sentido del remolino)
function giro(t,x,y,r,dir,c=AMA){const a0=-t*2.4*dir,a1=a0+dir*-1*4.4;let d='';for(let j=0;j<=24;j++){const a=a0+(a1-a0)*j/24;d+=(j?'L':'M')+(x+r*Math.cos(a)).toFixed(1)+' '+(y+r*Math.sin(a)).toFixed(1)}
  const hx=x+r*Math.cos(a1),hy=y+r*Math.sin(a1),ta=a1+dir*-1*1.5708,p=(k,s)=>`${hx+s*Math.cos(ta+k)} ${hy+s*Math.sin(ta+k)}`;
  return `<path d="${d}" fill="none" stroke="${K}" stroke-width="30" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="16" stroke-linecap="round"/><path d="M${p(0,40)}L${p(2.3,30)}L${p(-2.3,30)}Z" fill="${c}" ${ST}/>`}
// botones de votación del final
function voto(t,t0,x,y,txt,c,s=1){return pop(t,t0,x,y,`<rect x="-200" y="-74" width="400" height="148" rx="40" fill="${K}" transform="translate(0 12)" opacity=".35"/><rect x="-200" y="-74" width="400" height="148" rx="40" fill="${c}" ${ST}/><text y="24" font-size="${fit([txt],330,70)}" text-anchor="middle" fill="#fff" stroke="${K}" stroke-width="10" paint-order="stroke" stroke-linejoin="round">${txt}</text>`,s)}
// película vieja: tinte sepia, viñeta y rayas que titilan (para los años de antes)
const peliVieja=t=>{let w=`<rect width="1080" height="1920" fill="#7A4E1E" opacity=".13"/><defs><radialGradient id="vi" cx="540" cy="900" r="1100" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2A1A08" stop-opacity=".55"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#vi)"/>`;
  const f=Math.floor(t*12);for(let k=0;k<3;k++){const x=rnd(f*3+k)*1080;w+=`<path d="M${x} 0V1920" stroke="#3A2A10" stroke-width="${2+rnd(f+k)*3}" opacity="${.12+rnd(f*7+k)*.18}"/>`}return w};
// etiqueta en cápsula de color (con ícono opcional a la izquierda)
function etiqueta(t,t0,x,y,txt,c,ic){return pop(t,t0,x,y,`<rect x="${-ancho(txt,54)/2-74}" y="-50" width="${ancho(txt,54)+148}" height="100" rx="50" fill="${c}" ${ST}/>${ic}<text x="34" y="19" font-size="54" text-anchor="middle" fill="#fff" stroke="${K}" stroke-width="9" paint-order="stroke" stroke-linejoin="round">${txt}</text>`)}
