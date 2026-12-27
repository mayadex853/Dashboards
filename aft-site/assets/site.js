/* Actor's Fast Track — small, dependency-free behaviors */
(function(){
  var d=document, de=d.documentElement;
  de.classList.remove('no-js');

  // nav: solid after scroll
  var nav=d.querySelector('.nav');
  function onScroll(){ if(nav) nav.classList.toggle('solid', window.scrollY>24); }
  onScroll(); window.addEventListener('scroll',onScroll,{passive:true});

  // mobile drawer
  var b=d.querySelector('.burger'), dr=d.querySelector('.drawer');
  if(b&&dr){
    function set(o){ b.setAttribute('aria-expanded',o); dr.classList.toggle('open',o); d.body.style.overflow=o?'hidden':''; }
    b.addEventListener('click',function(){ set(b.getAttribute('aria-expanded')!=='true'); });
    dr.addEventListener('click',function(e){ if(e.target.closest('a')) set(false); });
    d.addEventListener('keydown',function(e){ if(e.key==='Escape') set(false); });
  }

  // scroll reveal
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); },{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){ io.observe(el); });
  } else { rv.forEach(function(el){ el.classList.add('in'); }); }

  // subtle portrait parallax (skipped for reduced motion)
  var pf=d.querySelector('.portrait .frame');
  if(pf && !window.matchMedia('(prefers-reduced-motion:reduce)').matches){
    var ticking=false;
    window.addEventListener('scroll',function(){
      if(ticking) return; ticking=true;
      requestAnimationFrame(function(){ var y=Math.min(window.scrollY,700); pf.style.transform='translateY('+(y*0.06)+'px)'; ticking=false; });
    },{passive:true});
  }

  // marquee rows: duplicate children once so the loop is seamless
  [].slice.call(d.querySelectorAll('[data-loop]')).forEach(function(tr){
    var kids=[].slice.call(tr.children);
    kids.forEach(function(k){ var c=k.cloneNode(true); c.setAttribute('aria-hidden','true'); c.tabIndex=-1; tr.appendChild(c); });
  });

  // poster images that fail to load fall back to a styled title card
  [].slice.call(d.querySelectorAll('.pc img')).forEach(function(img){
    img.addEventListener('error',function(){ var p=img.closest('.pc'); if(p) p.classList.add('card'), img.remove(); });
  });
})();
