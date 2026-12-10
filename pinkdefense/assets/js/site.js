(function(){
  // mobile menu
  var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
  if(btn&&nav){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o?'true':'false');});}
  // testimonial rotator
  document.querySelectorAll('.quotes').forEach(function(box){
    var qs=box.querySelectorAll('.quote'),dots=box.querySelector('.qdots');if(!qs.length||!dots)return;
    var i=0,t;
    function show(n){qs[i].classList.remove('on');dots.children[i].classList.remove('on');i=(n+qs.length)%qs.length;qs[i].classList.add('on');dots.children[i].classList.add('on');}
    qs.forEach(function(_,n){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show review '+(n+1));b.addEventListener('click',function(){show(n);clearInterval(t);});dots.appendChild(b);});
    qs[0].classList.add('on');dots.children[0].classList.add('on');
    t=setInterval(function(){show(i+1);},7000);
  });
  // form: stamp source page
  document.querySelectorAll('form.form').forEach(function(f){var p=f.querySelector('input[name=page]');if(p)p.value=location.href;});
  // ---- Lead tracking (added Dec 2026) ----
  // Every lead action is sent to Google Analytics 4 (through the GTM tag) and to Vercel Web Analytics
  // under the same event name, so the numbers can be read back by Claude through GA4.
  // Event names: phone_click, text_click, email_click, directions_click, division_click,
  // lead_form_start, lead_form_submit, bac_calculator_use, lead_thank_you.
  // (GA4 also logs its own form_start/form_submit/click/scroll automatically; the lead_ names avoid double counts.)
  (function(){
    var SITE=location.hostname.replace(/^www\./,'');
    function track(name,params){
      params=params||{};params.site=SITE;params.page_path=location.pathname;
      try{window.dataLayer=window.dataLayer||[];if(typeof window.gtag!=='function'){window.gtag=function(){window.dataLayer.push(arguments);};}window.gtag('event',name,params);}catch(e){}
      try{if(typeof window.va==='function'){window.va('event',{name:name,data:params});}}catch(e){}
    }
    window.pinkTrack=track;
    // first-touch source, kept for the visit so the form email shows where the lead came from
    var store={};try{store=JSON.parse(sessionStorage.getItem('pk_src')||'null')||null;}catch(e){store=null;}
    if(!store){
      var q=new URLSearchParams(location.search),utm=[];
      ['utm_source','utm_medium','utm_campaign','utm_term','gclid','gbraid','wbraid'].forEach(function(k){if(q.get(k))utm.push(k+'='+q.get(k));});
      var ref=document.referrer||'';try{if(ref&&new URL(ref).hostname.replace(/^www\./,'')===SITE)ref='';}catch(e){}
      store={landing:location.pathname,ref:ref||'(direct)',utm:utm.join('&')||'(none)'};
      try{sessionStorage.setItem('pk_src',JSON.stringify(store));}catch(e){}
    }
    function hidden(f,n,v){var i=f.querySelector('input[name="'+n+'"]');if(!i){i=document.createElement('input');i.type='hidden';i.name=n;f.appendChild(i);}i.value=v;}
    document.querySelectorAll('form.form').forEach(function(f){
      hidden(f,'landing_page',store.landing);hidden(f,'came_from',store.ref);hidden(f,'campaign',store.utm);
      var started=false;
      f.addEventListener('focusin',function(){if(!started){started=true;track('lead_form_start',{form_id:f.id||'form'});}});
      f.addEventListener('submit',function(){track('lead_form_submit',{form_id:f.id||'form',landing_page:store.landing,came_from:store.ref});});
    });
    var bac=document.querySelector('#bac-calc form');
    if(bac){bac.addEventListener('submit',function(){track('bac_calculator_use',{});});}
    var DIV={'pinkdefensegroup.com':'PinkDefense','pinkinjurygroup.com':'PinkInjury','pinkbusinessgroup.com':'PinkBusiness'};
    document.addEventListener('click',function(e){
      var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
      var h=a.getAttribute('href')||'',where=a.closest('.mbar')?'mobile_bar':(a.closest('header')?'header':(a.closest('footer')?'footer':'body'));
      if(h.indexOf('tel:')===0)track('phone_click',{placement:where});
      else if(h.indexOf('sms:')===0)track('text_click',{placement:where});
      else if(h.indexOf('mailto:')===0)track('email_click',{placement:where});
      else if(/google\.[a-z.]+\/maps|maps\.app\.goo\.gl/.test(h))track('directions_click',{placement:where});
      else{try{var d=new URL(a.href).hostname.replace(/^www\./,'');if(DIV[d]&&d!==SITE)track('division_click',{to_division:DIV[d],placement:where});}catch(err){}}
    },true);
    if(/^\/thank-you\/?$/.test(location.pathname)){track('lead_thank_you',{landing_page:store.landing,came_from:store.ref});}
  })();
})();
