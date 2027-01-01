// Pass 792: independent literal menu and arithmetic controls.
function assert(x,msg){if(!x)throw Error(msg);}
function paths(edges,a,b){let g={};for(let [x,y] of edges){(g[x]??=[]).push(y);(g[y]??=[]).push(x);}function go(p){let v=p.at(-1);if(v===b)return[p];return g[v].filter(w=>!p.includes(w)).flatMap(w=>go([...p,w]));}return go([a]);}
const pair=[["W*","Y1"],["Y1","x"],["x","Y2"],["W*","u"],["u","Wu"],["Wu","Y2"],["W*","v"],["v","Wv"],["Wv","Y2"],["Pu","u"],["Pv","v"]];
const single=[["x","Y1"],["Y1","W1"],["W1","v"],["v","W2"],["W2","Y2"],["Y2","x"],["P","v"]];
let menus=0,pathCount=0;
for(let [edges,a,b,expected] of [[pair,"Wu","Wv",[2,4,6]],[pair,"Pu","Pv",[4,6,8]],[pair,"Pu","Wu",[2,6]],[pair,"Pu","Wv",[4,6,8]],[single,"W1","W2",[2,4]],[single,"P","W1",[2,6]]]){
 let p=paths(edges,a,b),m=[...new Set(p.map(q=>q.length-1))].sort((a,b)=>a-b);assert(m.join()===expected.join(),"menu");menus++;pathCount+=p.length;console.log(a,b,m.join(","));}
const sets=[[2,4,6],[2,4],[2,6],[4,6,8]];
let intervalTests=0,dyadicTests=0,evenPass=0,oddPass=0;
function power(x){return x>=4&&(x&(x-1))===0;}
function go(v,left,start){if(left===0){let a=0,c=0,s=new Set([0]);for(let i of v){let m=sets[i];a+=m[0];c+=m.at(-1);s=new Set([...s].flatMap(t=>m.map(u=>t+u)));}if(v.every(i=>i===2)){if(v.length%2===0){assert([...s].some(power),"even pass-through");evenPass++;}else{assert(![...s].some(power),"odd pass-through");oddPass++;}return;}for(let j=a;j<=c;j+=2)assert(s.has(j),"sumset gap");intervalTests++;for(let k=0;k<=2;k++)if(v.length>=Math.max(k,2)){assert([...s].some(n=>power(n+2*k)),"external cycle dyadic");dyadicTests++;}return;}for(let i=start;i<sets.length;i++)go([...v,i],left-1,i);}
for(let t=1;t<=20;t++)go([],t,0);
let bills=0;for(let h=1;h<=60;h++)for(let c=1;c<=h;c++)for(let D=0;D<=2*h;D++){let maxInternal=Math.floor(3*(h-c)/2),r=Math.max(0,2*h-D-maxInternal);assert(h+3*c<=2*(r+D),"exit bill");if(c===1)assert(h<=r*(r-1)/2+2*D,"pair bill");bills++;}
console.log(JSON.stringify({menus,pathCount,intervalTests,dyadicTests,evenPass,oddPass,bills},null,2));
