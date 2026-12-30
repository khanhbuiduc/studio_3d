const fs=require('fs'),vm=require('node:vm'),assert=require('assert/strict');
const html=fs.readFileSync('Studio.html','utf8');
const nodes={};
function el(){
 return {children:[],currentTime:0,classList:{toggle(){}},pause(){},play(){this.on=true},append(...x){this.children.push(...x)},replaceChildren(...x){this.children=x;this.firstChild=x[0]}};
}
const document={createElement:el,getElementById:k=>nodes[k]??=el()};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
for(const [button,starts] of [['b3',[0,15,28,45,63,80,98]],['b4',[0,13.7,27,40.5,55,72,84]]]){
 nodes[button].onclick();
 assert(fs.existsSync(nodes.screening.src));
 assert.equal(nodes.chapters.children.length,7);
 for(let i=0;i<7;i++){
 const [b,l]=nodes.chapters.children[i].children;b.onclick();nodes.screening.ontimeupdate();
 assert.equal(nodes.screening.currentTime,starts[i]);
 if(button==='b3')assert(fs.existsSync(l.href))
 }
 for(let a of [...nodes.links.children,...nodes.resources.children])assert(fs.existsSync(a.href));
}
console.log('Đủ 14 mốc và các liên kết nội bộ.');
