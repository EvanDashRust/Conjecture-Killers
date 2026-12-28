"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const dyad=x=>x>=4&&Number.isInteger(Math.log2(x));
function hit(l,u){for(let D=4;D<=u;D*=2)if(D>=l)return true;return false}
let counts={abstractBands:0,pass:0,deficit:0,forbiddenMiddle:0,appendFixtures:0,appendOptions:0,firstPassage:0};
for(let j=6;j<=11;j++){let P=2**j;for(let d=2;d<=20;d++)for(let b=d;b<=40;b++)for(let r=1;r<=d;r++)for(let a=1;a<=5;a++){
 let l=P-r,u=2*l+a,W=u-l;
 counts.abstractBands++;let ok=!hit(l+d,u+d)&&!hit(l+b,u+b);
 // p much larger than endpoint prices; all tested returns must then be in the same band.
 assert(ok===(d>=r+1&&b<=2*r-a-1),"single band characterization");
 if(ok){counts.pass++;assert(b<=2*d-a-3&&b<=2*d-4,"weighted detour deficit");
  for(let y=2*r-a;y<=P+r;y++){assert(hit(l+y,u+y),"middle forbidden");counts.forbiddenMiddle++}
 }
 }}
for(let d=2;d<=50;d++)for(let b=d;b<=100;b++){
 let P=1024,r=d-1,l=P-r,u=2*l+1;
 assert((!hit(l+d,u+d)&&!hit(l+b,u+b))===(b<=2*d-4),"converse");
 if(b<=2*d-4)counts.deficit++;
}
let seed=346064;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
function sums(A){let s=new Set([0]);for(let a of A){let t=new Set();for(let x of s)for(let y of a)t.add(x+y);s=t}return [...s]}
for(let z=0;z<2500;z++){const M=1+rnd(15),S=[...new Set(Array.from({length:M},()=>rnd(100)))],T=Math.max(101,...S)+4*S.length+10;let forbidden=new Set();for(let x of S)for(let p=4;p<=2*T+Math.max(...S);p*=2)forbidden.add(p-x);let v=T;while(forbidden.has(v))v++;assert(v<=2*T&&S.every(x=>!dyad(x+v)),"arbitrary isolated maximum");counts.appendFixtures++;}
 // Genuine synthetic base: three cycles sharing only a vertex, each one heavy [5,11] and four unit edges.
const menus=Array.from({length:3},()=>[5,6,7,8,9,10,11]);for(let z=0;z<3;z++)assert(menus[z].every(x=>!dyad(x+4)),"base");
for(let scale=1;scale<20;scale++)for(let z=0;z<3;z++){let T=2**scale*100, x=T;while(dyad(x+4))x++;menus[z].push(x);assert(menus[z].every(y=>!dyad(y+4)),"append preserving base");counts.appendOptions++;}
for(let n=2;n<=5;n++){let E=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)E.push([x,y]);for(let mask=0;mask<1<<E.length;mask++){let g=Array.from({length:n},()=>[]);E.forEach(([x,y],i)=>{if(mask>>i&1){g[x].push(y);g[y].push(x)}});let D=0,con=true;for(let s=0;s<n;s++){let d=Array(n).fill(-1),Q=[s];d[s]=0;for(let j=0;j<Q.length;j++)for(let y of g[Q[j]])if(d[y]<0){d[y]=d[Q[j]]+1;Q.push(y)}if(d.includes(-1)){con=false;break}D=Math.max(D,...d)}if(!con)continue;for(let s=0;s<n;s++)for(let t=s+1;t<n;t++){let A=new Set();function dfs(v,S,d){if(v===t){A.add(d);return}for(let y of g[v])if(!(S>>y&1))dfs(y,S|1<<y,d+1)}dfs(s,1<<s,0);const L=[...A].sort((x,y)=>x-y);for(let tau=1;tau<=L.at(-1);tau++){assert(L.find(x=>x>=tau)<=2*tau+2*D+1,"first passage bound");counts.firstPassage++}}}}
console.log(JSON.stringify(counts,null,2));