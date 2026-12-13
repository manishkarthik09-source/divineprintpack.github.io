/* Realistic 3D for Divine Print Pack, built on three.js r128.
   Every scene enhances an existing CSS 3D scene; without WebGL the CSS version stays. */
(function(){
var D=document;
if(!window.THREE)return;
var T=window.THREE;
var hasGL=(function(){try{var c=D.createElement('canvas');return !!(window.WebGLRenderingContext&&(c.getContext('webgl')||c.getContext('experimental-webgl')))}catch(e){return false}})();
if(!hasGL)return;
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
var SMALL=Math.min(screen.width,screen.height)<600;
var DPR=Math.min(window.devicePixelRatio||1,SMALL?1.5:2);
var cl=function(x){return Math.max(0,Math.min(1,x))},ez=function(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
var $$=function(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))};

/* ---------- print painter: draws a face as colour, foil, roughness and relief maps ---------- */
var BOARD={plum:'#3E0A2E',ivory:'#F1EADB',black:'#1A181C',teal:'#0E5E5C',kraft:'#B48C5E',magenta:'#C8106A',cyan:'#0089C2',gold:'#E9C46A'};
var INK={plum:'#F3E2C0',ivory:'#3D0C2C',black:'#EADBC0',teal:'#F2EBDD',kraft:'#3A2410',magenta:'#FFF3F8',cyan:'#FFFFFF',gold:'#3A2400'};
var DPATH='M22 14H54A46 46 0 0 1 54 106H22ZM40 32V88H54A28 28 0 0 0 54 32Z';
var QPATH='M54 14A46 46 0 0 1 100 60L76 60A22 22 0 0 0 54 38Z';
var dP=null,qP=null;try{dP=new Path2D(DPATH);qP=new Path2D(QPATH)}catch(e){}
var grey=function(v){var n=Math.round(cl(v)*255);return 'rgb('+n+','+n+','+n+')'};
var cv=function(w,h){var c=D.createElement('canvas');c.width=w;c.height=h;return c};
var FONT='"Sora","Instrument Sans",system-ui,sans-serif';
function tex(c,srgb){var t=new T.CanvasTexture(c);if(srgb)t.encoding=T.sRGBEncoding;t.anisotropy=8;return t}
function baseRough(f){return f.lam==='gloss'?0.2:f.lam==='matte'?0.82:0.55}

function paint(spec,aspect,kind){
  var W=1024,H=Math.max(256,Math.min(2048,Math.round(1024*aspect)));
  var cC=cv(W,H),cM=cv(W,H),cR=cv(W,H),cB=cv(W,H);
  var c=cC.getContext('2d'),m=cM.getContext('2d'),r=cR.getContext('2d'),b=cB.getContext('2d');
  var f=spec.fin,base=BOARD[spec.color]||spec.color,ink=INK[spec.color]||'#fff',gold='#E6C27A',foil=!!f.foil;
  c.fillStyle=base;c.fillRect(0,0,W,H);
  m.fillStyle='#000';m.fillRect(0,0,W,H);
  r.fillStyle=grey(baseRough(f));r.fillRect(0,0,W,H);
  b.fillStyle='#000';b.fillRect(0,0,W,H);
  /* an element that takes foil and embossing */
  var hero=function(draw){
    draw(c,foil?gold:ink);
    if(foil){draw(m,'#fff');draw(r,grey(.16))}
    if(f.emboss){b.save();b.filter='blur(5px)';draw(b,'#fff');b.restore()}
  };
  var plain=function(draw){draw(c,ink)};
  var mark=function(x,y,s){return function(ctx,st){if(!dP)return;ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.translate(-61,-60);ctx.fillStyle=st;ctx.fill(dP,'evenodd');ctx.globalAlpha=.85;ctx.fill(qP);ctx.restore()}};
  var text=function(t,x,y,size,weight,maxW){return function(ctx,st){ctx.save();var s=size;ctx.font=weight+' '+s+'px '+FONT;while(ctx.measureText(t).width>maxW&&s>14){s-=2;ctx.font=weight+' '+s+'px '+FONT}ctx.fillStyle=st;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(t,x,y);ctx.restore()}};
  var name=(spec.name||'Your brand').slice(0,22);
  var panel;
  if(kind==='lid'){
    var u=Math.min(W,H);
    hero(mark(W/2,H*.4,u*.0042));
    hero(text(name,W/2,H*.78,u*.085,700,W*.8));
    panel=[W*.16,H*.12,W*.68,H*.76];
  }else if(kind==='plain'){
    panel=null;
  }else{
    hero(mark(W/2,H*.14,W*.0016));
    hero(text(name,W/2,H*.4,W*.13,700,W*.84));
    hero(function(ctx,st){ctx.fillStyle=st;ctx.fillRect(W*.36,H*.47,W*.28,Math.max(5,H*.006))});
    plain(text('PREMIUM PACKAGING',W/2,H*.54,W*.034,600,W*.8));
    panel=[W*.12,H*.66,W*.76,H*.22];
    c.save();c.strokeStyle=ink;c.globalAlpha=.55;c.lineWidth=4;c.strokeRect(panel[0],panel[1],panel[2],panel[3]);c.restore();
  }
  if(f.guv&&kind!=='plain'){
    /* spot gloss UV: a tone-on-tone ring pattern, seen mainly as shine */
    var gx=W/2,gy=kind==='lid'?H*.4:H*.3,maxR=Math.min(W,H)*(kind==='lid'?.46:.42);
    for(var rr=maxR*.32;rr<maxR;rr+=maxR*.09){
      r.save();r.strokeStyle=grey(.03);r.lineWidth=12;r.beginPath();r.arc(gx,gy,rr,0,7);r.stroke();r.restore();
      c.save();c.strokeStyle='rgba(255,255,255,.07)';c.lineWidth=12;c.beginPath();c.arc(gx,gy,rr,0,7);c.stroke();c.restore();
    }
  }
  if(panel&&f.emboss&&kind!=='lid'){b.save();b.filter='blur(3px)';b.strokeStyle='#fff';b.lineWidth=8;b.strokeRect(panel[0],panel[1],panel[2],panel[3]);b.restore()}
  if(panel&&f.cuv){
    var step=18,rad=5;
    for(var y=panel[1]+step;y<panel[1]+panel[3]-6;y+=step)for(var x=panel[0]+step+((y/step)%2?step/2:0);x<panel[0]+panel[2]-6;x+=step){
      r.fillStyle=grey(.03);r.beginPath();r.arc(x,y,rad+1,0,7);r.fill();
      b.fillStyle='#fff';b.beginPath();b.arc(x,y,rad,0,7);b.fill();
      c.fillStyle='rgba(255,255,255,.16)';c.beginPath();c.arc(x,y,rad,0,7);c.fill();
    }
  }
  return {map:tex(cC,true),metal:tex(cM),rough:tex(cR),bump:tex(cB)};
}
function faceMat(spec,aspect,kind){
  var p=paint(spec,aspect,kind),f=spec.fin;
  return new T.MeshPhysicalMaterial({map:p.map,metalnessMap:p.metal,metalness:1,roughnessMap:p.rough,roughness:1,
    bumpMap:p.bump,bumpScale:(f.emboss||f.cuv)?.8:0,clearcoat:f.lam==='gloss'?1:0,clearcoatRoughness:.08,envMapIntensity:1.1});
}
function plainMat(spec,opt){
  var f=spec.fin;opt=opt||{};
  return new T.MeshPhysicalMaterial({color:new T.Color(opt.color||BOARD[spec.color]||spec.color).convertSRGBToLinear(),roughness:opt.rough!=null?opt.rough:baseRough(f),
    metalness:0,clearcoat:(!opt.noCoat&&f.lam==='gloss')?1:0,clearcoatRoughness:.08,side:opt.side||T.FrontSide,envMapIntensity:.75});
}
function disposeTree(o){o.traverse(function(n){if(n.geometry)n.geometry.dispose();if(n.material){(Array.isArray(n.material)?n.material:[n.material]).forEach(function(mm){['map','metalnessMap','roughnessMap','bumpMap','alphaMap'].forEach(function(k){if(mm[k])mm[k].dispose()});mm.dispose()})}})}

/* ---------- box makers (units: 1 = 100 mm unless scaled) ---------- */
function carton(spec,w,h,d){
  var front=faceMat(spec,h/w,'front'),back=faceMat(spec,h/w,'front'),side=plainMat(spec),cap=plainMat(spec);
  var mesh=new T.Mesh(new T.BoxGeometry(w,h,d),[side,side,cap,cap,front,back]);
  var g=new T.Group();g.add(mesh);g.userData.h=h;return g;
}
function rigid(spec,w,h,d,opts){
  opts=opts||{};
  var g=new T.Group(),lidH=Math.max(.18,h*.32),gap=.02;
  var sideM=plainMat(spec,{side:opts.open?T.DoubleSide:T.FrontSide}),bot=plainMat(spec);
  var hidden=new T.MeshBasicMaterial({visible:false});
  var base=new T.Mesh(new T.BoxGeometry(w,h,d),[sideM,sideM,opts.open?hidden:sideM,bot,sideM,sideM]);
  base.position.y=h/2;g.add(base);
  if(opts.open){
    var floor=new T.Mesh(new T.PlaneGeometry(w*.96,d*.96),plainMat(spec,{color:'#EADFCB',rough:.9,noCoat:true}));
    floor.rotation.x=-Math.PI/2;floor.position.y=.03;g.add(floor);
  }
  var top=faceMat(spec,d/w,'lid'),ls=plainMat(spec);
  var lid=new T.Mesh(new T.BoxGeometry(w+gap*2,lidH,d+gap*2),[ls,ls,top,ls,ls,ls]);
  var pivot=new T.Group();pivot.add(lid);lid.position.y=lidH/2;pivot.position.y=h-lidH*.55;g.add(pivot);
  g.userData={h:h+lidH*.45,lid:pivot,lidBase:h-lidH*.55,base:base,w:w,d:d,lidH:lidH};
  return g;
}

/* a carton whose front and back are a real photo */
var texLoader=new T.TextureLoader();
function photoBox(url,side,w,h,d,done){
  var sideM=new T.MeshPhysicalMaterial({color:new T.Color(side).convertSRGBToLinear(),roughness:.6,envMapIntensity:.7});
  var face=new T.MeshPhysicalMaterial({color:0xffffff,roughness:.5,clearcoat:.25,clearcoatRoughness:.25});
  texLoader.load(url,function(t){t.encoding=T.sRGBEncoding;t.anisotropy=8;face.map=t;face.needsUpdate=true;if(done)done()});
  var g=new T.Group();g.add(new T.Mesh(new T.BoxGeometry(w,h,d),[sideM,sideM,sideM,sideM,face,face]));return g;
}

/* ---------- studio: renderer, reflections, lights, soft shadow ---------- */
function studioEnv(r){
  var pm=new T.PMREMGenerator(r),s=new T.Scene();
  s.add(new T.Mesh(new T.BoxGeometry(14,9,14),new T.MeshBasicMaterial({color:0x2c2428,side:T.BackSide})));
  var panel=function(w,h,col,k,x,y,z){var mm=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(col).multiplyScalar(k),side:T.DoubleSide}));mm.position.set(x,y,z);mm.lookAt(0,0,0);s.add(mm)};
  panel(7,3.5,0xffffff,5,0,4.4,0);panel(2.4,6,0xffe0b0,4,-6.9,.6,1.5);panel(2.4,6,0xdfe9ff,2.6,6.9,.6,-1.5);panel(5,2,0xffffff,2.2,0,1.2,6.9);panel(3,1.2,0xfff1e0,1.4,2,-1,-6.9);
  var t=pm.fromScene(s,.035).texture;pm.dispose();return t;
}
function shadowTex(){var c=cv(256,256),x=c.getContext('2d'),g=x.createRadialGradient(128,128,8,128,128,128);g.addColorStop(0,'rgba(40,10,30,.55)');g.addColorStop(.55,'rgba(40,10,30,.18)');g.addColorStop(1,'rgba(40,10,30,0)');x.fillStyle=g;x.fillRect(0,0,256,256);return new T.CanvasTexture(c)}
function glowTex(){var c=cv(256,256),x=c.getContext('2d'),g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,236,170,1)');g.addColorStop(.4,'rgba(255,214,120,.55)');g.addColorStop(1,'rgba(255,214,120,0)');x.fillStyle=g;x.fillRect(0,0,256,256);var t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}

function Stage(el,o){
  o=o||{};var self=this;this.el=el;
  var r=this.r=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'high-performance'});
  r.setPixelRatio(DPR);r.outputEncoding=T.sRGBEncoding;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=o.exposure||1.0;r.physicallyCorrectLights=true;
  r.domElement.className='glc';r.domElement.setAttribute('aria-hidden','true');el.appendChild(r.domElement);
  var s=this.scene=new T.Scene();s.environment=studioEnv(r);
  var cam=this.cam=new T.PerspectiveCamera(o.fov||26,1,.1,100);
  this.camPos=o.cam||[0,2.6,10];this.look=o.look||[0,.6,0];
  var key=this.key=new T.DirectionalLight(0xfff4e8,2.4);key.position.set(3,7,5);s.add(key);
  s.add(new T.HemisphereLight(0xffffff,0x3d2235,.55));
  var sh=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:shadowTex(),transparent:true,depthWrite:false}));
  sh.rotation.x=-Math.PI/2;sh.position.y=.002;sh.scale.set(o.shadow||5,o.shadow||5,1);s.add(sh);this.shadow=sh;
  this.root=new T.Group();s.add(this.root);
  this.vis=false;this.dirty=true;this.anim=!!o.anim;this.onFrame=null;
  this.home={cam:this.camPos.slice(),look:this.look.slice()};
  this.setCam=function(){var w=el.clientWidth||1,h=el.clientHeight||1,fit=o.fit||1,narrow=(w/h<1&&!self.close)?(1/(w/h))*.9:1;
    cam.position.set(self.camPos[0]*(self.close?1:narrow),self.camPos[1]*fit*narrow,self.camPos[2]*fit*narrow);cam.lookAt(self.look[0],self.look[1],self.look[2]);cam.updateProjectionMatrix();self.dirty=true};
  var size=function(){var w=el.clientWidth||1,h=el.clientHeight||1;r.setSize(w,h,false);cam.aspect=w/h;self.setCam()};
  this.resize=size;
  new ResizeObserver(size).observe(el);size();
  new IntersectionObserver(function(es){self.vis=es[0].isIntersecting;if(self.vis)self.dirty=true},{rootMargin:'120px'}).observe(el);
  this.tw=null;this.lp=null;
  var last=0;var loop=function(t){var dt=Math.min(.05,(t-last)/1000||0);last=t;
    if(self.tw){var q=cl((t-self.tw.t0)/self.tw.ms),e=ez(q),a=self.tw;
      for(var k=0;k<3;k++){self.camPos[k]=a.fc[k]+(a.tc[k]-a.fc[k])*e;self.look[k]=a.fl[k]+(a.tl[k]-a.fl[k])*e}
      if(a.spin)a.spin.y=a.fy+(a.ty-a.fy)*e;
      self.setCam();if(q>=1)self.tw=null}
    if(self.lp){var lq=cl((t-self.lp)/1500);key.position.x=-7+14*ez(lq);key.intensity=2.4+1.6*Math.sin(lq*Math.PI);self.dirty=true;if(lq>=1){self.lp=null;key.position.x=3;key.intensity=2.4}}
    if(self.vis&&(self.dirty||self.anim||self.tw||self.lp)){if(self.onFrame)self.onFrame(dt);r.render(s,cam);self.dirty=false}
    requestAnimationFrame(loop)};
  requestAnimationFrame(loop);
  el.classList.add('gl');
}
Stage.prototype.focus=function(cam,look,spin,ty,close){
  this.close=!!close;
  this.tw={t0:performance.now(),ms:RM?1:850,fc:this.camPos.slice(),tc:cam,fl:this.look.slice(),tl:look,spin:spin,fy:spin?spin.y:0,ty:spin?(ty!=null?ty:spin.y):0};
};
Stage.prototype.shine=function(){if(!RM)this.lp=performance.now()};

/* drag to turn, gentle idle spin */
function spinner(st,el,start){
  var a={y:start||-.55,v:0,drag:false,lx:0};
  el.addEventListener('pointerdown',function(e){a.drag=true;a.lx=e.clientX;try{el.setPointerCapture(e.pointerId)}catch(_){}});
  el.addEventListener('pointermove',function(e){if(a.drag){a.y+=(e.clientX-a.lx)*.008;a.lx=e.clientX;st.dirty=true}});
  var up=function(){a.drag=false};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
  return a;
}

var scrub=function(track,fn){var busy=false;var run=function(){busy=false;var r=track.getBoundingClientRect(),tot=track.offsetHeight-innerHeight;fn(cl(tot>0?-r.top/tot:0))};
  addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(run)}},{passive:true});addEventListener('resize',run);run()};

var fontsReady=(D.fonts&&D.fonts.ready)?D.fonts.ready:Promise.resolve();
fontsReady.then(function(){

/* ---------- 1. hero: rigid box opens, light spills, cartons rise ---------- */
$$('.boxhero .bstage, .pfig .bstage').forEach(function(el){
  var inHero=!!el.closest('.boxhero');
  var st=new Stage(el,{cam:inHero?[0,5.6,11.8]:[0,4.4,8.4],look:[0,inHero?1.35:.9,0],fov:27,shadow:3.8,anim:false,exposure:.92});
  var spec={color:'plum',name:'Divine Print Pack',fin:{foil:true,lam:'matte',emboss:true}};
  var box=rigid(spec,2.3,1.2,2.3,{open:true});st.root.add(box);
  var u=box.userData;
  var glow=new T.Sprite(new T.SpriteMaterial({map:glowTex(),transparent:true,depthWrite:false,blending:T.AdditiveBlending,opacity:0}));
  glow.scale.set(2.9,2.9,1);glow.position.set(0,1.3,0);st.root.add(glow);
  var pl=new T.PointLight(0xffd88a,0,6,2);pl.position.set(0,1,0);st.root.add(pl);
  /* real cartons the company has printed, built from their photos */
  var risers=[['photos/faces/root-serum.jpg','#EFECE8',.56,1.2,.32,-.7,.15,1.45,-.14],['photos/faces/black-serum.jpg','#ECE9E5',.56,1.23,.32,.7,.12,1.35,.16],['photos/faces/reginald.jpg','#1C1F4A',1.2,.42,.55,0,.35,2.75,0]].map(function(a){
    var c=photoBox(a[0],a[1],a[2],a[3],a[4],function(){st.dirty=true});c.position.set(a[5],a[3]/2+.04,a[6]);c.userData.up=a[7];c.userData.ry=a[8];c.userData.y0=c.position.y;st.root.add(c);return c});
  var p=0,spin=inHero?null:spinner(st,el,-.6);
  var apply=function(){
    var lid=ez(cl((p-.03)/.3)),gl=cl((p-.1)/.3),rise=ez(cl((p-.3)/.38));
    u.lid.position.y=u.lidBase+lid*1.25;u.lid.position.z=-lid*.95;u.lid.rotation.x=-lid*.55;
    glow.material.opacity=gl*.95;pl.intensity=gl*14;
    risers.forEach(function(c){c.position.y=c.userData.y0+rise*c.userData.up;c.rotation.y=rise*c.userData.ry*2;c.visible=rise>.001||lid>.2});
    st.root.rotation.y=spin?spin.y:(-0.56+p*.8);st.dirty=true;
  };
  if(inHero){scrub(el.closest('.boxhero'),function(v){p=RM?Math.max(v,0):v;apply()})}
  else{p=0;st.onFrame=function(){apply()}}
  apply();
});

/* ---------- 2. exploded rigid box ---------- */
$$('.xstage').forEach(function(el){
  var st=new Stage(el,{cam:[0,6.4,13],look:[0,.2,0],fov:27,shadow:3.6,exposure:.92});
  st.shadow.position.y=-1.4;
  var spec={color:'plum',name:'Divine Print Pack',fin:{foil:false,lam:'matte'}};
  var greyM=function(){return plainMat(spec,{color:'#A9A59C',rough:.95,noCoat:true})};
  var L=[];
  var add=function(obj,y0){var g=new T.Group();g.add(obj);g.userData.y0=y0;st.root.add(g);L.push(g);return g};
  // foil D: metal plane cut to the logo shape
  var fc=cv(512,512),fx=fc.getContext('2d');fx.fillStyle='#000';fx.fillRect(0,0,512,512);if(dP){fx.save();fx.translate(256,256);fx.scale(3.6,3.6);fx.translate(-61,-60);fx.fillStyle='#fff';fx.fill(dP,'evenodd');fx.fill(qP);fx.restore()}
  var foil=new T.Mesh(new T.PlaneGeometry(1.2,1.2),new T.MeshPhysicalMaterial({color:new T.Color('#E3BC6E').convertSRGBToLinear(),metalness:1,roughness:.18,alphaMap:new T.CanvasTexture(fc),transparent:true,side:T.DoubleSide}));
  foil.rotation.x=-Math.PI/2;add(foil,.86);
  var lw=new T.Mesh(new T.BoxGeometry(2.38,.44,2.38),plainMat(spec));add(lw,.62);
  var lb=new T.Mesh(new T.BoxGeometry(2.28,.4,2.28),greyM());add(lb,.62);
  var ins=new T.Group();ins.add(new T.Mesh(new T.BoxGeometry(2.2,.3,2.2),plainMat(spec,{color:'#EADFCB',rough:.9,noCoat:true})));
  var hole=new T.Mesh(new T.BoxGeometry(1,.02,1.36),plainMat(spec,{color:'#BFAF94',rough:.95,noCoat:true}));hole.position.y=.151;ins.add(hole);add(ins,.2);
  var bb=new T.Mesh(new T.BoxGeometry(2.22,1.12,2.22),greyM());add(bb,-.3);
  var bw=new T.Mesh(new T.BoxGeometry(2.3,1.2,2.3),plainMat(spec));add(bw,-.3);
  var apply=function(p){var ex=ez(cl((p-.05)/.35));L.forEach(function(g,i){g.position.y=g.userData.y0+(2.5-i)*.74*ex});st.root.rotation.y=-.6+p*.5;st.dirty=true};
  scrub(el.closest('.xtrack'),apply);
});

/* ---------- 3. finish studio: one carton, combinable finishes, close-ups ---------- */
var readFin=function(el){var d=el.dataset;return {lam:d.lam||'matte',foil:d.foil==='1',guv:d.guv==='1',cuv:d.cuv==='1',emboss:d.emb==='1'}};
var views=function(st,w,h,d,rigidBox){
  var dist=Math.max(w,h*.55)*2.4+1.2,front=d/2;
  if(rigidBox){var top=h;return{
    full:{cam:st.home.cam,look:st.home.look,ty:-.5},
    name:{cam:[0,top+dist*.72,dist*.85],look:[0,top,0],ty:0,close:1},
    panel:{cam:[0,top+dist*.72,dist*.85],look:[0,top,0],ty:0,close:1},
    lam:{cam:[dist*.7,top+dist*.55,dist*.95],look:[0,top*.6,0],ty:-.45,close:1}}}
  return{
    full:{cam:st.home.cam,look:st.home.look,ty:-.35},
    name:{cam:[w*.25,h*.72,front+dist*1.1],look:[0,h*.62,front],ty:-.12,close:1},
    panel:{cam:[w*.2,h*.36,front+dist*1.05],look:[0,h*.26,front],ty:-.1,close:1},
    lam:{cam:[w*1.6+1.3,h*1.1,front+dist*1.6],look:[0,h*.5,0],ty:-.55,close:1}};
};
var areaFor={foil:'name',emboss:'name',guv:'name',cuv:'panel',lam:'lam'};
var wireFull=function(host,st,spin,getViews){var fb=host&&host.querySelector('[data-full]');if(fb)fb.addEventListener('click',function(){var v=getViews().full;st.focus(v.cam,v.look,spin,v.ty,false);fb.hidden=true});return fb};

$$('.studio .stage').forEach(function(el){
  var st=new Stage(el,{cam:[0,2.3,7.6],look:[0,.8,0],fov:25,shadow:3.4,anim:false,exposure:.95});
  var grp=new T.Group();st.root.add(grp);
  var W=1.05,H=1.62,Dd=.6,prev=readFin(el),spin=spinner(st,el,-.35),host=el.closest('.studio');
  var vs=function(){return views(st,W,H,Dd,false)};
  var fb=wireFull(host,st,spin,vs);
  var build=function(){
    while(grp.children.length){var o=grp.children.pop();disposeTree(o)}
    var c=carton({color:'plum',name:'Night serum',fin:readFin(el)},W,H,Dd);c.position.y=H/2;grp.add(c);st.dirty=true;
  };
  build();
  new MutationObserver(function(){
    var now=readFin(el),changed=null;
    if(now.lam!==prev.lam)changed='lam';['foil','guv','cuv','emboss'].forEach(function(k){if(now[k]!==prev[k]&&now[k])changed=k});
    prev=now;build();
    if(changed){var v=vs()[areaFor[changed]];st.focus(v.cam,v.look,spin,v.ty,true);setTimeout(function(){st.shine()},700);if(fb)fb.hidden=false}
  }).observe(el,{attributes:true,attributeFilter:['data-lam','data-foil','data-guv','data-cuv','data-emb']});
  st.onFrame=function(){grp.rotation.y=spin.y};
});

/* ---------- 4. box designer ---------- */
var bx=D.getElementById('bxview');
if(bx){
  var st=new Stage(bx,{cam:[0,4.8,10.2],look:[0,.9,0],fov:26,shadow:4.6,anim:false,exposure:.95});
  var grp=new T.Group();st.root.add(grp);
  var spin=spinner(st,bx,-.45),dims={w:1,h:1,d:1,rigid:false};
  var read=function(){
    var v=function(id){var e=D.getElementById(id);return e?e.value:''};
    var on=function(id){var e=D.getElementById(id);return !!(e&&e.checked)};
    var lam=(D.querySelector('input[name=bx-lam]:checked')||{}).value||'matte';
    var style=(D.querySelector('input[name=bx-style]:checked')||{}).value||'Monocarton';
    var col=(D.querySelector('input[name=bx-color]:checked')||{}).value||'plum';
    return {style:style,L:+v('bx-l')||60,W:+v('bx-w')||40,H:+v('bx-h')||150,color:col,name:v('bx-name')||'Your brand',
      fin:{lam:lam,foil:on('bx-foil'),guv:on('bx-guv'),cuv:on('bx-cuv'),emboss:on('bx-emb')}};
  };
  var vs=function(){return views(st,dims.w,dims.h,dims.d,dims.rigid)};
  var fb=wireFull(bx,st,spin,vs);
  var build=function(){
    while(grp.children.length){var o=grp.children.pop();disposeTree(o)}
    var s=read(),mx=Math.max(s.L,s.W,s.H),k=2.6/mx,w=s.L*k,h=s.H*k,d=s.W*k,rg=s.style==='Kappa rigid box';
    var spec={color:s.color,name:s.name,fin:s.fin};
    var obj=rg?rigid(spec,w,h*.78,d):carton(spec,w,h,d);
    if(!rg)obj.position.y=h/2;
    grp.add(obj);dims={w:w,h:rg?obj.userData.h:h,d:d,rigid:rg};
    st.home.look=[0,(rg?h*.45:h/2),0];if(!st.close){st.look=st.home.look.slice();st.setCam()}st.dirty=true;
  };
  var tm=null,lastId='';
  var later=function(e){var t=e&&e.target,id=t?(t.name==='bx-lam'?'lam':(t.id||t.name)):'';clearTimeout(tm);tm=setTimeout(function(){build();
    var area=({'bx-foil':'name','bx-emb':'name','bx-guv':'name','bx-cuv':'panel','lam':'lam'})[id];
    if(area&&(t.type!=='checkbox'||t.checked)){var v=vs()[area];st.focus(v.cam,v.look,spin,v.ty,true);setTimeout(function(){st.shine()},700);if(fb)fb.hidden=false}
    else if(/^bx-(l|w|h)n?$|^bx-style$|^bx-color$/.test(id)){var f=vs().full;st.focus(f.cam,f.look,spin,f.ty,false);if(fb)fb.hidden=true}
  },60)};
  D.getElementById('bx').addEventListener('input',later);D.getElementById('bx').addEventListener('change',later);
  build();
  st.onFrame=function(){grp.rotation.y=spin.y};
}

});
})();
