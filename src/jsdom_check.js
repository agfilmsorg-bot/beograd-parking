const {JSDOM,VirtualConsole}=require('jsdom');const fs=require('fs');
let html=fs.readFileSync(process.argv[2],'utf8');
const leaf=fs.readFileSync('/tmp/jsd/node_modules/leaflet/dist/leaflet.js','utf8');
html=html.replace(/<script src="https:\/\/cdnjs[^"]+leaflet[^"]+"><\/script>/,'<script>'+leaf+'</script>');
html=html.replace(/<link[^>]+>/g,'');
const vc=new VirtualConsole();vc.on('jsdomError',e=>console.log('JSDOM ERROR:',e.message,e.detail&&e.detail.stack||''));vc.on('log',m=>console.log('log',m));vc.on('error',m=>console.log('err',m));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://example.test/',
 beforeParse(w){w.ResizeObserver=class{observe(){}};w.navigator.geolocation={getCurrentPosition(s,e){console.log('getCurrentPosition called');setTimeout(()=>s({coords:{latitude:44.8222,longitude:20.4598,accuracy:10}}),100)},watchPosition(){console.log('watchPosition called');return 1},clearWatch(){}};
  Object.defineProperty(w.HTMLElement.prototype,'clientWidth',{get(){return 390}});Object.defineProperty(w.HTMLElement.prototype,'clientHeight',{get(){return 800}});Object.defineProperty(w.HTMLElement.prototype,'offsetHeight',{get(){return 150}});w.SVGSVGElement.prototype.createSVGRect=()=>({});w.SVGElement.prototype.getBBox=()=>({x:0,y:0,width:0,height:0});}});
setTimeout(()=>{const d=dom.window.document;d.getElementById('me').click();console.log('tools top',d.documentElement.style.getPropertyValue('--tools-top'));console.log('title:',d.getElementById('title').textContent,'|',d.getElementById('sub').textContent);console.log('paths:',d.querySelectorAll('path').length);process.exit(0)},1500);
