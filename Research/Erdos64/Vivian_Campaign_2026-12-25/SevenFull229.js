function run(){const ranks=[1,1,2,3],offs=[0,1,2,4],rel=[];for(let s=1;s<16;s++){if(s.toString(2).replace(/0/g,"").length<2)continue;let n=0;for(let x=0;x<128;x++){let p=0,z=0;for(let j=0;j<4;j++){if(s>>j&1)p^=x>>offs[j]&1;if(((x>>offs[j])&((1<<ranks[j])-1))===0)z++}if(!p&&z===2)n++}rel.push([s,4*n])}
function count(rr){let d=rr.reduce((a,b)=>a+b,0),n=0;for(let x=0;x<1<<d;x++){let o=0,z=0;for(let r of rr){if(!((x>>o)&((1<<r)-1)))z++;o+=r}if(z===2)n++}return n*2**(8-d)}
let maxOne=0;for(let a of [1,2,4,8,16,32,64])for(let b of [1,2,4,8,16,32])for(let c of [1,2,4,8,16,32])maxOne=Math.max(maxOne,a+b+c-2*(a*b+a*c+b*c)/256+12);
return {rel,independent1122:count([1,1,2,2]),independent1123:count([1,1,2,3]),maxOneAtMostOneRankTwo:maxOne}}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));