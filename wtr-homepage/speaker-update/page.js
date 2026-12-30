function spuInit(root){
  if(!root||root.__spu)return;root.__spu=1;
  var nav=root.querySelector('#sp-nav');

  function go(id){
    var t=document.getElementById(id);if(!t)return;
    var off=(nav?nav.getBoundingClientRect().height:0)+16;
    window.scrollTo({top:t.getBoundingClientRect().top+window.pageYOffset-off,behavior:'smooth'});
  }
  root.addEventListener('click',function(e){
    var a=e.target.closest('a[data-go]');if(!a)return;
    var id=(a.getAttribute('href')||'').replace('#','');if(!id)return;
    e.preventDefault();go(id);
  });

  /* nav goes solid once you scroll past the top */
  function onScroll(){if(nav)nav.classList.toggle('solid',window.pageYOffset>40);}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();

  /* talks browser: tabs, arrows, counter, swipe */
  var track=root.querySelector('#sp-track'),talks=[].slice.call(root.querySelectorAll('.sp-talk')),
      tabs=[].slice.call(root.querySelectorAll('.sp-tabs button')),arrs=root.querySelectorAll('.sp-arr'),
      count=root.querySelector('.sp-count'),cur=0;
  function mark(i){
    cur=i;
    talks.forEach(function(t,j){t.classList.toggle('on',j===i);});
    tabs.forEach(function(b,j){b.classList.toggle('on',j===i);b.setAttribute('aria-selected',j===i?'true':'false');});
    if(count)count.textContent=(i+1)+' / '+talks.length;
    if(arrs[0])arrs[0].disabled=i===0;
    if(arrs[1])arrs[1].disabled=i===talks.length-1;
  }
  function show(i){
    i=Math.max(0,Math.min(talks.length-1,i));
    var t=talks[i];if(!track||!t)return;
    track.scrollTo({left:t.offsetLeft-(track.clientWidth-t.offsetWidth)/2,behavior:'smooth'});
    mark(i);
  }
  tabs.forEach(function(b){b.addEventListener('click',function(){show(+b.dataset.talk);});});
  [].forEach.call(arrs,function(b){b.addEventListener('click',function(){show(cur+(+b.dataset.dir));});});
  talks.forEach(function(t,j){t.addEventListener('click',function(){if(j!==cur)show(j);});});
  if(track){
    var tm;
    track.addEventListener('scroll',function(){
      clearTimeout(tm);tm=setTimeout(function(){
        var mid=track.scrollLeft+track.clientWidth/2,best=0,bd=1e9;
        talks.forEach(function(t,j){var d=Math.abs(t.offsetLeft+t.offsetWidth/2-mid);if(d<bd){bd=d;best=j;}});
        if(best!==cur)mark(best);
      },80);
    },{passive:true});
    track.addEventListener('keydown',function(e){
      if(e.key==='ArrowRight'){e.preventDefault();show(cur+1);}
      if(e.key==='ArrowLeft'){e.preventDefault();show(cur-1);}
    });
  }
  mark(0);

  /* click-to-play videos */
  root.addEventListener('click',function(e){
    var v=e.target.closest('.sp-vid');if(!v||v.querySelector('iframe,video'))return;
    if(v.dataset.mp4){var m=document.createElement('video');m.src=v.dataset.mp4;m.controls=true;m.autoplay=true;m.playsInline=true;m.setAttribute('playsinline','');v.appendChild(m);m.play&&m.play().catch(function(){});return;}
    var src=v.dataset.vimeo?'https://player.vimeo.com/video/'+v.dataset.vimeo+'?autoplay=1&badge=0&autopause=0&title=0&byline=0&portrait=0&color=d72626'
      :'https://fast.wistia.net/embed/iframe/'+v.dataset.wistia+'?autoPlay=true&playerColor=d72626';
    var f=document.createElement('iframe');
    f.src=src;f.allow='autoplay; fullscreen; picture-in-picture';f.setAttribute('allowfullscreen','');f.title=v.getAttribute('aria-label')||'Video';
    v.appendChild(f);
  });

  /* copy buttons for planners */
  root.addEventListener('click',function(e){
    var b=e.target.closest('.sp-copy');if(!b)return;
    var el=document.getElementById(b.dataset.copy);if(!el)return;
    var txt=el.innerText.trim(),lbl=b.textContent;
    function done(){b.classList.add('done');b.textContent='Copied ✓';setTimeout(function(){b.classList.remove('done');b.textContent=lbl;},1800);}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(done,function(){fallback();});}else fallback();
    function fallback(){var t=document.createElement('textarea');t.value=txt;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');done();}catch(x){}document.body.removeChild(t);}
  });

  /* booking form: the page's own Kajabi form (inside the #two-step pop-up) moves into the booking section,
     so it submits exactly as before. Any other #two-step link on the page then scrolls here. */
  var slot=root.querySelector('#sp-fslot');
  if(slot){
    var form=slot.querySelector('form')||document.querySelector('#two-step form');
    if(form){
      if(form.parentNode!==slot){slot.innerHTML='';slot.appendChild(form);}
      [['form_submission_custom_4','form_submission_custom_5'],['form_submission_email','form_submission_phone_number'],
       ['form_submission_custom_6','form_submission_custom_7'],['form_submission_custom_8','form_submission_custom_9']].forEach(function(p){
        var a=form.querySelector('#'+p[0]),b=form.querySelector('#'+p[1]);
        a=a&&a.closest('.form-group');b=b&&b.closest('.form-group');
        if(a&&b&&a.parentNode===b.parentNode){var w=document.createElement('div');w.className='sp-f2';a.parentNode.insertBefore(w,a);w.appendChild(a);w.appendChild(b);}
      });
      var btn=form.querySelector('button[type=submit]');
      if(btn)btn.innerHTML='Check Jody’s availability &nbsp;→';
      var note=document.createElement('p');note.className='sp-fnote';note.textContent='Not sure of a date or budget yet? Send what you have. Approximate is fine.';
      form.appendChild(note);
      document.addEventListener('click',function(e){
        var t=e.target.closest&&e.target.closest('[data-target="#two-step"],a[href="#two-step"]');
        if(t&&!slot.contains(t)){e.preventDefault();e.stopPropagation();go('wtr-book');}
      },true);
    }else{
      slot.innerHTML='<div class="sp-fallback"><a href="#two-step" data-target="#two-step" data-toggle="modal">Open the booking form →</a></div>';
    }
  }
}
