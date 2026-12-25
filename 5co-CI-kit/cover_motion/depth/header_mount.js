/* 5co-CI kit v3.17.1 本文ヘッダーの数字の帯の取り付け（rev4・バリアントB 速さ1.0倍・数字126個）。エンジン（oracle-school-depth.min.js）は表紙と同じものを使い、オプションだけ渡す。 */
(function(w,d){"use strict";
if(w.CI_HB && w.CI_HB.logoPause){w.CI_HB.mountAll();return;}
var BASE={world:{w:1920,h:202},mode:'site',paintBg:false,edgeFade:0,rAli:40,rCoh:60,mill:0,predator:0,
 sink:[0.35,0.5,400,0.5],bgSpacing:70,margin:60,goal:0,coh:0.2,ali:0.6,wander:2.0,bgFrac:0.75,bgSpeed:0.9,field:2.0,
 calm:{x:0.05,y:0.50,w:0.76,h:0.50,alpha:0.65,push:0.2,feather:60},preroll:6,staticTime:6,
 modeAlpha:{site:1.0},alphaFar:0.78,alphaNear:1.0,sizeFar:24,sizeNear:44,bgAlpha:[0.75,0.8],bgSize:[24,30],speed:1.0,count:126};
w.CI_HB={BASE:BASE,cfg:function(seed){var c=JSON.parse(JSON.stringify(BASE));c.seed=seed>>>0;return c;}};
function fitCut(){var B=d.querySelectorAll('.slide.ci-hb-on > .ci-hb');for(var i=0;i<B.length;i++){var h=B[i],a=h.parentNode.querySelector(':scope > .accent-bar');if(!a)continue;var r0=h.parentNode.getBoundingClientRect(),r1=a.getBoundingClientRect(),z=(r0.height/h.parentNode.offsetHeight)||1,y=Math.floor((r1.bottom-r0.top)/z);if(y>0){h.style.setProperty('--hb-cut',y+'px');if(!h.style.getPropertyValue('--hb-ch'))h.style.setProperty('--hb-ch',Math.max(118,y)+'px');}}}
w.CI_HB.fitCut=fitCut;w.addEventListener('load',fitCut);if(d.fonts&&d.fonts.ready)d.fonts.ready.then(fitCut);
var reduced=w.matchMedia('(prefers-reduced-motion: reduce)');
var printMedia=w.matchMedia('print'), printing=false, userPaused=false, logos=[];
function locked(){return reduced.matches || printMedia.matches || printing ||
 d.documentElement.classList.contains('ci-static') || w.location.hash==='#static';}
function syncAll(){
 var lock=locked(), paused=userPaused || lock;
 (w.ciHB || []).forEach(function(s){
  s.paused=paused;s.sync();
  // The engine warms to staticTime itself before ready; do not reset mid-warm.
  if(lock && s.ready && s.renderStatic)s.renderStatic();
 });
 logos.forEach(function(logo){
  logo.disabled=lock;
  logo.setAttribute('aria-pressed',String(!paused));
  logo.setAttribute('aria-label',paused?'全ページのOracleを再生':'全ページのOracleを停止');
 });
}
function bindLogos(){
 d.querySelectorAll('.slide.ci-hb-on').forEach(function(slide){
  var logo=slide.querySelector('button.corner');
  if(!logo){
   var mark=slide.querySelector('svg.corner, .hdr-row > .corner');
   if(!mark)return;
   logo=mark.closest('button');
   if(!logo){
    logo=d.createElement('button');logo.type='button';
    mark.parentNode.insertBefore(logo,mark);logo.appendChild(mark);
   }
   logo.classList.add('corner');
   mark.classList.remove('corner');
  }
  if(logos.indexOf(logo)!==-1)return;
  logo.type='button';logos.push(logo);
  logo.addEventListener('click',function(){
   if(locked()){syncAll();return;}
   userPaused=!userPaused;syncAll();
  });
 });
}
function mountAll(){fitCut();if(!w.OracleSchool)return;
 var L=d.querySelectorAll('.slide.ci-hb-on canvas.ci-hb-canvas');
 for(var i=0;i<L.length;i++){
  var c=L[i];if(c.getAttribute('data-hb-mounted'))continue;
  var cfg=w.CI_HB.cfg(+c.getAttribute('data-hb-seed')||(20261105+i));
  if(locked())cfg.preroll=cfg.staticTime;
  var s=w.OracleSchool.mount(c,cfg);
  c.setAttribute('data-hb-mounted','1');
  (w.ciHB=w.ciHB||[]).push(s);
 }
 bindLogos();syncAll();
}
w.CI_HB.logoPause=true;
reduced.addEventListener('change',syncAll);
printMedia.addEventListener('change',syncAll);
w.addEventListener('hashchange',syncAll);
w.addEventListener('beforeprint',function(){printing=true;syncAll();});
w.addEventListener('afterprint',function(){printing=false;syncAll();});
new MutationObserver(syncAll).observe(d.documentElement,{attributes:true,attributeFilter:['class']});
w.CI_HB.mountAll=mountAll;
(function(f){var st=/(^|[#&])static\b/.test(location.hash)||d.documentElement.classList.contains('ci-static');var done=0;function go(){if(done)return;done=1;f()}function later(){if(st)return go();w.addEventListener('beforeprint',go);(w.requestAnimationFrame||setTimeout)(function(){setTimeout(go,0)});setTimeout(go,1000)}if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',later,{once:true});else later()})(mountAll);/* cwv_speed: 最初の描画の後に起動（#static・印刷は即時） */
})(window,document);
