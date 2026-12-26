function mixedTrianglePropagation(shapes,options={}){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(ban.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap;
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&(m&F[1]))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(F[a]&b)return -1;return enc(a|b,0,W(s)&&W(t))};
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 let patterns=[],slots=[1,2,3,5,6,7,9,10,11];for(let mask=0;mask<1<<9;mask++){let d=slots.filter((_,i)=>mask>>i&1),w=slots.filter((_,i)=>!(mask>>i&1));if(d.some(x=>[2,6].some(k=>d.includes((x+k)%12)))||w.some(x=>w.includes((x+1)%12)))continue;let Dp=[],Cw=[];for(let p of [0,4,8]){let m=0;for(let i of d){let a=(i-p+12)%12;m|=(1<<a)|(1<<(12-a))}Dp.push(m);Cw.push(w.includes((p+11)%12)&&w.includes((p+1)%12));}patterns.push({d,w,Dp,Cw})}
 function triangle(s,t,p){let a=shift(D(s),1),b=shift(D(t),1);if(p.Cw[1]&&W(s)||p.Cw[2]&&W(t))return -1;if(F[p.Dp[1]]&a||F[p.Dp[2]]&b||F[shift(a,4)]&b||F[shift(a,8)]&b)return -1;return enc(p.Dp[0]|shift(a,4)|shift(a,8)|shift(b,4)|shift(b,8),0,p.Cw[0]);}
 // Root types 0 ordinary, 1 triangle allows parent F, 2 triangle forbids parent F.
 let S=[new Set([0]),new Set(),new Set()],rows=[];
 function paths(rootS){let all=new Set,plain4=new Set,F4=new Set;
 for(let type=0;type<3;type++){
 let U=[new Set(rootS[type]),new Set()];
 for(let l=2;l<=(type?4:16);l++){
  let R=[new Set,new Set];for(let f=0;f<=1;f++)for(let s of U[f]){
   for(let d=0;d<=1;d++){let z=one(s,d,1-d);if(z>=0)R[f].add(z);}
   if(type!==2)for(let h of H){let z=two(s,h);if(z>=0)R[1].add(z)}
  }U=R;if(l===4){for(let s of U[0])plain4.add(s);for(let s of U[1])F4.add(s)}if(l%4===0)for(let s of [...U[0],...U[1]])all.add(s)
 }
 }
 return {all,plain4,F4}}
 for(let k=0;k<30;k++){
 let E=paths(S),O=new Set(),T=[new Set,new Set];let aa=[...E.all];for(let i=0;i<aa.length;i++)for(let j=i;j<aa.length;j++){let a=two(aa[i],aa[j]);if(a>=0)O.add(a)}
 for(let f=0;f<=1;f++){let L=[...E.plain4],R=[...(f?E.F4:E.plain4)];for(let s of L)for(let t of R)for(let p of patterns){let a=triangle(s,t,p);if(a>=0)T[f].add(a);if(f){a=triangle(t,s,p);if(a>=0)T[f].add(a)}}}
 S=[O,...T];rows.push({height:k+1,all:E.all.size,plain4:E.plain4.size,F4:E.F4.size,ordinary:O.size,triangleParentF:T[0].size,triangleNoParentF:T[1].size});if(!S.some(s=>s.size))break
 }
 return {patterns:patterns.length,rows,last:S.map(s=>s.size)}
}
function mixedTriangleLiteral(shapes){
 const banned=new Set([2,6,14]),uniq=xs=>[...new Set(xs.filter(x=>x<=14))].sort((a,b)=>a-b);
 const state=(d,w,c)=>({d:uniq(d),w:!!w,c});
 const key=s=>s.d.join('.')+'|'+(+s.w)+'|'+s.c;
 const proj=s=>s.d.join('.')+'|'+(+s.w)+'|'+(s.c===2?1:0);
 const add=(M,s)=>{if(s)M.set(key(s),s)};
 const bad=(a,b,r)=>a.some(i=>b.some(j=>banned.has(i+j+r)));
 const leaf=state([],0,0),H=new Map(shapes.map(h=>{let s=state(h.depths,h.w,h.wc);return[key(s),s]}));
 function unary(s,d,w){if(w&&(s.w||s.c===2))return null;if(d&&s.d.some(k=>banned.has(k+1)))return null;return state(s.d.map(x=>x+1).concat(d?[0]:[]),w,+s.w)}
 function pair(s,t){if(bad(s.d,t.d,2))return null;return state(s.d.concat(t.d).map(x=>x+1),false,+s.w+(+t.w))}
 const patterns=[];let slots=[1,2,3,5,6,7,9,10,11];
 for(let mask=0;mask<1<<9;mask++){
  let d=slots.filter((_,i)=>mask>>i&1),w=slots.filter((_,i)=>!(mask>>i&1));
  let valid=true;for(let i of d)for(let j of d)if(i!==j&&banned.has((j-i+12)%12))valid=false;
  for(let i of w)if(w.includes((i+1)%12))valid=false;if(valid)patterns.push({d,w})
 }
 function arc(i,j){let a=(j-i+12)%12;return [a,12-a]}
 function combineTriangle(s,t,p){
  let roots=[4,8],arms=[s,t],res=p.d.flatMap(i=>arc(0,i));
  for(let i=0;i<2;i++){let r=roots[i],a=arms[i];if(Number(p.w.includes((r+1)%12))+Number(p.w.includes((r+11)%12))+Number(a.w)>2)return null;
   for(let d of p.d)for(let x of a.d)if(arc(r,d).some(l=>banned.has(l+1+x)))return null;
   for(let x of a.d)res.push(...arc(0,r).map(l=>l+1+x))
  }
  for(let x of s.d)for(let y of t.d)if(arc(4,8).some(l=>banned.has(l+2+x+y)))return null;
  return state(res,false,Number(p.w.includes(1))+Number(p.w.includes(11)))
 }
 let S=[new Map([[key(leaf),leaf]]),new Map(),new Map()],rows=[],calls=0;
 for(let depth=1;depth<=8;depth++){
  let all=new Map,plain4=new Map,F4=new Map;
  for(let ty=0;ty<3;ty++){
   let U=[S[ty],new Map()];
   for(let l=2;l<=(ty?4:16);l++){
    let R=[new Map,new Map];for(let f=0;f<2;f++)for(let a of U[f].values()){
      for(let d=0;d<=1;d++)add(R[f],unary(a,d,1-d));
      if(ty!==2)for(let h of H.values())add(R[1],pair(a,h));
    }
    U=R;if(l===4){for(let a of U[0].values())add(plain4,a);for(let a of U[1].values())add(F4,a)}
    if(l%4===0)for(let a of [...U[0].values(),...U[1].values()])add(all,a)
   }
  }
  const O=new Map,T=[new Map,new Map];for(let s of all.values())for(let t of all.values()){calls++;add(O,pair(s,t))}
  for(let f=0;f<2;f++)for(let s of plain4.values())for(let t of (f?F4:plain4).values())for(let p of patterns){calls++;add(T[f],combineTriangle(s,t,p));if(f)add(T[f],combineTriangle(t,s,p))}
  S=[O,...T];const count=M=>new Set([...M.values()].map(proj)).size;
  rows.push({height:depth,all:count(all),plain4:count(plain4),F4:count(F4),ordinary:count(O),triangleParentF:count(T[0]),triangleNoParentF:count(T[1]),literalRootCounts:S.map(x=>x.size)});
  if(!S.some(s=>s.size))break
 }
 return {patterns:patterns.length,calls,rows,last:S.map(x=>x.size)}
}
function mixedEven4Literal(shapes){
 const banned=new Set([2,6,14]),uniq=xs=>[...new Set(xs.filter(x=>x<=14))].sort((a,b)=>a-b);
 const state=(d,w,c)=>({d:uniq(d),w:!!w,c});
 const key=s=>s.d.join('.')+'|'+(+s.w)+'|'+s.c;
 const proj=s=>s.d.join('.')+'|'+(+s.w)+'|'+(s.c===2?1:0);
 const add=(M,s)=>{if(s)M.set(key(s),s)};
 const bad=(a,b,r)=>a.some(i=>b.some(j=>banned.has(i+j+r)));
 const leaf=state([],0,0),H=new Map(shapes.map(h=>{let s=state(h.depths,h.w,h.wc);return[key(s),s]}));
 function unary(s,d,w){if(w&&(s.w||s.c===2))return null;if(d&&s.d.some(k=>banned.has(k+1)))return null;return state(s.d.map(x=>x+1).concat(d?[0]:[]),w,+s.w)}
 function pair(s,t){if(bad(s.d,t.d,2))return null;return state(s.d.concat(t.d).map(x=>x+1),false,+s.w+(+t.w))}
 const patterns=[];let slots=[1,2,3,5,6,7,9,10,11];
 for(let mask=0;mask<1<<9;mask++){
  let d=slots.filter((_,i)=>mask>>i&1),w=slots.filter((_,i)=>!(mask>>i&1));
  let valid=true;for(let i of d)for(let j of d)if(i!==j&&banned.has((j-i+12)%12))valid=false;
  for(let i of w)if(w.includes((i+1)%12))valid=false;if(valid)patterns.push({d,w})
 }
 function arc(i,j){let a=(j-i+12)%12;return [a,12-a]}
 function combineTriangle(s,t,p){
  let roots=[4,8],arms=[s,t],res=p.d.flatMap(i=>arc(0,i));
  for(let i=0;i<2;i++){let r=roots[i],a=arms[i];if(Number(p.w.includes((r+1)%12))+Number(p.w.includes((r+11)%12))+Number(a.w)>2)return null;
   for(let d of p.d)for(let x of a.d)if(arc(r,d).some(l=>banned.has(l+1+x)))return null;
   for(let x of a.d)res.push(...arc(0,r).map(l=>l+1+x))
  }
  for(let x of s.d)for(let y of t.d)if(arc(4,8).some(l=>banned.has(l+2+x+y)))return null;
  return state(res,false,Number(p.w.includes(1))+Number(p.w.includes(11)))
 }
 let S=[new Map([[key(leaf),leaf]]),new Map(),new Map()],rows=[],calls=0;
 for(let depth=1;depth<=8;depth++){
  let all=new Map,plain4=new Map,F4=new Map;
  for(let ty=0;ty<3;ty++){
   let U=[S[ty],new Map()];
   for(let l=2;l<=(ty?4:16);l++){
    let R=[new Map,new Map];for(let f=0;f<2;f++)for(let a of U[f].values()){
      for(let d=0;d<=1;d++)add(R[f],unary(a,d,1-d));
      if(ty!==2)for(let h of H.values())add(R[1],pair(a,h));
    }
    U=R;if(l===4){for(let a of U[0].values())add(plain4,a);for(let a of U[1].values())add(F4,a)}
    if(l%2===0&&l>=4)for(let a of [...U[0].values(),...U[1].values()])add(all,a)
   }
  }
  const O=new Map,T=[new Map,new Map];for(let s of all.values())for(let t of all.values()){calls++;add(O,pair(s,t))}
  for(let f=0;f<2;f++)for(let s of plain4.values())for(let t of (f?F4:plain4).values())for(let p of patterns){calls++;add(T[f],combineTriangle(s,t,p));if(f)add(T[f],combineTriangle(t,s,p))}
  S=[O,...T];const count=M=>new Set([...M.values()].map(proj)).size;
  rows.push({height:depth,all:count(all),plain4:count(plain4),F4:count(F4),ordinary:count(O),triangleParentF:count(T[0]),triangleNoParentF:count(T[1]),literalRootCounts:S.map(x=>x.size)});
  if(!S.some(s=>s.size))break
 }
 return {patterns:patterns.length,calls,rows,last:S.map(x=>x.size)}
}
function mixedAll4Literal(shapes){
 const banned=new Set([2,6,14]),uniq=xs=>[...new Set(xs.filter(x=>x<=14))].sort((a,b)=>a-b);
 const state=(d,w,c)=>({d:uniq(d),w:!!w,c});
 const key=s=>s.d.join('.')+'|'+(+s.w)+'|'+s.c;
 const proj=s=>s.d.join('.')+'|'+(+s.w)+'|'+(s.c===2?1:0);
 const add=(M,s)=>{if(s)M.set(key(s),s)};
 const bad=(a,b,r)=>a.some(i=>b.some(j=>banned.has(i+j+r)));
 const leaf=state([],0,0),H=new Map(shapes.map(h=>{let s=state(h.depths,h.w,h.wc);return[key(s),s]}));
 function unary(s,d,w){if(w&&(s.w||s.c===2))return null;if(d&&s.d.some(k=>banned.has(k+1)))return null;return state(s.d.map(x=>x+1).concat(d?[0]:[]),w,+s.w)}
 function pair(s,t){if(bad(s.d,t.d,2))return null;return state(s.d.concat(t.d).map(x=>x+1),false,+s.w+(+t.w))}
 const patterns=[];let slots=[1,2,3,5,6,7,9,10,11];
 for(let mask=0;mask<1<<9;mask++){
  let d=slots.filter((_,i)=>mask>>i&1),w=slots.filter((_,i)=>!(mask>>i&1));
  let valid=true;for(let i of d)for(let j of d)if(i!==j&&banned.has((j-i+12)%12))valid=false;
  for(let i of w)if(w.includes((i+1)%12))valid=false;if(valid)patterns.push({d,w})
 }
 function arc(i,j){let a=(j-i+12)%12;return [a,12-a]}
 function combineTriangle(s,t,p){
  let roots=[4,8],arms=[s,t],res=p.d.flatMap(i=>arc(0,i));
  for(let i=0;i<2;i++){let r=roots[i],a=arms[i];if(Number(p.w.includes((r+1)%12))+Number(p.w.includes((r+11)%12))+Number(a.w)>2)return null;
   for(let d of p.d)for(let x of a.d)if(arc(r,d).some(l=>banned.has(l+1+x)))return null;
   for(let x of a.d)res.push(...arc(0,r).map(l=>l+1+x))
  }
  for(let x of s.d)for(let y of t.d)if(arc(4,8).some(l=>banned.has(l+2+x+y)))return null;
  return state(res,false,Number(p.w.includes(1))+Number(p.w.includes(11)))
 }
 let S=[new Map([[key(leaf),leaf]]),new Map(),new Map()],rows=[],calls=0;
 for(let depth=1;depth<=8;depth++){
  let all=new Map,plain4=new Map,F4=new Map;
  for(let ty=0;ty<3;ty++){
   let U=[S[ty],new Map()];
   for(let l=2;l<=(ty===2?4:ty===1?5:17);l++){
    let R=[new Map,new Map];for(let f=0;f<2;f++)for(let a of U[f].values()){
      for(let d=0;d<=1;d++)add(R[f],unary(a,d,1-d));
      if(ty!==2)for(let h of H.values())add(R[1],pair(a,h));
    }
    U=R;if(l===4){for(let a of U[0].values())add(plain4,a);for(let a of U[1].values())add(F4,a)}if(l===5){for(let a of [...U[0].values(),...U[1].values()])add(F4,a)}
    if(l>=4)for(let a of [...U[0].values(),...U[1].values()])add(all,a)
   }
  }
  const O=new Map,T=[new Map,new Map];for(let s of all.values())for(let t of all.values()){calls++;add(O,pair(s,t))}
  for(let f=0;f<2;f++)for(let s of plain4.values())for(let t of (f?F4:plain4).values())for(let p of patterns){calls++;add(T[f],combineTriangle(s,t,p));if(f)add(T[f],combineTriangle(t,s,p))}
  S=[O,...T];const count=M=>new Set([...M.values()].map(proj)).size;
  rows.push({height:depth,all:count(all),plain4:count(plain4),F4:count(F4),ordinary:count(O),triangleParentF:count(T[0]),triangleNoParentF:count(T[1]),literalRootCounts:S.map(x=>x.size)});
  if(!S.some(s=>s.size))break
 }
 return {patterns:patterns.length,calls,rows,last:S.map(x=>x.size)}
}
function evenCycleArms(shapes,options={}){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(ban.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap;
 const forbidden=(a,b,o=0)=>!!(F[shift(a,o)]&b);
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let all=[],plain=[],S=new Set([0]),T=new Set([0]);
 for(let l=2;l<=16;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l%2===0){all.push(...[...S].map(s=>({l,s,dep:shift(D(s),1)})));plain.push(...[...T].map(s=>({l,s,dep:shift(D(s),1)})));}}
 let stats={cycles:0,baseStates:0,extendCalls:0,accepted:0},rows=[];
 function test(parts){let n=parts.reduce((a,b)=>a+b,0);if([4,8].includes(n))return;
 let ports=[0];for(let l of parts.slice(0,-1))ports.push(ports.at(-1)+l);
 // To avoid overcount, enumerate entry at port 0 only, all ordered rotations included elsewhere.
 let entry=0,slots=Array.from({length:n},(_,i)=>i).filter(i=>!ports.includes(i)),anti=n/2;if(!slots.includes(anti))anti=-1;let rest=slots.filter(i=>i!==anti),row={parts,n,base:0,valid:0,lens:{},sample:null,extra:{}};
 function run(d,w,h){
  for(let x of d)if([2,6,14].some(k=>k<n&&d.has((x+k)%n)))return;
  for(let x of w)if(w.has((x+1)%n))return;
  if(h){if(h.w&&w.has((anti+n-1)%n)&&w.has((anti+1)%n))return;
    for(let x of d){let arc=(x-anti+n)%n;for(let k of h.depths)if(ban.includes(k+1+arc)||ban.includes(k+1+n-arc))return;}
  }
  row.base++;stats.baseStates++;
  let portMask={},nbr={};for(let p of ports){let m=0;for(let x of d){let a=(x-p+n)%n;m|=(1<<a)|(1<<(n-a));}if(h){let a=(anti-p+n)%n,hd=h.depths.reduce((x,i)=>x|(1<<i),0);m|=shift(hd,1+a)|shift(hd,1+n-a)}portMask[p]=m&cap;nbr[p]=Number(w.has((p+n-1)%n))+Number(w.has((p+1)%n))}
  let pOpts=Object.fromEntries(ports.map(p=>[p,(p===entry?all:plain).filter(o=>!(W(o.s)&&nbr[p]>=2)&&!forbidden(o.dep,portMask[p]))]));
  if(ports.some(p=>!pOpts[p].length))return;
  function extend(ps,i,ch,tag){
   stats.extendCalls++;
   if(i===ps.length){if(tag===null){row.valid++;stats.accepted++;let k=ch.map(o=>o.l).join(",");row.lens[k]=(row.lens[k]||0)+1;row.sample??={D:[...d],W:[...w],F:h?.shape||null,arms:ch.slice()}}else row.extra[tag]=(row.extra[tag]||0)+1;return}
   let p=ps[i];for(let a of pOpts[p]){let wc=nbr[p]+W(a.s),ok=true;for(let j=0;j<i;j++){
    if(ps[j]===p){wc+=W(ch[j].s);if(forbidden(a.dep,ch[j].dep))ok=false}
    else{let arc=(ps[j]-p+n)%n;if(forbidden(a.dep,ch[j].dep,arc)||forbidden(a.dep,ch[j].dep,n-arc))ok=false}
   }if(ok&&wc<=2)extend(ps,i+1,[...ch,a],tag)}
  }
  extend(ports,0,[],null);
  if(options.extra)for(let p of ports)extend([...ports,p],0,[],p);
 }
 for(let mask=0;mask<1<<rest.length;mask++){let d=new Set(rest.filter((_,i)=>mask>>i&1)),w=new Set(rest.filter((_,i)=>!(mask>>i&1)));
  if(anti<0)run(d,w,null);else{d.add(anti);run(d,w,null);d.delete(anti);w.add(anti);run(d,w,null);w.delete(anti);for(let h of shapes)run(d,w,h)}
 }
 rows.push(row);stats.cycles++;
 }
 if(options.parts)for(let p of options.parts)test(p);else{function rec(parts,s){if(parts.length>=3)test(parts);for(let l=2;s+l<=14;l+=2)rec([...parts,l],s+l)}rec([],0)}
 return{stats,rows};
}
function general4CycleArms(shapes,options={}){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(ban.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap;
 const forbidden=(a,b,o=0)=>!!(F[shift(a,o)]&b);
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let all=[],plain=[],S=new Set([0]),T=new Set([0]);
 for(let l=2;l<=17;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l>=4){all.push(...[...S].map(s=>({l,s,dep:shift(D(s),1)})));plain.push(...[...T].map(s=>({l,s,dep:shift(D(s),1)})));}}
 let stats={cycles:0,baseStates:0,extendCalls:0,accepted:0},rows=[];
 function test(parts){let n=parts.reduce((a,b)=>a+b,0);if([4,8].includes(n))return;
 let ports=[0];for(let l of parts.slice(0,-1))ports.push(ports.at(-1)+l);
 // To avoid overcount, enumerate entry at port 0 only, all ordered rotations included elsewhere.
 let entry=0,slots=Array.from({length:n},(_,i)=>i).filter(i=>!ports.includes(i)),anti=n/2;if(!slots.includes(anti))anti=-1;let rest=slots.filter(i=>i!==anti),row={parts,n,base:0,valid:0,lens:{},sample:null,extra:{}};
 function run(d,w,h){
  for(let x of d)if([2,6,14].some(k=>k<n&&d.has((x+k)%n)))return;
  for(let x of w)if(w.has((x+1)%n))return;
  if(h){if(h.w&&w.has((anti+n-1)%n)&&w.has((anti+1)%n))return;
    for(let x of d){let arc=(x-anti+n)%n;for(let k of h.depths)if(ban.includes(k+1+arc)||ban.includes(k+1+n-arc))return;}
  }
  row.base++;stats.baseStates++;
  let portMask={},nbr={};for(let p of ports){let m=0;for(let x of d){let a=(x-p+n)%n;m|=(1<<a)|(1<<(n-a));}if(h){let a=(anti-p+n)%n,hd=h.depths.reduce((x,i)=>x|(1<<i),0);m|=shift(hd,1+a)|shift(hd,1+n-a)}portMask[p]=m&cap;nbr[p]=Number(w.has((p+n-1)%n))+Number(w.has((p+1)%n))}
  let pOpts=Object.fromEntries(ports.map(p=>[p,(p===entry?all:plain).filter(o=>!(W(o.s)&&nbr[p]>=2)&&!forbidden(o.dep,portMask[p]))]));
  if(ports.some(p=>!pOpts[p].length))return;
  function extend(ps,i,ch,tag){
   stats.extendCalls++;
   if(i===ps.length){if(tag===null){row.valid++;stats.accepted++;let k=ch.map(o=>o.l).join(",");row.lens[k]=(row.lens[k]||0)+1;row.sample??={D:[...d],W:[...w],F:h?.shape||null,arms:ch.slice()}}else row.extra[tag]=(row.extra[tag]||0)+1;return}
   let p=ps[i];for(let a of pOpts[p]){let wc=nbr[p]+W(a.s),ok=true;for(let j=0;j<i;j++){
    if(ps[j]===p){wc+=W(ch[j].s);if(forbidden(a.dep,ch[j].dep))ok=false}
    else{let arc=(ps[j]-p+n)%n;if(forbidden(a.dep,ch[j].dep,arc)||forbidden(a.dep,ch[j].dep,n-arc))ok=false}
   }if(ok&&wc<=2)extend(ps,i+1,[...ch,a],tag)}
  }
  extend(ports,0,[],null);
  if(options.extra)for(let p of ports)extend([...ports,p],0,[],p);
 }
 for(let mask=0;mask<1<<rest.length;mask++){let d=new Set(rest.filter((_,i)=>mask>>i&1)),w=new Set(rest.filter((_,i)=>!(mask>>i&1)));
  if(anti<0)run(d,w,null);else{d.add(anti);run(d,w,null);d.delete(anti);w.add(anti);run(d,w,null);w.delete(anti);for(let h of shapes)run(d,w,h)}
 }
 rows.push(row);stats.cycles++;
 }
 if(options.parts)for(let p of options.parts)test(p);else{function rec(parts,s){if(parts.length>=3)test(parts);for(let l=2;s+l<=14;l+=2)rec([...parts,l],s+l)}rec([],0)}
 return{stats,rows};
}
function theta6Arms(shapes){
 function comps(n){if(!n)return [[]];let a=[];for(let x of [2,4])if(x<=n)for(let t of comps(n-x))a.push([x,...t]);return a}
 const ban=new Set([2,6,14]),rows=[];
 const cap=(1<<15)-1,enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if([...ban].some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap,forbidden=(a,b,o=0)=>!!(F[shift(a,o)]&b);
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let all=[],plain=[],S=new Set([0]),T=new Set([0]);for(let l=2;l<=16;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l%2===0){all.push(...[...S].map(s=>({l,s,dep:shift(D(s),1)})));plain.push(...[...T].map(s=>({l,s,dep:shift(D(s),1)})));}}

 function test(parts){let adj=[[],[]],logical=[0,1],interiors=[];
 function add(){adj.push([]);return adj.length-1}
 function link(u,v){adj[u].push(v);adj[v].push(u)}
 for(let p of parts){let a=0;for(let j=0;j<p.length;j++){let b=j===p.length-1?1:add();if(j<p.length-1)logical.push(b);for(let k=1;k<p[j];k++){let c=add();interiors.push(c);link(a,c);a=c}link(a,b);a=b}}
 let N=adj.length,dist=Array.from({length:N},()=>Array.from({length:N},()=>new Set));for(let a=0;a<N;a++){function dfs(i,l,m){dist[a][i].add(l);for(let j of adj[i])if(!(m&(1<<j)))dfs(j,l+1,m|(1<<j))}dfs(a,0,1<<a)}
 let ok=0,configs=0,sample=null,roots=0;
 for(let root of logical){let fsites=interiors.filter(v=>dist[root][v].size===1),marks=new Map;roots++;
  function rec(i,D,W,Fs){if(i===interiors.length){configs++; // F trees cross constraints include all paths between their bases
   function sub(j,sel){if(j===Fs.length){
  const ports=logical.filter(v=>adj[v].length===2),opts=ports.map(v=>{
   let dmask=0;for(let x of D)for(let l of dist[v][x])if(l<=14)dmask|=1<<l;
   for(let [x,h] of sel)for(let l of dist[v][x])for(let k of h.depths)if(l+k+1<=14)dmask|=1<<(l+k+1);
   let wc=adj[v].filter(w=>W.has(w)).length;
   return (dist[root][v].size===1?all:plain).filter(a=>!((a.s>>1&1)&&wc>=2)&&!forbidden(a.dep,dmask))
  });
  function outer(k,chosen){if(k===ports.length){ok++;sample??={root,D:[...D],W:[...W],Fs:sel.map(([v,h])=>[v,h.shape]),arms:chosen.slice()};return}let v=ports[k];for(let a of opts[k]){let good=true;for(let l=0;l<k;l++)for(let len of dist[v][ports[l]])if(forbidden(a.dep,chosen[l].dep,len))good=false;if(good)outer(k+1,[...chosen,a])}}
  outer(0,[]);return}
    let v=Fs[j];for(let h of shapes){if(h.w&&adj[v].filter(a=>W.has(a)).length>=2)continue;let good=true;
     for(let x of D)for(let d of h.depths)for(let l of dist[x][v])if(ban.has(d+1+l))good=false;
     for(let [u,t] of sel)for(let a of h.depths)for(let b of t.depths)for(let l of dist[u][v])if(ban.has(a+b+2+l))good=false;
     if(good)sub(j+1,[...sel,[v,h]])}
   }sub(0,[]);return}
   let v=interiors[i];if(![...D].some(u=>[...dist[u][v]].some(l=>ban.has(l)))){D.add(v);rec(i+1,D,W,Fs);D.delete(v)}
   if(!adj[v].some(u=>W.has(u))&&!adj[v].some(u=>adj[u].filter(w=>W.has(w)).length>=2)){W.add(v);rec(i+1,D,W,Fs);W.delete(v)}
   if(fsites.includes(v))rec(i+1,D,W,[...Fs,v])
  }rec(0,new Set(),new Set(),[])
 }
 rows.push({parts,roots,configs,ok,sample})
 }
 for(let a of comps(6))for(let b of comps(6))for(let c of comps(6))test([a,b,c]);
 
 return rows;
}
function theta210Arms(shapes){
 function comps(n){if(!n)return [[]];let a=[];for(let x of [2,4])if(x<=n)for(let t of comps(n-x))a.push([x,...t]);return a}
 const ban=new Set([2,6,14]),rows=[];
 const cap=(1<<15)-1,enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if([...ban].some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap,forbidden=(a,b,o=0)=>!!(F[shift(a,o)]&b);
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let all=[],plain=[],S=new Set([0]),T=new Set([0]);for(let l=2;l<=16;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l%2===0){all.push(...[...S].map(s=>({l,s,dep:shift(D(s),1)})));plain.push(...[...T].map(s=>({l,s,dep:shift(D(s),1)})));}}

 function test(parts){let adj=[[],[]],logical=[0,1],interiors=[];
 function add(){adj.push([]);return adj.length-1}
 function link(u,v){adj[u].push(v);adj[v].push(u)}
 for(let p of parts){let a=0;for(let j=0;j<p.length;j++){let b=j===p.length-1?1:add();if(j<p.length-1)logical.push(b);for(let k=1;k<p[j];k++){let c=add();interiors.push(c);link(a,c);a=c}link(a,b);a=b}}
 let N=adj.length,dist=Array.from({length:N},()=>Array.from({length:N},()=>new Set));for(let a=0;a<N;a++){function dfs(i,l,m){dist[a][i].add(l);for(let j of adj[i])if(!(m&(1<<j)))dfs(j,l+1,m|(1<<j))}dfs(a,0,1<<a)}
 let ok=0,configs=0,sample=null,roots=0;
 for(let root of logical){let fsites=interiors.filter(v=>dist[root][v].size===1),marks=new Map;roots++;
  function rec(i,D,W,Fs){if(i===interiors.length){configs++; // F trees cross constraints include all paths between their bases
   function sub(j,sel){if(j===Fs.length){
  const ports=logical.filter(v=>adj[v].length===2),opts=ports.map(v=>{
   let dmask=0;for(let x of D)for(let l of dist[v][x])if(l<=14)dmask|=1<<l;
   for(let [x,h] of sel)for(let l of dist[v][x])for(let k of h.depths)if(l+k+1<=14)dmask|=1<<(l+k+1);
   let wc=adj[v].filter(w=>W.has(w)).length;
   return (dist[root][v].size===1?all:plain).filter(a=>!((a.s>>1&1)&&wc>=2)&&!forbidden(a.dep,dmask))
  });
  function outer(k,chosen){if(k===ports.length){ok++;sample??={root,D:[...D],W:[...W],Fs:sel.map(([v,h])=>[v,h.shape]),arms:chosen.slice()};return}let v=ports[k];for(let a of opts[k]){let good=true;for(let l=0;l<k;l++)for(let len of dist[v][ports[l]])if(forbidden(a.dep,chosen[l].dep,len))good=false;if(good)outer(k+1,[...chosen,a])}}
  outer(0,[]);return}
    let v=Fs[j];for(let h of shapes){if(h.w&&adj[v].filter(a=>W.has(a)).length>=2)continue;let good=true;
     for(let x of D)for(let d of h.depths)for(let l of dist[x][v])if(ban.has(d+1+l))good=false;
     for(let [u,t] of sel)for(let a of h.depths)for(let b of t.depths)for(let l of dist[u][v])if(ban.has(a+b+2+l))good=false;
     if(good)sub(j+1,[...sel,[v,h]])}
   }sub(0,[]);return}
   let v=interiors[i];if(![...D].some(u=>[...dist[u][v]].some(l=>ban.has(l)))){D.add(v);rec(i+1,D,W,Fs);D.delete(v)}
   if(!adj[v].some(u=>W.has(u))&&!adj[v].some(u=>adj[u].filter(w=>W.has(w)).length>=2)){W.add(v);rec(i+1,D,W,Fs);W.delete(v)}
   if(fsites.includes(v))rec(i+1,D,W,[...Fs,v])
  }rec(0,new Set(),new Set(),[])
 }
 rows.push({parts,roots,configs,ok,sample})
 }
 for(let a of comps(10))for(let b of comps(10))test([[2],a,b]);
 
 return rows;
}
const shapes=[{"shape":"11()","d":1,"w":1,"wc":0,"depths":[0],"height":0,"order":1,"leaves":1,"D":1,"W":1,"branch":0,"maxChildren":0},{"shape":"10(11())","d":1,"w":0,"wc":1,"depths":[0,1],"height":1,"order":2,"leaves":1,"D":2,"W":1,"branch":0,"maxChildren":1},{"shape":"01(10(11()))","d":0,"w":1,"wc":0,"depths":[1,2],"height":2,"order":3,"leaves":1,"D":2,"W":2,"branch":0,"maxChildren":1},{"shape":"00(01(10(11())),11())","d":0,"w":0,"wc":2,"depths":[1,2,3],"height":3,"order":5,"leaves":2,"D":3,"W":3,"branch":1,"maxChildren":2},{"shape":"00(01(10(11())),10(11()))","d":0,"w":0,"wc":1,"depths":[1,2,3],"height":3,"order":6,"leaves":2,"D":4,"W":3,"branch":1,"maxChildren":2},{"shape":"00(00(01(10(11())),11()),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":7,"leaves":3,"D":4,"W":4,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(11())),10(11())),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":8,"leaves":3,"D":5,"W":4,"branch":2,"maxChildren":2},{"shape":"01(00(01(10(11())),10(11())))","d":0,"w":1,"wc":0,"depths":[2,3,4],"height":4,"order":7,"leaves":2,"D":4,"W":4,"branch":1,"maxChildren":2},{"shape":"01(00(00(01(10(11())),11()),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":8,"leaves":3,"D":4,"W":5,"branch":2,"maxChildren":2},{"shape":"01(00(00(01(10(11())),10(11())),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":9,"leaves":3,"D":5,"W":5,"branch":2,"maxChildren":2},{"shape":"10(01(00(01(10(11())),10(11()))))","d":1,"w":0,"wc":1,"depths":[0,3,4,5],"height":5,"order":8,"leaves":2,"D":5,"W":4,"branch":1,"maxChildren":2},{"shape":"01(10(01(00(01(10(11())),10(11())))))","d":0,"w":1,"wc":0,"depths":[1,4,5,6],"height":6,"order":9,"leaves":2,"D":5,"W":5,"branch":1,"maxChildren":2},{"shape":"00(01(10(01(00(01(10(11())),10(11()))))),01(10(11())))","d":0,"w":0,"wc":2,"depths":[2,3,5,6,7],"height":7,"order":13,"leaves":3,"D":7,"W":7,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11())","d":0,"w":0,"wc":1,"depths":[1,3,4,6,7,8],"height":8,"order":15,"leaves":4,"D":8,"W":8,"branch":3,"maxChildren":2},{"shape":"01(00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11()))","d":0,"w":1,"wc":0,"depths":[2,4,5,7,8,9],"height":9,"order":16,"leaves":4,"D":8,"W":9,"branch":3,"maxChildren":2}];
if(typeof module!=="undefined")module.exports={mixedTrianglePropagation,mixedTriangleLiteral,mixedEven4Literal,mixedAll4Literal,evenCycleArms,general4CycleArms,theta6Arms,theta210Arms,shapes};