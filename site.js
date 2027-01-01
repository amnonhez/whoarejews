/* whoarejews.com: search, quiz, sharing, films, news. Works on every page; each part starts only if its element is there. */
{
const H=document.documentElement,L=H.lang,B=H.dataset.base||"/",X=H.dataset.x||"",U=window.UI||{},q=(s,r=document)=>r.querySelector(s),qa=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>"&#"+c.charCodeAt()+";"),el=h=>{const t=document.createElement("template");t.innerHTML=h.trim();return t.content.firstChild};
const loc=L==="ar"?"ar-u-nu-latn":L==="zh"?"zh-CN":L==="pt"?"pt-BR":L,safe=u=>/^https:\/\//.test(u)?esc(u):"#";
const day=d=>{const x=new Date(d+"T12:00:00Z");return isNaN(x)?esc(d):x.toLocaleDateString(loc,{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"})};
const site="https://whoarejews.com"+(L==="en"?"/":"/"+L+"/"),wa=t=>"https://wa.me/?text="+encodeURIComponent(t);
const calm=()=>matchMedia("(prefers-reduced-motion:reduce)").matches||H.classList.contains("acc");

/* news comes from /lang/news.js, which is updated every few days */
window.newsHtml=(n,lang,max)=>{const t=x=>x[lang]||x.en||["",""];return(n.items||[]).slice(0,max||99).map(x=>`<article><small>${day(x.date)}</small><${max?"h3":"h2"}>${esc(t(x)[0])}</${max?"h3":"h2"}>${max?"":`<p>${esc(t(x)[1])}</p>`}<a href="${safe(x.url)}" target="_blank" rel="noopener"><bdi>${esc(x.src)}</bdi></a></article>`).join("")};
window.factHtml=(n,lang)=>{const t=x=>x[lang]||x.en||["",""];return(n.facts||[]).map(x=>`<article><b>${esc(t(x)[0])}</b><p>${esc(t(x)[1])}</p><a href="${safe(x.url)}" target="_blank" rel="noopener"><bdi>${esc(x.src)}</bdi></a></article>`).join("")};
window.dayText=day;
const N=window.T&&T.news;if(N&&U.q){qa("[data-news]").forEach(e=>e.innerHTML=newsHtml(N,L,+e.dataset.news));qa("[data-facts]").forEach(e=>e.innerHTML=factHtml(N,L));qa("[data-updated]").forEach(e=>e.textContent=day(N.updated))}

/* remember the language the visitor picked */
qa("#langs a").forEach(a=>a.addEventListener("click",()=>{try{localStorage.setItem("lang",a.lang)}catch(e){}}));

/* search */
const inp=q("#find");
if(inp){const box=q("#found");let idx,load,cur="";
const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f\u0591-\u05c7\u064b-\u065f"'“”„«»״׳’‘`]/g,"").replace(/[أإآٱ]/g,"ا").replace(/ى/g,"ي").replace(/ς/g,"σ").toLocaleLowerCase();
const get=()=>load||=(window.IDX?Promise.resolve(window.IDX):fetch(B+"search/"+L+".json").then(r=>r.json())).then(a=>idx=a.map(x=>({t:x[0],u:x[1],h:x[2],b:x[3],nt:norm(x[0]),nh:norm(x[2]),nb:norm(x[3])}))).catch(()=>{load=null});
const cjk=/[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7a3]/;
const find=s=>{const w=norm(s).replace(/[?？!.,،؛:;；·。、()]/g," ").split(/\s+/).filter(x=>x&&(x.length>1||cjk.test(x)));if(!w.length)return[];const full=w.join(" ");
const sc=x=>{let hit=0,p=0;for(const k of w){const a=x.nh.includes(k),b=x.nt.includes(k),c=x.nb.includes(k);if(a||b||c)hit++;p+=(a?6:0)+(b?4:0)+(c?1:0)}if(x.nh.startsWith(full))p+=12;else if(x.nh.includes(full))p+=8;if(x.nt.includes(full))p+=5;if(w.length>1&&x.nb.includes(full))p+=5;if(!x.h)p+=x.nt.includes(full)?6:0;return[hit,p]};
const r=idx.map(x=>[x,...sc(x)]).filter(x=>x[1]),m=Math.max(0,...r.map(x=>x[1]));const per={};
return r.filter(x=>x[1]===m&&(m===w.length||m>=Math.ceil(w.length/2))).sort((a,b)=>b[2]-a[2]).filter(([x])=>{const p=x.u.split("#")[0];return(per[p]=(per[p]||0)+1)<4}).slice(0,8).map(x=>x[0])};
const snip=(x,s)=>{const w=norm(s).split(/\s+/).filter(Boolean)[0]||"",i=x.b.toLocaleLowerCase().indexOf(w);const n=cjk.test(x.b)?44:96;let a=i>n/2?x.b.indexOf(" ",i-n/2)+1:0;if(a<0||a>i)a=Math.max(0,i-10);return(a?"…":"")+x.b.slice(a,a+n).trim()+(x.b.length>a+n?"…":"")};
const show=async()=>{const s=inp.value.trim();cur=s;if(!s){box.hidden=true;return}await get();if(cur!==s||!idx)return;const r=find(s);
box.innerHTML=r.length?r.map(x=>{const[p,h]=x.u.split("#");return`<a href="${B}${p}${X}${h?"#"+h:""}"><b>${esc(x.h||x.t)}</b><span>${x.h?`<i>${esc(x.t)}</i> `:""}${esc(snip(x,s))}</span></a>`}).join(""):`<p>${U.noq}</p>`;box.hidden=false};
inp.addEventListener("focus",get);inp.addEventListener("input",show);
inp.form.addEventListener("submit",async e=>{e.preventDefault();await show();q("a",box)?.click()});
const shut=()=>{box.hidden=true};inp.form.addEventListener("keydown",e=>{if(e.key==="Escape"){shut();inp.focus()}if(e.key==="ArrowDown"||e.key==="ArrowUp"){const a=[inp,...qa("a",box)],i=a.indexOf(document.activeElement);const n=a[i+(e.key==="ArrowDown"?1:-1)];if(n){e.preventDefault();n.focus()}}});
box.addEventListener("click",e=>{if(e.target.closest("a"))shut()});
document.addEventListener("click",e=>{if(!inp.form.contains(e.target))shut()});inp.form.addEventListener("focusout",e=>{if(e.relatedTarget&&!inp.form.contains(e.relatedTarget))shut()})}

/* true-or-false quizzes */
qa("[data-quiz]").forEach(e=>{const z=U[e.dataset.quiz],n=z.i.length;let i=0,ans=[];
const draw=focus=>{const done=i>=n,a=ans[i],right=k=>ans[k]===z.i[k][1],s=z.i.filter((_,k)=>right(k)).length;
e.innerHTML=`<div class="qh"><${e.dataset.h}>${z.h}</${e.dataset.h}><span>${done?"":U.qof.replace("{i}",i+1).replace("{n}",n)}</span></div>
<div class="qb" aria-live="polite"><p class="qs">${done?z.score.replace("{s}",s).replace("{n}",n):z.i[i][0]}</p>${!done&&a!=null?`<p class="qe"><b>${right(i)?z.ok:z.no}</b> ${z.i[i][2]}</p>`:""}</div>
<div class="qr">${done?`<a class="b" target="_blank" rel="noopener" href="${wa(U.score.replace("{s}",s).replace("{n}",n)+"\n"+site+"quiz/")}">${U.wa}</a><button class="b o" data-k="again">${z.again}</button>`:a==null?`<button class="b" data-k="1">${z.t}</button><button class="b o" data-k="0">${z.f}</button>`:`<button class="b" data-k="next">${U.next}</button>`}</div>
<div class="qd" aria-hidden="true">${z.i.map((_,k)=>`<i class="${ans[k]==null?"":right(k)?"y":"x"}"></i>`).join("")}</div>`;
qa("button",e).forEach(b=>b.onclick=()=>{const k=b.dataset.k;if(k==="again"){i=0;ans=[]}else if(k==="next")i++;else ans[i]=+k;draw(1)});
if(focus)q(".qr :is(button,a)",e).focus({preventScroll:true})};draw()});

/* films open in a window over the page; without scripts the card is a link to the videos page */
const dlg=()=>{let d=q("#dlg");if(!d){d=el(`<dialog id="dlg"><button class="cx" aria-label="${U.close}">×</button><div></div></dialog>`);document.body.append(d);q(".cx",d).onclick=()=>d.close();d.addEventListener("click",e=>{if(e.target===d)d.close()});d.addEventListener("close",()=>{q("div",d).innerHTML=""})}return d};
qa("[data-film]").forEach(a=>a.addEventListener("click",e=>{if(e.ctrlKey||e.metaKey)return;e.preventDefault();const d=dlg(),[big,small]=a.dataset.film.split("|");q("div",d).innerHTML=`<video controls autoplay playsinline aria-label="${esc(a.dataset.t)}" src="${innerWidth<701&&small?small:big}"></video>`;d.showModal();q("video",d).play().catch(()=>{})}));

/* the card of the day */
const kit=q("#kit");
if(kit){const C=U.cards,col=["#b5122f","#1b47b8","#f7bd2c","#6a1b61","#0b1a45"],ink=c=>c==="#f7bd2c"?"#0b1a45":"#fff";let i=Math.floor(Date.now()/864e5)%C.length;
const face=q("#face"),url=()=>site+C[i][3];
const draw=()=>{const c=C[i],k=col[i%5];face.style.cssText=`--b:${k};--f:${ink(k)}`;face.innerHTML=`<em>${U.no}</em><h3>${c[0]}</h3><p>${c[2]}</p><small>${U.name} · <bdi>whoarejews.com</bdi></small>`;q("#k-wa").href=wa(U.no+": "+c[0]+"\n"+c[2]+"\n"+url())};
q("#k-next").onclick=()=>{i=(i+1)%C.length;draw()};
q("#k-dl").onclick=async()=>{const b=await paint(C[i],col[i%5],ink(col[i%5])),f=new File([b],"whoarejews-"+L+"-"+(i+1)+".png",{type:"image/png"});
if(matchMedia("(pointer:coarse)").matches&&navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});return}catch(e){if(e.name==="AbortError")return}}
const u=URL.createObjectURL(b),a=document.createElement("a");a.href=u;a.download=f.name;a.click();const d=dlg();q("div",d).innerHTML=`<img src="${u}" alt="${esc(C[i][0])}">`;d.showModal()};
const paint=async(c,bg,fg)=>{const fam=getComputedStyle(document.body).fontFamily,rtl=H.dir==="rtl",cv=document.createElement("canvas"),W=1080,HH=1350,P=84;cv.width=W;cv.height=HH;const g=cv.getContext("2d");await Promise.all([700,400].map(w=>document.fonts.load(`${w} 60px ${fam}`,c[0]+c[2]).catch(()=>{})));
g.fillStyle=bg;g.fillRect(0,0,W,HH);["#f7bd2c","#1b47b8","#6a1b61","#b5122f","#ffffff","#0b1a45"].filter(k=>k!==bg).forEach((k,j)=>{g.fillStyle=k;g.fillRect(W/5*j,HH-22,W/5+1,22)});
g.direction=rtl?"rtl":"ltr";g.textAlign=rtl?"right":"left";g.textBaseline="top";const x=rtl?W-P:P;
const wrap=(t,w,s)=>{g.font=`${w} ${s}px ${fam}`;const seg=/ja|zh/.test(L)?[...new Intl.Segmenter(L,{granularity:"word"}).segment(t)].map(y=>y.segment):t.split(/(?<= )/);const o=[];let l="";for(const k of seg){if(l&&g.measureText((l+k).trimEnd()).width>W-2*P&&!/^[、。，；：！？」』）]/.test(k)){o.push(l.trimEnd());l=k}else l+=k}o.push(l.trimEnd());return o};
let s=112,a;do{s-=6;a=wrap(c[0],700,s)}while((a.length*s*1.12>430||a.some(y=>g.measureText(y).width>W-2*P))&&s>54);
const room=HH-22-130-(P+96+a.length*s*1.12+56);let z=52,b;do{z-=2;b=wrap(c[2],400,z)}while(b.length*z*1.42>room&&z>24);
g.font=`700 38px ${fam}`;const tw=g.measureText(U.no).width+48;g.fillStyle=fg;g.fillRect(rtl?W-P-tw:P,P,tw,64);g.fillStyle=bg;g.fillText(U.no,rtl?x-24:x+24,P+13);g.fillStyle=fg;
let y=P+110;g.font=`700 ${s}px ${fam}`;for(const l of a){g.fillText(l,x,y);y+=s*1.12}y+=46;g.font=`400 ${z}px ${fam}`;for(const l of b){g.fillText(l,x,y);y+=z*1.42}
g.font=`700 34px ${fam}`;g.fillText(U.name,x,HH-110);g.textAlign=rtl?"left":"right";g.direction="ltr";g.fillText("whoarejews.com",rtl?P:W-P,HH-110);return new Promise(r=>cv.toBlob(r,"image/png"))};
draw();kit.hidden=false}

/* share this page */
qa("[data-copy]").forEach(b=>b.onclick=async()=>{const u=b.dataset.copy;if(navigator.share&&matchMedia("(pointer:coarse)").matches){try{await navigator.share({title:document.title,url:u});return}catch(e){if(e.name==="AbortError")return}}try{await navigator.clipboard.writeText(u);const o=b.textContent;b.textContent=U.copied;b.setAttribute("role","status");setTimeout(()=>{b.textContent=o;b.removeAttribute("role")},2000)}catch(e){b.textContent=u}});

/* glossary filter */
const gq=q("#gq");if(gq){gq.closest("form").onsubmit=e=>e.preventDefault();gq.closest("form").hidden=false;gq.oninput=()=>{const s=gq.value.trim().toLocaleLowerCase();let n=0;qa("#content dl>div").forEach(d=>{d.hidden=s&&!d.textContent.toLocaleLowerCase().includes(s);if(!d.hidden)n++});q("#gn").hidden=!!n}}

/* a link to something inside a closed section opens it */
const open=()=>{let e;try{e=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(x){}if(!e)return;let d=e.closest("details");if(d&&!d.open){d.open=true;e.scrollIntoView({block:"center"})}};
open();addEventListener("hashchange",open);qa("a.r").forEach(a=>a.addEventListener("click",()=>setTimeout(open)));
/* films that start by themselves, with sound. Browsers refuse sound before the visitor has touched the page; then the film starts silent and the sound comes with the first touch, click or key */
const au=qa("video[data-auto]");if(au.length){let hush=false,last=null;const vis=new Map(),held=new Set();
const lab=v=>{const b=v.parentElement.querySelector(".fb");if(!b)return;const[s,p]=qa("button",b);s.textContent=v.muted?U.son:U.soff;s.className=v.muted?"on":"";p.textContent=v.paused?U.pl:U.pa};
const go=async v=>{if(held.has(v)||calm())return;v.muted=hush;try{await v.play()}catch(e){if(e.name==="NotAllowedError"){v.muted=true;try{await v.play()}catch(x){}}}lab(v)};
const pick=()=>{let b=null,m=.35;for(const[v,r]of vis)if(r>m){m=r;b=v}if(b===last)return;if(last)last.pause();last=b;if(b)go(b)};
const io=new IntersectionObserver(x=>{x.forEach(y=>vis.set(y.target,y.intersectionRatio));pick()},{threshold:[0,.2,.4,.6,.8,1]});
au.forEach(v=>{v.removeAttribute("muted");["play","pause","volumechange"].forEach(k=>v.addEventListener(k,()=>lab(v)));const b=v.parentElement.querySelector(".fb");if(b){const[s,p]=qa("button",b);b.hidden=false;s.onclick=e=>{e.stopPropagation();v.muted=!v.muted;hush=v.muted;if(!v.muted&&v.paused){held.delete(v);v.play()}};p.onclick=()=>{if(v.paused){held.delete(v);last=v;go(v)}else{held.add(v);v.pause()}}}lab(v);io.observe(v)});
const wake=e=>{if(e.target.closest&&e.target.closest(".fb"))return off();if(!hush&&last&&!last.paused&&last.muted)last.muted=false;off()},off=()=>["click","touchend","keydown"].forEach(k=>removeEventListener(k,wake,true));["click","touchend","keydown"].forEach(k=>addEventListener(k,wake,true));
document.addEventListener("click",e=>{if(e.target.closest("[data-film]")&&last){last.pause();last=null;vis.clear()}})}
const stop=()=>{if(calm())qa("video").forEach(v=>v.pause())};addEventListener("acc",stop);

/* visit counter: totals only, no identifiers. Does not run on test copies, for robots, or when the browser asks not to be counted */
if(location.hostname==="whoarejews.com"&&!navigator.webdriver&&!navigator.globalPrivacyControl&&navigator.doNotTrack!=="1"&&!/bot|crawl|spider|slurp|preview|headless|lighthouse/i.test(navigator.userAgent)&&q("main")&&q("#langs")){
const go=()=>{const NS="t2k-9m4xq7",hit=k=>{const i=new Image;i.referrerPolicy="no-referrer";i.src=`https://abacus.jasoncameron.dev/hit/${NS}/${k.replace(/[^\w.-]/g,".").slice(0,64)}/shield`};
const d=new Date().toLocaleDateString("en-CA",{timeZone:"Asia/Jerusalem"});let first=true;try{first=localStorage.getItem("day")!==d;localStorage.setItem("day",d)}catch(e){}
const p=location.pathname.split("/").filter(x=>x&&x!==L).join(".")||"home";hit("v-"+d);hit("p-"+p);
if(first){const r=document.referrer,u=navigator.userAgent;let h="";try{h=r?new URL(r).hostname:""}catch(e){}
const s=/Instagram/.test(u)||/instagram/.test(h)?"instagram":/FBAN|FBAV/.test(u)||/facebook/.test(h)?"facebook":/whatsapp/.test(h)?"whatsapp":/threads/.test(h)?"threads":/google/.test(h)?"google":/bing|duckduckgo|yahoo|yandex/.test(h)?"search":/^t\.co$|twitter|(^|\.)x\.com/.test(h)?"x":/linkedin/.test(h)?"linkedin":/youtu/.test(h)?"youtube":/tiktok/.test(h)?"tiktok":h&&h!==location.hostname?"other":"direct";
let z="";try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||""}catch(e){}
hit("u-"+d);hit("s-"+s);hit("sd-"+s+"-"+d);hit("l-"+L);if(z)hit("z-"+z)}};
document.prerendering?document.addEventListener("prerenderingchange",go,{once:true}):go()}
}
