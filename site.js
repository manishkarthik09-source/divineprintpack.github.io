(function(){
var D=document,R=D.documentElement;R.classList.add('js');
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function $$(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))}

/* reveal on scroll; anything already on screen shows at once */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
$$('.reveal').forEach(function(el){el.style.transitionDelay=(el.dataset.d||0)+'ms';io.observe(el)});

/* scroll progress */
var pg=D.querySelector('.prog');
if(pg&&!rm){var pb=false;var pu=function(){pb=false;var h=R.scrollHeight-innerHeight;pg.style.transform='scaleX('+(h>0?Math.min(1,scrollY/h):0)+')'};
addEventListener('scroll',function(){if(!pb){pb=true;requestAnimationFrame(pu)}},{passive:true});pu()}

/* mobile menu */
var t=D.querySelector('.tog'),m=D.getElementById('menu');
if(t&&m){
var setMenu=function(o){t.setAttribute('aria-expanded',o);t.setAttribute('aria-label',o?'Close menu':'Open menu');m.classList.toggle('open',o);m.inert=!o;D.body.style.overflow=o?'hidden':''};
t.addEventListener('click',function(){setMenu(t.getAttribute('aria-expanded')!=='true')});
$$('a',m).forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
D.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
}

/* opening box hero: lid lifts, light spills, cartons rise */
var cl=function(x){return Math.max(0,Math.min(1,x))},ez=function(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
var scrub=function(track,fn){var busy=false;var run=function(){busy=false;var r=track.getBoundingClientRect(),tot=track.offsetHeight-innerHeight;fn(cl(tot>0?-r.top/tot:0))};
addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(run)}},{passive:true});addEventListener('resize',run);run()};
var bh=D.querySelector('.boxhero');
if(bh){var bst=bh.querySelector('.bstage'),bsteps=$$('.bstep',bh),bdots=$$('.bdots i',bh);
scrub(bh,function(p){
bst.style.setProperty('--lid',ez(cl((p-.03)/.3)).toFixed(4));bst.style.setProperty('--glow',cl((p-.1)/.3).toFixed(4));
bst.style.setProperty('--rise',ez(cl((p-.3)/.38)).toFixed(4));bst.style.setProperty('--bry',(-32+p*46).toFixed(2)+'deg');
var i=p<.06?0:p<.42?1:p<.72?2:3;bsteps.forEach(function(x,k){x.classList.toggle('on',k===i)});bdots.forEach(function(x,k){x.classList.toggle('on',k<=i)});
});}

/* exploded rigid box: layers drift apart, each one named */
$$('.xtrack').forEach(function(xt){var xs=xt.querySelector('.xstage'),li=$$('.xlist li',xt);
scrub(xt,function(p){
xs.style.setProperty('--ex',ez(cl((p-.05)/.35)).toFixed(4));xs.style.setProperty('--xry',(-35+p*30).toFixed(2)+'deg');
var i=Math.min(li.length-1,Math.floor(cl((p-.3)/.62)*li.length));li.forEach(function(x,k){x.classList.toggle('on',k===i)});
});});

/* bottle */
/* 3D bottle with a restylable label (Labels page) */
var btl=D.querySelector('.btl');
if(btl){
var N=36,r=60,fw=2*r*Math.tan(Math.PI/N),L=Math.round(N*fw),stp=360/N,LH=120;
var N2=18,r2=22,fw2=2*r2*Math.tan(Math.PI/N2)+.6;
var h='',fwp=(fw+.6).toFixed(2);
for(var i=0;i<N;i++){
h+='<i class="fc b" style="width:'+fwp+'px;height:240px;left:'+(-fw/2)+'px;top:-112px;transform:rotateY('+(i*stp)+'deg) translateZ('+r+'px)"></i>';
h+='<i class="fc l" style="width:'+fwp+'px;height:'+LH+'px;left:'+(-fw/2)+'px;top:-38px;background-position:'+(-(i*fw+L*.25-fw/2)).toFixed(2)+'px 0;background-size:'+L+'px '+LH+'px;transform:rotateY('+(i*stp)+'deg) translateZ('+(r+1)+'px)"></i>';
}
for(var k=0;k<N2;k++){h+='<i class="fc c" style="width:'+fw2.toFixed(2)+'px;height:48px;left:'+(-fw2/2)+'px;top:-160px;transform:rotateY('+(k*360/N2)+'deg) translateZ('+r2+'px)"></i>'}
h+='<i class="btop" style="width:'+(2*r)+'px;height:'+(2*r)+'px;left:'+(-r)+'px;top:'+(-r)+'px;transform:translateY(-112px) rotateX(90deg)"></i>';
h+='<i class="btop" style="width:'+(2*r2)+'px;height:'+(2*r2)+'px;left:'+(-r2)+'px;top:'+(-r2)+'px;transform:translateY(-160px) rotateX(90deg);background:#2A1F30"></i>';
btl.innerHTML=h;
var fcs=$$('.fc',btl).map(function(el){var m=/rotateY\(([-\d.]+)deg/.exec(el.style.transform);return{el:el,a:parseFloat(m[1])}});
var lstage=btl.closest('.stage');
lstage._shade=function(ang){fcs.forEach(function(f){
var ph=(f.a+ang)*Math.PI/180,lit=Math.max(0,Math.cos(ph+.52)),sp=Math.pow(Math.max(0,Math.cos(ph+.35)),40);
f.el.style.setProperty('--d',(.5*(1-lit)).toFixed(3));f.el.style.setProperty('--s',(.5*sp).toFixed(3));
})};
var INK={mag:['#E0147A','#FFD100','#fff'],cyan:['#0089C2','#FFD100','#fff'],plum:['#3D0C2C','#F3DDB0','#F3DDB0']};
var state={ink:'mag',mat:'paper'};
var draw=function(){
var c=INK[state.ink],bg=c[0],ac=c[1],tx=c[2],defs='';
if(state.mat==='clear'){bg='none';tx=state.ink==='plum'?'#3D0C2C':c[0]}
if(state.mat==='metal'){defs='<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#B9BFC8"/><stop offset=".25" stop-color="#F4F6F8"/><stop offset=".5" stop-color="#C3C9D1"/><stop offset=".75" stop-color="#F4F6F8"/><stop offset="1" stop-color="#B9BFC8"/></linearGradient></defs>';bg='url(#g)';tx=c[0];ac=c[0]}
var cx=L*.25,bx=L*.72,bars='';
for(var q=0;q<22;q++){bars+='<rect x="'+(bx-40+q*3.8)+'" y="66" width="'+(q%3?1.6:2.6)+'" height="26" fill="'+tx+'"/>'}
var svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+L+'" height="'+LH+'">'+defs+'<rect width="'+L+'" height="'+LH+'" fill="'+bg+'"/>'+
'<rect y="8" width="'+L+'" height="3" fill="'+ac+'"/><rect y="'+(LH-11)+'" width="'+L+'" height="3" fill="'+ac+'"/>'+
'<text x="'+cx+'" y="34" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="9" letter-spacing="1" fill="'+tx+'">HYDRATING</text>'+
'<text x="'+cx+'" y="62" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-size="24" font-weight="700" fill="'+tx+'">Night serum</text>'+
'<rect x="'+(cx-18)+'" y="72" width="36" height="2" fill="'+ac+'"/>'+
'<text x="'+cx+'" y="92" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-size="10" fill="'+tx+'">100 ml</text>'+
'<rect x="'+(bx-44)+'" y="24" width="88" height="3" fill="'+tx+'" opacity=".8"/><rect x="'+(bx-44)+'" y="32" width="70" height="3" fill="'+tx+'" opacity=".6"/><rect x="'+(bx-44)+'" y="40" width="80" height="3" fill="'+tx+'" opacity=".6"/><rect x="'+(bx-44)+'" y="48" width="56" height="3" fill="'+tx+'" opacity=".6"/>'+bars+'</svg>';
btl.style.setProperty('--lab','url("data:image/svg+xml;utf8,'+encodeURIComponent(svg)+'")');
};
draw();
$$('.chips[data-label]').forEach(function(g){$$('.chip',g).forEach(function(c){c.addEventListener('click',function(){
state[g.dataset.label]=c.dataset.v;$$('.chip',g).forEach(function(x){x.setAttribute('aria-checked',x===c?'true':'false')});draw();
})})});
}

/* 3D stages: auto rotate, drag to turn, tilt with the pointer */
var paint=function(st,s){st.style.setProperty('--ry',s.ang+'deg');st.style.setProperty('--rx',s.rx+'deg');if(st._shade)st._shade(s.ang)};
var autos=[];
$$('.stage').forEach(function(st){
var s={st:st,ang:parseFloat(st.dataset.start||-28),rx:-12,drag:false,lx:0,vis:true};
paint(st,s);
if(st.dataset.mode==='scroll')return;
var vio=new IntersectionObserver(function(es){s.vis=es[0].isIntersecting});vio.observe(st);
st.addEventListener('pointerdown',function(e){s.drag=true;s.lx=e.clientX;try{st.setPointerCapture(e.pointerId)}catch(_){}});
st.addEventListener('pointermove',function(e){
if(s.drag){s.ang+=(e.clientX-s.lx)*.5;s.lx=e.clientX}

});
st.addEventListener('pointerleave',function(){s.rx=-12});
st.addEventListener('pointerup',function(){s.drag=false});
st.addEventListener('pointercancel',function(){s.drag=false});
autos.push(s);
});
if(autos.length){var tick=function(){autos.forEach(function(s){if(s.vis&&s.drag)paint(s.st,s)});requestAnimationFrame(tick)};tick()}

/* folding intro: flat die-line first, then fold */
$$('.stage.intro').forEach(function(st){
if(rm){st.classList.add('folded');return}
var fio=new IntersectionObserver(function(es){if(es[0].isIntersecting){setTimeout(function(){st.classList.add('folded')},350);fio.disconnect()}},{threshold:.3});
fio.observe(st);
});

/* finish controls: lamination + combinable finishes, written onto the stage as data attributes */
$$('.fctl').forEach(function(fc){
var st=D.getElementById(fc.dataset.for);if(!st)return;
var sync=function(){
var lam=fc.querySelector('input[type=radio]:checked');st.dataset.lam=lam?lam.value:'matte';
$$('input[type=checkbox]',fc).forEach(function(x){st.dataset[x.dataset.k]=x.checked?'1':'0'});
};
fc.addEventListener('change',sync);sync();
});

/* finish chips */
$$('.chips').forEach(function(g){
var st=D.getElementById(g.dataset.for);if(!st)return;
$$('.chip',g).forEach(function(c){c.addEventListener('click',function(){
st.dataset.finish=c.dataset.f;
$$('.chip',g).forEach(function(x){x.setAttribute('aria-checked',x===c?'true':'false')});
})});
});

/* scroll showcase: carton gains each finish as you scroll */
var track=D.querySelector('.scrolltrack');
if(track){
var sst=track.querySelector('.stage'),steps=$$('.sstep',track),dots=$$('.dots i',track),ss={ang:-36,rx:-12},busy=false;
var onScroll=function(){
busy=false;
var r=track.getBoundingClientRect(),total=track.offsetHeight-innerHeight;
var p=Math.min(1,Math.max(0,-r.top/total));
var i=Math.min(steps.length-1,Math.floor(p*steps.length));
sst.dataset.finish=steps[i].dataset.finish;
steps.forEach(function(x,k){x.classList.toggle('on',k===i)});
dots.forEach(function(x,k){x.classList.toggle('on',k<=i)});
ss.ang=-36+p*72;paint(sst,ss);
};
addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(onScroll)}},{passive:true});
addEventListener('resize',onScroll);
onScroll();
}

/* die-line draws itself when it comes into view */
var dio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('drawn');dio.unobserve(e.target)}})},{threshold:.35});
$$('.dl').forEach(function(d){if(rm)d.classList.add('drawn');else dio.observe(d)});

/* client marquee */
var mq=D.querySelector('.marq');
if(mq&&!rm){
var tr=mq.querySelector('.mtrack'),x=0,last=0,hover=false;
mq.addEventListener('pointerenter',function(){hover=true});
mq.addEventListener('pointerleave',function(){hover=false});
var loop=function(ts){
var dt=last?Math.min(ts-last,64):0;last=ts;
if(!hover){x-=dt*.035;var half=tr.scrollWidth/2;if(half>0&&-x>=half)x+=half;tr.style.transform='translate3d('+x+'px,0,0)'}
requestAnimationFrame(loop);
};
requestAnimationFrame(loop);
}

/* quote form: Formspree if set, otherwise WhatsApp with everything filled in */
var f=D.getElementById('qf');
if(f){
var out=D.getElementById('qs'),btn=f.querySelector('button[type=submit]'),mailRe=/^[^\s@]+@[^\s@]+\.[^\s@]+$/;
var val=function(id){return(D.getElementById(id).value||'').trim()};
var setErr=function(id,msg){var e=D.getElementById(id+'-e');if(e)e.textContent=msg;D.getElementById(id).setAttribute('aria-invalid',msg?'true':'false')};
f.addEventListener('submit',function(e){
e.preventDefault();out.textContent='';
var n=val('qn'),ph=val('qph'),em=val('qe'),q=val('qq'),digits=ph.replace(/\D/g,''),qn=parseInt(q.replace(/\D/g,''),10),bad=null;
setErr('qn',n?'':'Enter your name.');if(!n)bad=bad||'qn';
setErr('qph',digits.length>=10?'':'Enter a phone or WhatsApp number with at least 10 digits.');if(digits.length<10)bad=bad||'qph';
setErr('qe',!em||mailRe.test(em)?'':'Check the email, for example name@company.com.');if(em&&!mailRe.test(em))bad=bad||'qe';
setErr('qq',!q||qn>=10000?'':'Our minimum order is 10,000 pieces.');if(q&&!(qn>=10000))bad=bad||'qq';
if(bad){D.getElementById(bad).focus();return}
var fin=$$('input[name=finish]:checked',f).map(function(x){return x.value}).join(', ')||'Not decided';
var lines=['Hello Divine Print Pack, I would like a quote.','Box style: '+val('qs1'),'Material: '+val('qm1'),'Dimensions: '+(val('qd')||'-'),'Quantity: '+(q||'-'),'Finishes: '+fin,'Name: '+n,'Company: '+(val('qc')||'-'),'Phone: '+ph,'Email: '+(em||'-'),'Details: '+(val('qx')||'-')];
var ep=f.dataset.endpoint,wa=f.dataset.wa;
if(ep){
btn.disabled=true;
fetch(ep,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){if(!r.ok)throw 0;f.reset();out.textContent='Thank you, '+n+'. Your request has reached our team.'})
.catch(function(){out.textContent='Sending failed. Please try again, or message us on WhatsApp.'}).then(function(){btn.disabled=false});
}else{
location.href='https://wa.me/'+wa+'?text='+encodeURIComponent(lines.join('\n'));
out.textContent='Opening WhatsApp with your request filled in. Press send there. If nothing opens, message +'+wa+'.';
}
});
}

/* box designer: sizes, summary and WhatsApp hand-off (works with or without 3D) */
var bxf=D.getElementById('bx');
if(bxf){
var g=function(id){return D.getElementById(id)};
var pairs=['bx-l','bx-w','bx-h'];
pairs.forEach(function(id){var r=g(id),n=g(id+'n');
r.addEventListener('input',function(){n.value=r.value});
n.addEventListener('input',function(){var v=+n.value;if(v>=+r.min&&v<=+r.max){r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}))}});});
var styleSel=function(){return(bxf.querySelector('input[name=bx-style]:checked')||{}).value||'Monocarton'};
var lastStyle=styleSel();
var sum=function(){
var s=styleSel();
if(s!==lastStyle){lastStyle=s;var def=s==='Kappa rigid box'?[200,200,80]:[60,40,150];pairs.forEach(function(id,i){g(id).value=def[i];g(id+'n').value=def[i]});g('bx-mat').value=s==='Kappa rigid box'?'Kappa board':'SBS'}
var lam=(bxf.querySelector('input[name=bx-lam]:checked')||{}).value;
var col=bxf.querySelector('input[name=bx-color]:checked');
var fins=[['bx-foil','Foiling'],['bx-guv','Gloss UV'],['bx-cuv','Crystal UV'],['bx-emb','Embossing']].filter(function(a){return g(a[0]).checked}).map(function(a){return a[1]});
if(lam&&lam!=='none')fins.unshift((lam==='gloss'?'Gloss':'Matte')+' lamination');
var size=g('bx-l').value+' × '+g('bx-w').value+' × '+g('bx-h').value+' mm';
g('bxsize').textContent=size;
var info={style:s,size:size,colour:col?col.parentNode.title:'',material:g('bx-mat').value,finishes:fins.join(', ')||'None',name:g('bx-name').value.trim()||'-',qty:g('bx-qty').value.trim()};
bxf._info=info;
g('bxsum').innerHTML='';
[['Box',info.style+', '+info.material],['Size',info.size],['Colour',info.colour],['Finishes',info.finishes],['Quantity',info.qty||'-']].forEach(function(r){var line=D.createElement('div');var b=D.createElement('b');b.textContent=r[0]+': ';line.appendChild(b);line.appendChild(D.createTextNode(r[1]));g('bxsum').appendChild(line)});
};
bxf.addEventListener('input',sum);bxf.addEventListener('change',sum);sum();
var err=function(id,m){g(id+'-e').textContent=m;g(id).setAttribute('aria-invalid',m?'true':'false')};
bxf.addEventListener('submit',function(e){
e.preventDefault();sum();var i=bxf._info,n=g('bx-cn').value.trim(),ph=g('bx-ph').value.trim(),q=parseInt(i.qty.replace(/\D/g,''),10),bad=null;
err('bx-qty',q>=10000?'':'Our minimum order is 10,000 pieces.');if(!(q>=10000))bad=bad||'bx-qty';
err('bx-cn',n?'':'Enter your name.');if(!n)bad=bad||'bx-cn';
err('bx-ph',ph.replace(/\D/g,'').length>=10?'':'Enter a phone or WhatsApp number with at least 10 digits.');if(ph.replace(/\D/g,'').length<10)bad=bad||'bx-ph';
if(bad){g(bad).focus();return}
var msg=['Hello Divine Print Pack, I designed a box on your website and would like a quote.','Box: '+i.style,'Material: '+i.material,'Size: '+i.size,'Board colour: '+i.colour,'Finishes: '+i.finishes,'Brand name on box: '+i.name,'Quantity: '+i.qty,'Name: '+n,'Phone: '+ph].join('\n');
var wa=bxf.dataset.wa;
location.href='https://wa.me/'+wa+'?text='+encodeURIComponent(msg);
g('bxok').textContent='Opening WhatsApp with your design filled in. Press send there.';
});
}

/* photo lightbox */
$$('.gal').forEach(function(g){
var dlg=g.nextElementSibling;if(!dlg||!dlg.showModal)return;
var items=$$('.gi',g),i=0,img=dlg.querySelector('img'),cap=dlg.querySelector('figcaption');
var show=function(k){i=(k+items.length)%items.length;img.src=items[i].dataset.src;img.alt=items[i].dataset.cap;cap.textContent=items[i].dataset.cap};
items.forEach(function(b,k){b.addEventListener('click',function(){show(k);dlg.showModal()})});
dlg.querySelector('.lbx').addEventListener('click',function(){dlg.close()});
dlg.querySelector('.lbp').addEventListener('click',function(){show(i-1)});
dlg.querySelector('.lbn').addEventListener('click',function(){show(i+1)});
dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});
dlg.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
});

/* year */
$$('.yr').forEach(function(y){y.textContent=new Date().getFullYear()});
})();
