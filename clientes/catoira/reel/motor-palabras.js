// Motor de los reels de Catoira atados a palabras (la lógica de guias/reels-que-enganchan.md, la misma del reel 01b).
// Cada reel es un HTML con su ilustración (<svg id="ill">) y window.REEL; este archivo arma el resto:
// fondo vivo, barrido en cada corte (desenfoque lateral), cámara que respira + empuje en las palabras clave, titulares
// que cambian en una palabra, subtítulos de 1–2 palabras y el cierre con el logo.
// REEL = { pal: 'audio/<reel>-palabras.json',
//   heads: [[palabra|[palabra,vez]|null, 'línea|línea *resaltado*', tamaño, señal?], …],
//   escenas: T => ({cortes:[0,…], cierre, golpes:[…], tt?:sacudón, …lo que use la ilustración}),
//   capOn: /^(palabras|en|color)/i, lab: 'Señal', ilus(t, ES, ce) }
const Q=new URLSearchParams(location.search);
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,b)=>C((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, out=x=>1-Math.pow(1-x,3), inn=x=>x*x*x, outB=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const sm=x=>x*x*(3-2*x);
const $=id=>document.getElementById(id);
// con largo 0 y punta redonda una línea se ve como un punto: oculta hasta que empieza a dibujarse
const draw=(el,p)=>{el.setAttribute('stroke-dasharray',`${p} 1`); el.style.visibility=p>.001?'visible':'hidden';};
const vis=(el,o)=>el.style.opacity=o;
// aparece con rebote desde su centro
const pop=(el,p,s0=.4)=>{el.style.transformBox='fill-box'; el.style.transformOrigin='center'; el.style.opacity=C(p*3); el.style.transform=`scale(${s0+(1-s0)*outB(C(p))})`;};
let W=[], ES, HEADS, CORTES, GOLPES, GR=[];
// el segundo de una palabra del guion (tal cual, con su puntuación); vez = qué aparición
const T=(p,vez=0)=>{const l=W.filter(w=>w.p===p); if(!l[vez]) throw new Error('no está la palabra '+p); return l[vez].ini-2/60;};

const headHTML=s=>{let em=false;return s.split('|').map(l=>l.split(' ').map(w=>{const o=w.startsWith('*'),c=w.endsWith('*');w=w.replace(/\*/g,'');if(o)em=true;
  const r=`<span class="w"${em?' style="color:var(--agua)"':''}>${w}</span>`;if(c)em=false;return r;}).join(' ')).join('<br>');};
const labHTML=n=>n?`${REEL.lab||'Señal'} ${n} de 3<i>${[1,2,3].map(k=>`<s${k<=n?' class="on"':''}></s>`).join('')}</i>`:'';
// subtítulos de 1–2 palabras: las de 1–2 letras van con la siguiente
const grupos=()=>{const g=[];for(let i=0;i<W.length;i++){const w=W[i],corta=w.p.replace(/[¿?¡!.,:;]/g,'').length<=2&&!/[.,?!:;]$/.test(w.p);
  if(corta&&i+1<W.length){g.push({t:w.p+' '+W[i+1].p,ini:w.ini});i++;}else g.push({t:w.p,ini:w.ini});}return g;};

// arma la página alrededor de la ilustración
(()=>{const st=document.querySelector('.story'), ill=$('ill');
  st.insertAdjacentHTML('afterbegin',`<svg width="0" height="0" style="position:absolute"><filter id="hb" x="-20%" y="-5%" width="140%" height="110%"><feGaussianBlur id="hbs" stdDeviation="0 0"/></filter></svg>
  <div id="bg"></div><div id="gridmask"><div id="grid"></div></div>
  <div id="whip" class="abs" style="inset:0"><div id="stage" class="abs" style="inset:0">
    <div id="lab" class="abs lab sn" style="left:80px;top:330px"></div>
    <div id="headOut" class="abs h" style="left:80px;top:390px;width:940px;opacity:0"></div>
    <div id="head" class="abs h" style="left:80px;top:390px;width:940px"></div>
    <div id="cams" class="abs" style="inset:0">
      <svg id="sym" class="abs" viewBox="20 -10 992 910" style="left:300px;top:420px;width:480px"></svg>
      <div id="nm" class="abs" style="left:80px;right:80px;top:930px;text-align:center"><div class="h" style="font-size:62px">A. Servicios Integrales<br><span style="color:var(--agua)">Catoira</span></div></div>
      <div id="zn" class="abs lab" style="left:0;right:0;top:1130px;text-align:center;color:var(--gris)">Montevideo · Ciudad de la Costa</div>
      <div id="cta" class="abs" style="left:0;right:0;top:1210px;text-align:center"><span class="pill"><svg viewBox="0 0 24 24"><path d="M8 17.2H6.6A2.6 2.6 0 0 1 4 14.6V6.8a2.6 2.6 0 0 1 2.6-2.6h10.8A2.6 2.6 0 0 1 20 6.8v7.8a2.6 2.6 0 0 1-2.6 2.6H12.4L8 20.6z"/></svg>Escribinos · 098 965 054</span></div>
    </div></div></div>
  <div id="cap" class="cap"></div>`);
  $('cams').prepend(ill);})();

window.renderAt=async function(t){
  // ---- fondo vivo
  const lx=60+12*Math.sin(t*.35), ly=24+6*Math.cos(t*.3);
  $('bg').style.background=`radial-gradient(64% 42% at ${lx}% ${ly}%,rgba(19,133,127,.48),rgba(19,133,127,.16) 46%,rgba(19,133,127,0) 76%),radial-gradient(75% 52% at ${14-4*Math.sin(t*.2)}% 104%,rgba(13,52,92,.95),rgba(13,52,92,.35) 50%,rgba(13,52,92,0) 78%),linear-gradient(180deg,#05202B,#04141C 58%,#030F15)`;
  $('grid').style.transform=`translate(${-t*9}px,${-t*14}px)`;
  $('gridmask').style.webkitMaskImage=`radial-gradient(78% 60% at ${lx}% ${ly}%,#000 0%,rgba(0,0,0,.4) 55%,transparent 88%)`;

  // ---- barrido en cada corte: la escena que sale acelera hacia la izquierda y la que entra frena desde la derecha
  // (velocidad continua en el corte); el desenfoque sigue a la velocidad: máximo justo en el corte
  let dx=0,bl=0; const B=.18;
  CORTES.forEach((c,i)=>{ if(!i) return; const d=t-c;
    if(d>-B&&d<0){const x=(d+B)/B; dx=-260*x*x; bl=42*x;} else if(d>=0&&d<B){const x=1-d/B; dx=260*x*x; bl=Math.max(bl,42*x);} });
  $('whip').style.transform=`translateX(${dx}px)`; $('hbs').setAttribute('stdDeviation',`${bl.toFixed(1)} 0`); $('whip').style.filter=bl>.5?'url(#hb)':'none';

  // ---- cámara continua (nunca salta): respira en ciclos de 7 s y en cada palabra clave se acerca un 4 % en 0,45 s
  let sc=1+.03*(.5-.5*Math.cos(2*Math.PI*t/7));
  GOLPES.forEach(g=>{ if(t>g){const a=out(C((t-g)/.45)); sc+=.04*a*Math.exp(-Math.max(0,t-g-.45)/1.8);} });
  const TT=ES.tt, sh=TT!=null&&t>=TT&&t<TT+.45?Math.pow(1-(t-TT)/.45,2):0;
  $('cams').style.transformOrigin=REEL.origen||'540px 1040px';
  $('cams').style.transform=`scale(${sc})`;
  $('stage').style.transform=sh?`translate(${sh*12*Math.sin((t-TT)*2*Math.PI*7)}px,${sh*8*Math.sin((t-TT)*2*Math.PI*9+1)}px)`:'none';

  // ---- titular (lo que cambia de golpe se decide con el tiempo del cuadro, no con el de cada instante del desenfoque)
  const tf=Math.round(t*60)/60;
  let h=null,hp=null; HEADS.forEach(x=>{ if(tf>=x.t){hp=h;h=x;} });
  const ce=tf>=ES.cierre, enCorte=x=>CORTES.some(c=>Math.abs(c-x)<.01);
  const ho=$('headOut');
  if(h && hp && !ce && !enCorte(h.t) && t<h.t+.16){ // cambio sin corte: el anterior sale rápido hacia arriba
    if(ho.dataset.k!==hp.s){ho.innerHTML=headHTML(hp.s); ho.style.fontSize=hp.fs+'px'; ho.dataset.k=hp.s;}
    const q=io(P(t,h.t,h.t+.13)); ho.style.opacity=1-q; ho.style.transform=`translateY(${-40*q}px)`; ho.style.filter=`blur(${8*q}px)`;
  } else ho.style.opacity=0;
  if(h && !ce){ if($('head').dataset.k!==h.s){ $('head').innerHTML=headHTML(h.s); $('head').style.fontSize=h.fs+'px'; $('head').dataset.k=h.s; $('lab').innerHTML=labHTML(h.lab); }
    const dly=enCorte(h.t)?0:.12; // el gancho ya está entero en el primer cuadro; los demás entran palabra por palabra
    [...$('head').querySelectorAll('.w')].forEach((w,i)=>{const p=h.t===0?1:out(P(t,h.t+dly+i*.035,h.t+dly+i*.035+.22)); w.style.opacity=p; w.style.transform=`translateY(${(1-p)*28}px) scale(${.94+.06*p})`;});
    vis($('lab'),h.lab?out(P(t,h.t,h.t+.2)):0); vis($('head'),1);
  } else { vis($('head'),0); vis($('lab'),0); }

  // ---- ilustración (hasta el cierre)
  vis($('ill'),ce?0:1);
  if(!ce) REEL.ilus(t,ES);

  // ---- cierre: el símbolo se arma rápido, nombre y botón
  const sp=[...$('sym').querySelectorAll('path')], TC=ES.cierre;
  sp.forEach((p,i)=>{const a=TC+i*.06,kk=out(P(t,a,a+.5));p.style.opacity=kk;p.style.transform=`translate(${(1-kk)*[-60,40,0,-40,80,0][i]}px,${(1-kk)*[60,40,-30,30,-50,-70][i]}px)`;});
  $('sym').style.filter=`drop-shadow(0 30px 60px rgba(0,0,0,.45)) drop-shadow(0 0 ${40*out(P(t,TC+.5,TC+1.2))}px rgba(95,208,193,.35))`;
  const fd=(id,a,dy=36)=>{const p=out(P(t,a,a+.35));$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-p)*dy}px)`;};
  ['sym','nm','zn','cta'].forEach(id=>$(id).style.visibility=ce?'visible':'hidden');
  fd('nm',TC+.3); fd('zn',TC+.45); fd('cta',T('098')-.1);
  $('cta').firstElementChild.style.transform=`scale(${1+.03*Math.sin((t-TC)*4)*P(t,T('098')+.3,T('098')+.6)})`;

  // ---- subtítulos de 1–2 palabras
  let cap=null; GR.forEach(x=>{ if(tf>=x.ini-.03) cap=x; });
  const fin=W[W.length-1].fin;
  if(cap && t<fin+.4){ $('cap').textContent=cap.t; const p=out(P(t,cap.ini-.03,cap.ini+.09)); $('cap').style.opacity=1; $('cap').style.transform=`translateY(${(1-p)*10}px) scale(${.94+.06*p})`;
    $('cap').classList.toggle('on',REEL.capOn.test(cap.t.replace(/[¿?¡!.,:;]/g,''))); }
  else $('cap').style.opacity=0;
};

Promise.all([fetch(REEL.pal).then(r=>r.json()),fetch('simbolo-limpio.json').then(r=>r.json())]).then(async([pal,j])=>{
  W=pal.palabras; window.DUR=W[W.length-1].fin+1.4;
  ES=REEL.escenas(T); CORTES=ES.cortes; GOLPES=ES.golpes.map(x=>x+2/60);
  HEADS=REEL.heads.map(([p,s,fs,lab])=>({t:p?(Array.isArray(p)?T(...p):T(p)):0,s,fs,lab}));
  GR=grupos();
  window.MBLUR=CORTES.slice(1).map(c=>[c-.19,c+.19]);
  if(REEL.setup) REEL.setup();
  const parts=j.d.split(/(?<=Z)\s*/).filter(Boolean);
  $('sym').innerHTML=`<defs><linearGradient id="sg" gradientUnits="userSpaceOnUse" x1="80" y1="846" x2="940" y2="70"><stop offset="0" stop-color="#3E8FE0"/><stop offset=".48" stop-color="#2FB3A5"/><stop offset="1" stop-color="#8FE8DB"/></linearGradient></defs>`+parts.map(d=>`<path fill="url(#sg)" d="${d}"/>`).join('');
  await document.fonts.ready;
  await window.renderAt(+(Q.get('t')||0));
  window.__ready=true;
}).catch(e=>window.__error=String(e));
