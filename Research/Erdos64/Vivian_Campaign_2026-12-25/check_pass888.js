"use strict";
function ck(x,msg){if(!x)throw Error(msg||"check")}
function graph(){return new Map()}
function edge(g,a,b){ck(a!==b);if(!g.has(a))g.set(a,new Set());if(!g.has(b))g.set(b,new Set());ck(!g.get(a).has(b),"parallel");g.get(a).add(b);g.get(b).add(a)}
function drop(g,v){for(const u of g.get(v))g.get(u).delete(v);g.delete(v)}
function suppress(g,v){const [a,b,...rest]=g.get(v);ck(a!==undefined&&b!==undefined&&!rest.length&&a!==b);drop(g,v);edge(g,a,b)}
function menu(g,s,t){let values=new Set();function dfs(v,seen,l){if(v===t){values.add(l);return}for(const w of g.get(v))if(!seen.has(w)){seen.add(w);dfs(w,seen,l+1);seen.delete(w)}}dfs(s,new Set([s]),0);return values}
function cycles(g){let values=new Set();const labels=[...g.keys()],idx=new Map(labels.map((x,i)=>[x,i]));for(const s of labels){function dfs(v,seen,l){for(const w of g.get(v)){if(w===s&&l>=2)values.add(l+1);else if(idx.get(w)>idx.get(s)&&!seen.has(w)){seen.add(w);dfs(w,seen,l+1);seen.delete(w)}}}dfs(s,new Set([s]),0)}return values}
function carrier(g,id,blocks,ident,splits,wideS,wideT,defect){const pref=id+":";let prior=null,first,last,cut=0;for(let i=0;i<blocks;i++){let a=pref+i+"a",b=pref+i+"b",u=pref+i+"u",v=pref+i+"v";if(i===0&&wideS)a="s";if(i===blocks-1&&wideT)b="t";const shared=i>0&&i-1<ident&&!splits.has(i-1);if(shared)a=prior;for(const [x,y] of [[a,u],[a,v],[b,u],[b,v],[u,v]])edge(g,x,y);if(i===0)first=a;if(i&& !shared)edge(g,prior,a);prior=b;last=b}
if(!wideS)edge(g,"s",first);if(!wideT)edge(g,last,"t");
if(defect){let a=pref+"0u",b=pref+"0v";g.get(a).delete(b);g.get(b).delete(a);edge(g,a,pref+"q");edge(g,b,pref+"q")}
}
const cases=[];let count=0, preserved=0, shifted=0, oneDefect=0;
for(let fA=0;fA<=2;fA++)for(let fB=0;fB<=2;fB++)for(let aS=0;aS<=1;aS++)for(let aT=0;aT<=1;aT++)for(let bS=0;bS<=1;bS++)for(let bT=0;bT<=1;bT++)for(let defect of [false,true]){
const params=[[fA,aS,aT],[fB,bS,bT]],g=graph();carrier(g,"A",3,fA,new Set(),aS,aT,defect);carrier(g,"B",3,fB,new Set(),bS,bT,false);const old=cycles(g);const ga=graph(),gb=graph();carrier(ga,"A",3,fA,new Set(),aS,aT,defect);carrier(gb,"B",3,fB,new Set(),bS,bT,false);const inner=new Set([...cycles(ga),...cycles(gb)]),ma=menu(ga,"s","t"),mb=menu(gb,"s","t");
const low=["s","t"].filter(v=>g.get(v).size===2),b=low.length,r=Math.max(0,b-(defect?0:1));const oldOrder=g.size;count++;
for(let n=r;n<=b;n++)for(let u=0;u<=fA;u++)for(let v=0;v<=fB;v++){
if(u+v>n)continue;
const h=graph();carrier(h,"A",3,fA,new Set(Array.from({length:u},(_,i)=>i)),aS,aT,defect);carrier(h,"B",3,fB,new Set(Array.from({length:v},(_,i)=>i)),bS,bT,false);
for(const x of low.slice(0,n))suppress(h,x);
ck(h.size===oldOrder+u+v-n);
let bad=0;for(const neighbors of h.values()){ck(neighbors.size>=2,"degree below 2");if(neighbors.size===2)bad++}ck(bad<=1,"two low sites");
const actual=cycles(h), expected=new Set(inner);for(const x of ma)for(const y of mb)expected.add(x+y+u+v-n);ck(actual.size===expected.size,"wrong spectrum size");for(const length of actual)ck(expected.has(length),"wrong exact spectrum");
if(u+v===n){for(const length of actual)ck(old.has(length),"not exact");preserved++;}else shifted++;
if(defect)oneDefect++;
}}
console.log(JSON.stringify({pairs:count,exactPreserved:preserved,shifted,retainedDefect:oneDefect,status:"PASS",note:"fixture surgery; no claim fixtures avoid powers of two"}));