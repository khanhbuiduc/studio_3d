const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('render/Duyet-kich-ban.html','utf8');
const code=html.split('<script>')[1].split('</script>')[0];
const els={};
function element(){return {classList:{add(){},remove(){}},append(){},setAttribute(){},getBoundingClientRect(){return {top:0,bottom:50}},play(){this.paused=false;this.onplay();return Promise.resolve()},pause(){this.paused=true;this.onpause()},currentTime:0,paused:true}}
const document={createElement:element,getElementById:id=>els[id]??=element(),addEventListener(){}};
vm.runInNewContext(code+';globalThis.shots=shots;globalThis.buttons=buttons;',global.ctx={document});
assert.equal(ctx.buttons.length,27);
for(let i=0;i<27;i++){
 ctx.buttons[i].onclick();
 assert.equal(els.audio.currentTime,ctx.shots[i].at);
 assert.equal(els.act.textContent,ctx.shots[i].act);
 assert.equal(els.words.textContent,ctx.shots[i].line||'…');
}
els.prev.onclick();assert.equal(els.audio.currentTime,88);
els.loop.onclick();els.audio.currentTime=91.1;els.audio.ontimeupdate();assert.equal(els.audio.currentTime,88);
els.loop.onclick();els.seek.oninput({target:{value:40.5}});assert.equal(els.audio.currentTime,40.5);
els.speed.onchange({target:{value:'1.2'}});assert.equal(els.audio.playbackRate,1.2);
els.toggle.onclick();assert(els.audio.paused);
const sound=Buffer.from(html.match(/base64,([^"]+)/)[1],'base64');
assert(sound.equals(fs.readFileSync('render/Doc-thu-V4.m4a')));
console.log('27 scenes, seeking, repeat, speed, embedded audio OK');
