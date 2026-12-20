(()=>{'use strict';
let lang='tr';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
// menu chips
const chips=$$('.chip'),cats=$$('.cat');
function show(v){const veg=v==='vegan';chips.forEach(c=>{const on=c.dataset.cat===v;c.classList.toggle('on',on);c.setAttribute('aria-pressed',on)});$('.vnote').hidden=!veg;cats.forEach(s=>{const lis=[...s.querySelectorAll('li')];lis.forEach(li=>li.hidden=veg&&!li.dataset.v);s.hidden=veg?!lis.some(li=>li.dataset.v):(v!=='all'&&s.dataset.i!==v)})}
chips.forEach(c=>c.addEventListener('click',()=>{show(c.dataset.cat);const m=$('#menu .chips');if(m.getBoundingClientRect().top<70)$('#menu .cats').scrollIntoView({block:'start'});c.scrollIntoView({inline:'nearest',block:'nearest'})}));
// open status (Istanbul time)
function status(){const el=$('#open-status');if(!el)return;let h,m;try{const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Istanbul',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());h=+p.find(x=>x.type==='hour').value;m=+p.find(x=>x.type==='minute').value}catch(e){return}
const t=h*60+m,open=t>=480&&t<1230;el.parentElement.classList.toggle('open',open);
el.textContent=open?(lang==='tr'?'Şu an açık · 20.30’a kadar':'Open now · until 20:30'):(lang==='tr'?'Şu an kapalı · 08.00’de açılıyor':'Closed now · opens 08:00')}
status();setInterval(status,60000);
// header shadow + active nav
const hd=$('header');addEventListener('scroll',()=>hd.classList.toggle('scrolled',scrollY>10),{passive:true});
const links=$$('nav a');
if('IntersectionObserver' in window){
 const navObs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-45% 0px -50% 0px'});
 $$('main>section[id]').forEach(s=>navObs.observe(s));
 const rev=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rev.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 $$('.head,.ev,.pet-cards li,.guests figure,.cats-duo figure,.quotes figure,.card,.feature,.drinks li,.facts li,.gallery figure,.visit dl,.map').forEach(el=>{el.classList.add('reveal');rev.observe(el)});
}
// language
const btn=$('#language');
btn.addEventListener('click',()=>{lang=lang==='tr'?'en':'tr';document.documentElement.lang=lang;
$$('[data-tr]').forEach(el=>{el.textContent=el.dataset[lang]});
$$('[data-alt-tr]').forEach(el=>el.alt=el.getAttribute('data-alt-'+lang));
$$('[data-label-tr]').forEach(el=>el.setAttribute('aria-label',el.getAttribute('data-label-'+lang)));
$$('[data-title-tr]').forEach(el=>el.title=el.getAttribute('data-title-'+lang));
btn.textContent=lang==='tr'?'EN':'TR';btn.lang=lang==='tr'?'en':'tr';btn.setAttribute('aria-label',lang==='tr'?'Switch to English':'Türkçeye geç');
document.title=lang==='tr'?'Sis&Bros Cihangir | Cihangir Kafe, Kahve ve Kahvaltı':'Sis&Bros Cihangir | Coffee & Breakfast in Istanbul';status()});
const hv=$('#hero-video');if(hv&&matchMedia('(prefers-reduced-motion: reduce)').matches){hv.removeAttribute('autoplay');hv.pause()}
const y=$('#year');if(y)y.textContent=new Date().getFullYear();
})();
