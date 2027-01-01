// Actual synthetic ring socket-surgery cycle lifting controls, not a census.
'use strict';let seed=8352027;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};const ck=(x,m)=>{if(!x)throw Error(m)};
const key=(a,b)=>a<b?a+':'+b:b+':'+a;
function cycles(a){let out=[];for(let s=0;s<a.length;s++)if(a[s].length){let p=[s],seen=new Set([s]);function dfs(){let v=p.at(-1);for(let w of a[v]){if(w===s&&p.length>=3){if(p[1]<p.at(-1))out.push(p.slice());continue}if(w<=s||seen.has(w))continue;seen.add(w);p.push(w);dfs();p.pop();seen.delete(w)}}dfs()}return out}
function simplePath(p,es){return new Set(p).size===p.length&&p.slice(1).every((x,i)=>es.has(key(p[i],x)))}
function cycleOK(p,es){return p.length>=3&&simplePath(p,es)&&es.has(key(p[0],p.at(-1)))}
let hosts=0,variants=0,singleVariants=0,cyclesTotal=0,singleCross=0,liftedCross=0,liftedInternal=0,openedInternal=0,openedSame=0,openedCross=0;
for(let trial=0;trial<160;trial++){let n=0,parts=[],E=[];
for(let i=0;i<3+trial%2;i++){let s=n++,t=n++,vs=[s,t],arms=[];
for(let z=0;z<2;z++){let len=i===0?5+rnd(4):2+rnd(4),p=[s];for(let j=1;j<len;j++)p.push(n++);p.push(t);vs.push(...p.slice(1,-1));for(let j=1;j<p.length;j++)E.push([p[j-1],p[j],i]);arms.push(p)}
if(i===0&&trial%3===0){E.push([arms[0][1],arms[1][1],i],[arms[0].at(-2),arms[1].at(-2),i]);}parts.push({s,t,vs,arms});}
let parent=Array.from({length:n},(_,i)=>i);const root=x=>parent[x]===x?x:root(parent[x]);const merge=(a,b)=>{parent[root(b)]=root(a)};
for(let i=0;i<parts.length;i++){let j=(i+1)%parts.length;if(i===0||j===0)merge(parts[i].t,parts[j].s);else E.push([parts[i].t,parts[j].s,-1]);}
let s=root(parts[0].s),t=root(parts[0].t),R=new Set(parts[0].vs.map(root)),old=new Map();for(let [u,v,i] of E){u=root(u);v=root(v);ck(u!==v&&!old.has(key(u,v)),'ring duplicate');old.set(key(u,v),{u,v,i})}
let N_s=parts[0].arms.map(p=>root(p[1])),N_t=parts[0].arms.map(p=>root(p.at(-2)));hosts++;
for(let z=0;z<2;z++){let removed=key(s,N_s[z]),adj=Array.from({length:n},()=>[]);for(let [k,e] of old)if(k!==removed){adj[e.u].push(e.v);adj[e.v].push(e.u)}singleVariants++;for(let cyc of cycles(adj)){let types=cyc.map((x,i)=>old.get(key(x,cyc[(i+1)%cyc.length])).i);if(types.includes(0)&&types.some(x=>x!==0)){singleCross++;ck(cyc.includes(s)&&cyc.includes(t)&&cyc.includes(N_s[1-z]),'single restriction')}}}
for(let i=0;i<2;i++)for(let j=0;j<2;j++){variants++;let b=N_s[i],d=N_t[j],a=N_s[1-i],c=N_t[1-j];ck(new Set([a,b,c,d,s,t]).size===6,'sockets distinct');let deleted=new Map([...old].filter(([k])=>k!==key(s,b)&&k!==key(t,d)));let qmap=x=>x===d?b:x,NE=new Map(),adj=Array.from({length:n},()=>[]);
for(let e of deleted.values()){let u=qmap(e.u),v=qmap(e.v),k=key(u,v);ck(u!==v&&!NE.has(k),'fusion duplicate');NE.set(k,e);adj[u].push(v);adj[v].push(u)}
for(let cyc of cycles(adj)){cyclesTotal++;let h=cyc.indexOf(b);if(h<0){ck(cycleOK(cyc,deleted),'unmerged lift');if(cyc.some(x=>R.has(x)&&x!==s&&x!==t)&&cyc.some(x=>!R.has(x)))liftedCross++;else liftedInternal++;continue}
let p=cyc.slice(h).concat(cyc.slice(0,h)),first=NE.get(key(b,p[1])),last=NE.get(key(b,p.at(-1))),choose=e=>e.u===b||e.v===b?b:d;let f=choose(first),l=choose(last);
if(f===l){p[0]=f;ck(cycleOK(p,deleted),'same preimage lift');if(p.some(x=>R.has(x)&&x!==s&&x!==t)&&p.some(x=>!R.has(x))){liftedCross++;ck(p.includes(a)&&p.includes(c),'both kept exits')}else liftedInternal++;continue}
p[0]=f;p.push(l);if(f===d)p.reverse();ck(p[0]===b&&p.at(-1)===d&&simplePath(p,deleted),'mixed opens');
if(p.every(x=>R.has(x))){openedInternal++;ck(!p.includes(s)&&!p.includes(t),'ports leaves inside');ck(simplePath([s,...p,t],old),'discarded terminal path');}
else {let is=p.indexOf(s),it=p.indexOf(t);ck(is>0&&it>0,'external traversal ports');let first=p.slice(0,Math.min(is,it)+1),external=p.slice(Math.min(is,it),Math.max(is,it)+1),last=p.slice(Math.max(is,it));ck(external.slice(1,-1).every(x=>!R.has(x))&&first.every(x=>R.has(x))&&last.every(x=>R.has(x)),'three disjoint parts');if(is<it){openedSame++;ck(cycleOK(first,old)&&cycleOK(last,old),'local cycles');ck(first.length+last.length===p.length-1-(external.length-1)+2,'same price');}else{openedCross++;let p1=[s,...first],p2=[...last,t];ck(simplePath(p1,old)&&simplePath(p2,old),'mixed terminal routes');ck(p1.slice(1,-1).every(x=>!p2.slice(1,-1).includes(x)),'mixed independence');ck(p1.length+p2.length-2===p.length-1-(external.length-1)+2,'cross price');}}
}}}
console.log(JSON.stringify({hosts,variants,singleVariants,cyclesTotal,singleCross,liftedCross,liftedInternal,openedInternal,openedSame,openedCross}));
