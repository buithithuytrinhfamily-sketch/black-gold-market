/* Cookie consent + Google Consent Mode v2 (13/12/2026)
   - EEA, UK, Switzerland: analytics OFF until the visitor clicks Accept (GDPR).
   - Other regions: analytics ON by default, visitor can Decline.
   - Must load BEFORE gtag.js. Choice is remembered in localStorage "ck_consent". */
(function(){
  var me=document.currentScript||{}, d=me.dataset||{};
  var COLOR=d.color||'#c9a227', PRIV=d.privacy||'/privacy/', KEY='ck_consent';
  window.dataLayer=window.dataLayer||[];
  window.gtag=window.gtag||function(){dataLayer.push(arguments);};
  var OFF={ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied'};
  var ON={ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'};
  var EU=['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH'];
  gtag('consent','default',Object.assign({region:EU,wait_for_update:500},OFF));
  gtag('consent','default',Object.assign({},ON));
  gtag('set','ads_data_redaction',true);
  var saved=null; try{saved=localStorage.getItem(KEY);}catch(e){}
  if(saved==='granted')gtag('consent','update',ON);
  if(saved==='denied')gtag('consent','update',OFF);
  function choose(v){
    try{localStorage.setItem(KEY,v);}catch(e){}
    gtag('consent','update',v==='granted'?ON:OFF);
    gtag('event','cookie_choice',{choice:v});
    var b=document.getElementById('ck-bar'); if(b)b.remove();
  }
  window.openCookieSettings=function(){try{localStorage.removeItem(KEY);}catch(e){} show();};
  function show(){
    if(document.getElementById('ck-bar'))return;
    var s=document.createElement('style');
    s.textContent='#ck-bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:2147483000;max-width:560px;margin:0 auto;background:#111;color:#eee;border:1px solid '+COLOR+';border-radius:12px;padding:14px 16px;font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.45)}#ck-bar p{margin:0 0 10px;color:#eee}#ck-bar a{color:'+COLOR+'}#ck-bar .ck-b{display:flex;gap:8px}#ck-bar button{flex:1;padding:10px;border-radius:8px;font:600 14px system-ui,sans-serif;cursor:pointer;border:1px solid '+COLOR+'}#ck-ok{background:'+COLOR+';color:#111}#ck-no{background:transparent;color:#eee}';
    document.head.appendChild(s);
    var b=document.createElement('div'); b.id='ck-bar'; b.setAttribute('role','dialog'); b.setAttribute('aria-label','Cookie choice');
    b.innerHTML='<p>We use analytics cookies to see which articles actually help readers. No ads, no selling your data. <a href="'+PRIV+'">Privacy</a></p><div class="ck-b"><button id="ck-no" type="button">Decline</button><button id="ck-ok" type="button">Accept</button></div>';
    document.body.appendChild(b);
    document.getElementById('ck-ok').onclick=function(){choose('granted');};
    document.getElementById('ck-no').onclick=function(){choose('denied');};
  }
  if(!saved){ if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show); else show(); }
})();
