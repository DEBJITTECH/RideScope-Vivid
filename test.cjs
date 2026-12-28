const fs=require('fs'),assert=require('assert');
let html=fs.readFileSync('RideScope_Vivid.html','utf8'), elements={}, inputs=Array.from({length:6},()=>({value:'',selectedIndex:0}));
const document={querySelector:k=>k=='#period'?inputs[5]:(elements[k]??={}),querySelectorAll:()=>inputs};
require('node:vm').runInNewContext(html.split('<script>')[1].split('</script>')[0]+ `
assert(data.length===12000 && $('#cards').innerHTML.includes('12,000'));
for(let v of ['', 'Auto','Bike','Uber XL']){
 selects[1].value=v;
 for(page=0;page<6;page++){
 render();assert($('#charts').innerHTML.length>50);assert(!/NaN|undefined|Infinity/.test($('#charts').innerHTML+$('#cards').innerHTML));
 if(v==='Auto')assert(active.length>0 && active.every(r=>r[6]==='Auto'));
 }
}
selects[1].value='';selects[2].value='UPI';selects[5].selectedIndex=1;page=2;render();assert(active.length>0 && active.every(r=>r[14]==='UPI'));assert($('#charts').innerHTML.includes('Q4'));
selects[2].value='Unspecified';page=3;render();assert(active.length>0 && active.every(r=>!r[14]));
selects[2].value='none';render();assert(active.length===0 && $('#charts').innerHTML==='');
console.log('Dashboard checks passed')
`,{document,assert,console});
