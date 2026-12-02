'use strict';
(()=>{const panel=$('progressPanel'),bar=$('progressBar'),label=$('progressText'),percent=$('progressPercent');let timer;
function show(p,t,unknown=false){clearTimeout(timer);panel.hidden=false;label.textContent=t;if(unknown){bar.removeAttribute('value');percent.textContent=p+'% · stage'}else{bar.value=p;percent.textContent=p+'%'}if(p===100)timer=setTimeout(()=>panel.hidden=true,3500)}
window.pcProgress=show;
const observer=new MutationObserver(()=>{const s=$('status').textContent;if(/Cancelled|unavailable|failed|error|outside|exceeds|first|invalid/i.test(s)){show(0,s);return}if(/ready\.|contours ·|Raster ready|AI result ready/i.test(s)){show(100,'Artwork ready');return}if(/Tracing native/i.test(s))show(35,'Tracing vector paths — duration unknown',true);else if(/Neural reconstruction/i.test(s))show(25,'AI reconstruction — duration unknown',true);else if(s==='Loaded')show(100,'Image loaded');});observer.observe($('status'),{childList:true,characterData:true,subtree:true});
const load=$('file').onchange;$('file').onchange=async()=>{show(10,'Reading image');await new Promise(requestAnimationFrame);await load()};
const run=$('run').onclick;$('run').onclick=async()=>{if(!source)return run();show(10,'Preparing artwork');await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return run()};
})();
