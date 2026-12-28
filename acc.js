(()=>{const L={he:["הנגשה","ביטול הנגשה"],en:["Accessibility","Turn off accessibility"],ar:["تسهيل الوصول","إيقاف تسهيل الوصول"],es:["Accesibilidad","Quitar accesibilidad"],zh:["无障碍","关闭无障碍"],fr:["Accessibilité","Désactiver l’accessibilité"],pt:["Acessibilidade","Desativar acessibilidade"],it:["Accessibilità","Disattiva accessibilità"],el:["Προσβασιμότητα","Απενεργοποίηση προσβασιμότητας"],ja:["アクセシビリティ","アクセシビリティを解除"],ko:["접근성","접근성 끄기"]};
const h=document.documentElement;let on=false;try{on=localStorage.getItem("acc")==="1"}catch(e){}
h.classList.toggle("acc",on);
const start=()=>{const b=document.createElement("button");b.id="acc";b.type="button";
const lab=()=>{const t=(L[h.lang]||L.en)[on?1:0];b.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="4" r="1.8" fill="currentColor"/><path d="M4.5 8.5 12 10l7.5-1.5M12 10v5M12 15l-3.5 6.5M12 15l3.5 6.5"/></svg><span>'+t+'</span>'};
b.onclick=()=>{on=!on;h.classList.toggle("acc",on);try{localStorage.setItem("acc",on?"1":"0")}catch(e){}lab();dispatchEvent(new Event("acc"))};
lab();const k=document.getElementById("skip");if(k)k.after(b);else document.body.prepend(b);new MutationObserver(lab).observe(h,{attributes:true,attributeFilter:["lang"]})};
document.readyState==="loading"?addEventListener("DOMContentLoaded",start):start()})();
/* share links: native share sheet on phones, copy elsewhere; without scripts it stays a plain link */
addEventListener("click",async e=>{const a=e.target.closest&&e.target.closest("a.shr");if(!a||e.ctrlKey||e.metaKey)return;e.preventDefault();const d={title:a.dataset.t,text:a.dataset.t,url:a.href};
if(navigator.share&&matchMedia("(pointer:coarse)").matches){try{await navigator.share(d);return}catch(x){if(x.name==="AbortError")return}}
try{await navigator.clipboard.writeText(a.dataset.t+"\n"+a.href);const o=a.textContent;a.textContent=({he:"הקישור הועתק",en:"Link copied",ar:"نُسخ الرابط",es:"Enlace copiado",zh:"链接已复制",fr:"Lien copié",pt:"Link copiado",it:"Link copiato",el:"Ο σύνδεσμος αντιγράφηκε",ja:"リンクをコピーしました",ko:"링크를 복사했습니다"})[document.documentElement.lang]||"Link copied";a.setAttribute("role","status");setTimeout(()=>{a.textContent=o;a.removeAttribute("role")},2000)}catch(x){location.href=a.href}});
