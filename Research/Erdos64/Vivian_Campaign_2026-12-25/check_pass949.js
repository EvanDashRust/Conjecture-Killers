// Pass949 exact serial product absorption with pair-dependent endpoint shifts.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=171;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
let cases=0,compatible=0,highCases=0,gaps=0;
function power(a,b){for(let p=4;p<=b;p*=2)if(p>=a)return true;return false;}
for(let trial=0;trial<8000;trial++){
 const k=2+rnd()%4,W=4+rnd()%12,sigma=rnd()%3;if(W<2*sigma)continue;
 const l=2+rnd()%15,u=l+W;
 const menu=Array.from({length:k},()=>{let a=1+rnd()%6;return [...new Set([a,a+rnd()%18,a+rnd()%24])].sort((x,y)=>x-y);});
 const mins=menu.map(a=>a[0]),t=mins.reduce((a,b)=>a+b,0),P=menu.reduce((a,b)=>a+b.at(-1),0);
 if(power(t+l,t+u))continue;let T=4;while(T<t+l)T*=2;const g=T-(t+u);if(g<=0)continue;
 const shift=menu[0].map((_,i)=>menu.at(-1).map((_,j)=>i===0&&j===0?0:(rnd()%(2*sigma+1))-sigma));
 // Check all actual combinations remain dyadic-free in this numerical model.
 let all=true;
 function dfs(i,total,first,last){if(i===k){const e=shift[first][last];if(power(total+l+e,total+u+e))all=false;return;}
 for(let j=0;j<menu[i].length&&all;j++)dfs(i+1,total+menu[i][j],i===0?j:first,i===k-1?j:last);}
 dfs(0,0,0,0);cases++;if(!all)continue;compatible++;
 const tops=menu.map((a,i)=>{let cut=i===0||i===k-1?W-2*sigma+1:W+1,j=0;while(j+1<a.length&&a[j+1]-a[j]<=cut)j++;if(j+1<a.length)gaps++;return a[j];});
 let mid=tops.slice(1,-1).reduce((s,v,i)=>s+v-mins[i+1],0);
 assert(mid<g,"middle bank");assert(tops[0]-mins[0]<g+sigma&&tops.at(-1)-mins.at(-1)<g+sigma,"endpoint bank");
 assert(tops.reduce((a,b)=>a+b,0)<t+3*g+2*sigma,"cluster tops");
 if(P>=t+3*g+2*sigma){highCases++;assert(menu.some((a,i)=>a.at(-1)>tops[i]),"no high slot");}
}
console.log(JSON.stringify({cases,compatible,highCases,gaps}));