<script>
/* Envío real de formularios a /enviar.php (llega a contacto@scalaconsultorias.com) */
(function(){
function datos(f,tipo){var o={},q=new URLSearchParams(location.search),u=[];
new FormData(f).forEach(function(v,k){if(typeof v!=='string')return;o[k]=o[k]?o[k]+', '+v:v});
['utm_source','utm_medium','utm_campaign','utm_term','gclid'].forEach(function(k){if(q.get(k))u.push(k+'='+q.get(k))});if(u.length)o.utm=u.join(' · ');o.tipo=tipo;o.pagina=location.pathname;return o}
function trampa(f){if(f.querySelector('[name=web]'))return;var i=document.createElement('input');i.name='web';i.tabIndex=-1;i.autocomplete='off';i.setAttribute('aria-hidden','true');i.setAttribute('aria-label','No llenar');i.style.cssText='position:absolute;left:-9999px;width:1px;height:1px;opacity:0';f.appendChild(i)}
document.querySelectorAll('form').forEach(trampa);
document.addEventListener('submit',function(e){var f=e.target;var esSol=f.id==='solicitud-form',esFm=f.classList.contains('fm');if(!esSol&&!esFm)return;
e.preventDefault();e.stopImmediatePropagation();
var tipo=esSol?'diagnostico':((f.getAttribute('action')||'').indexOf('newsletter')>-1?'newsletter':'guia');
var b=f.querySelector('button[type=submit],button:not([type])'),bt=b?b.innerHTML:'';if(b){b.disabled=true;b.textContent='Enviando…'}
var m=f.querySelector('.err');if(m)m.remove();
fetch('/enviar.php',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(datos(f,tipo))}).then(function(r){return r.json()}).then(function(r){
if(!r.ok)throw 0;
if(tipo==='diagnostico'){location.hash='enviado';f.reset()}else if(tipo==='newsletter'){location.href='/newsletter-gracias'}else{f.classList.add('sent');f.reset()}
}).catch(function(){var p=document.createElement('p');p.className='err';p.style.cssText='color:#B5532B;font-size:14px;margin:10px 0 0';p.innerHTML='No se pudo enviar. Inténtalo de nuevo o escríbeme a <a href="mailto:contacto@scalaconsultorias.com">contacto@scalaconsultorias.com</a>.';f.appendChild(p)}).finally(function(){if(b){b.disabled=false;b.innerHTML=bt}})
},true);
})();
</script>
