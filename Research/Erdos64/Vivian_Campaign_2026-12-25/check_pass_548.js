// Pass 548 finite controls; no repository code executed.
const result = (()=>{
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t}return a}
let seed=548;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function connected(a,deleted=-1,ports=null){let n=a.length,seen=new Set;for(let i=0;i<n;i++){if(i===deleted||seen.has(i))continue;let stack=[i],has=false;seen.add(i);while(stack.length){let j=stack.pop();if(ports&&ports[j].some(x=>true))has=true;for(let k of a[j])if(k!==deleted&&!seen.has(k)){seen.add(k);stack.push(k)}}if(ports&&!has)return false;if(!ports&&seen.size<n-(deleted>=0?1:0))return false}return true}
function test(a,ports,coords){let g=0,paths=0,mask=0;function walk(start,v,seen,l){for(let t of ports[v])if(t!==start){g=gcd(g,l+2-Math.abs(coords[t]-coords[start]));paths++}for(let u of a[v])if(!(seen>>u&1))walk(start,u,seen|1<<u,l+1)}
for(let i=0;i<a.length;i++)for(let t of ports[i])walk(t,i,1<<i,0);return {g,paths}}
let ct=0,pc=0,ded=0,single=0,dupCt=0,dupPaths=0,dupb=[];
for(let n=1;n<=5;n++){let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);
for(let m=0;m<1<<es.length;m++){let a=Array.from({length:n},()=>[]);es.forEach(([i,j],k)=>{if(m>>k&1){a[i].push(j);a[j].push(i)}});if(!connected(a))continue;
// distinct labelled contacts, minimum full degree three and no terminal-free deletion component
for(let r=0;r<12;r++){let count=0,ports=a.map(x=>Array.from({length:Math.max(0,3-x.length)+rand(2)},()=>count++));if(count<2||a.some((_,i)=>!connected(a,i,ports)))continue;
let perm=Array.from({length:count},(_,i)=>i);for(let i=count-1;i>0;i--){let j=rand(i+1);[perm[i],perm[j]]=[perm[j],perm[i]]}let coords=[],v=0;for(let i=0;i<count;i++){v+=1+rand(20);coords[perm[i]]=v}let x=test(a,ports,coords);if(x.g<1||x.g>2)throw Error(JSON.stringify({a,ports,coords,x}));ct++;pc+=x.paths;if(n===1)single++;if(a.every((_,i)=>connected(a,i)))ded++;
}
for(let r=0;r<80;r++){let pcount=2+rand(5),ports=a.map(x=>{let count=Math.max(0,3-x.length)+rand(2),s=new Set;while(s.size<Math.min(count,pcount))s.add(rand(pcount));return [...s]});
if(a.some((x,i)=>x.length+ports[i].length<3)||new Set(ports.flat()).size<2||a.some((_,i)=>!connected(a,i,ports)))continue;
let coords=[],v=0;for(let i=0;i<pcount;i++){v+=1+rand(10);coords[i]=v}let x=test(a,ports,coords);dupCt++;dupPaths+=x.paths;if((x.g<1||x.g>2)&&dupb.length<8)dupb.push({a,ports,coords,x})}
}}
return {ct,pc,ded,single,dupCt,dupPaths,dupb}
})();
console.log(JSON.stringify(result,null,2));
