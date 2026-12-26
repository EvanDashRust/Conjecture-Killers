function modulusFourDP(shapes,options={}){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(ban.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap,bad=(a,b,o=0)=>!!(F[shift(a,o)]&b);
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&bad(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(bad(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 const profiles=[[2,2,2,2,2,2],[2,2,2,2,4],[2,2,4,4],[4,4,4]];
 function permutations(a){let out=[];function go(r,left){if(!left.length){out.push(r);return}let seen=new Set;for(let i=0;i<left.length;i++)if(!seen.has(left[i])){seen.add(left[i]);go([...r,left[i]],left.filter((_,j)=>j!==i))}}go([],a);return out}
 let modules=[];
 function arc(a,b){if(a===b)return[0];let x=(b-a+12)%12;return[x,12-x]}
 for(let ls of profiles.flatMap(permutations)){
  let ports=[0];for(let l of ls.slice(0,-1))ports.push(ports.at(-1)+l);let internal=Array.from({length:12},(_,i)=>i).filter(i=>!ports.includes(i)),anti=internal.includes(6)?6:-1,rest=internal.filter(i=>i!==anti);
  function add(d,w,h){
   for(let x of d)if([2,6].some(k=>d.has((x+k)%12)))return;
   for(let x of w)if(w.has((x+1)%12))return;
   if(h){if(h.w&&w.has((anti+11)%12)&&w.has((anti+1)%12))return;
    for(let x of d)for(let a of arc(anti,x))for(let k of h.depths)if(ban.includes(a+1+k))return;}
   let masks=[],nW=[];for(let p of ports){let m=0;for(let x of d)for(let a of arc(p,x))m|=1<<a;if(h)for(let a of arc(p,anti))for(let k of h.depths)if(a+k+1<=14)m|=1<<(a+k+1);masks.push(m&cap);nW.push(Number(w.has((p+1)%12))+Number(w.has((p+11)%12)))}
   modules.push({ports,masks,nW,d:[...d],w:[...w],shape:h?.shape||null,ls});
  }
  for(let m=0;m<1<<rest.length;m++){let d=new Set(rest.filter((_,i)=>m>>i&1)),w=new Set(rest.filter((_,i)=>!(m>>i&1)));
   if(anti<0)add(d,w,null);else{d.add(anti);add(d,w,null);d.delete(anti);w.add(anti);add(d,w,null);w.delete(anti);for(let h of shapes)add(d,w,h)}
  }
 }
 function arms(S,standalone=false){
  let all=new Set,shortPlain=new Set,shortF=new Set;
  for(let type=0;type<3;type++){
    let U=[new Set(S[type]),new Set()];
    for(let l=2;l<=(type?4:16);l++){
     let R=[new Set,new Set];for(let f=0;f<=1;f++)for(let s of U[f]){
       for(let d=0;d<=1;d++){let z=one(s,d,1-d);if(z>=0)R[f].add(z)}
       if(type!==2)for(let h of H){let z=two(s,h);if(z>=0)R[1].add(z)}
     }
     U=R;if(l===2||l===4){for(let s of U[0])shortPlain.add(s);for(let s of U[1])shortF.add(s)}
     if(l%2===0)for(let s of [...U[0],...U[1]])all.add(s)
    }
  }
  return {all,shortPlain,shortF}
 }
 const stubArms=arms([new Set([0]),new Set(),new Set()]);
 // Incoming edge's port and two outgoing ports can repeat only at exception port 0.
 // Actual selected/omitted strands have private interiors. Include at least one stub for every port not represented.
 function compose(E){
  let root=[new Set,new Set],calls=0,complete=0,modcount=0,sp=[...E.shortPlain],sf=[...E.shortF],stp=[...stubArms.shortPlain],stf=[...stubArms.shortF];
  for(let m of modules){
   let p=m.ports,opts=Array.from({length:p.length},(_,i)=>[...sp,...(i===0?sf:[])].filter(s=>!(m.nW[i]===2&&W(s))&&!bad(shift(D(s),1),m.masks[i])));
   let stub=Array.from({length:p.length},(_,i)=>[...stp,...(i===0?stf:[])].filter(s=>!(m.nW[i]===2&&W(s))&&!bad(shift(D(s),1),m.masks[i])));
   let cp=0;
   for(let parent=0;parent<p.length;parent++){
    for(let a=0;a<p.length;a++)for(let b=a;b<p.length;b++){
     if(parent!==0&&(a===parent||b===parent)||a!==0&&a===b)continue;
     if(!opts[a].length||!opts[b].length)continue;
     const slots=[{p:a,options:opts[a]},{p:b,options:opts[b]}];
     if(options.stubs)for(let j=0;j<p.length;j++)if(j!==parent&&j!==a&&j!==b)slots.push({p:j,options:stub[j]});
     if(slots.some(x=>!x.options.length))continue;
     slots.sort((a,b)=>a.options.length-b.options.length);
     let wc=m.nW.slice(),chosen=[];
     function go(j){
      if(j===slots.length){
       complete++;cp++;let d=m.masks[parent];for(let [u,s] of chosen)for(let o of arc(p[parent],p[u]))d|=shift(D(s),1+o);
       root[parent===0?0:1].add(enc(d&cap,0,wc[parent]===2));return
      }
      let u=slots[j].p;
      for(let s of slots[j].options){calls++;let w=W(s),d=shift(D(s),1);if(wc[u]+w>2)continue;
       if(chosen.some(([v,t])=>arc(p[u],p[v]).some(o=>bad(d,shift(D(t),1),o))))continue;
       wc[u]+=w;chosen.push([u,s]);go(j+1);chosen.pop();wc[u]-=w;
      }
     }go(0);
    }
   }
   if(cp)modcount++;
  }
  return{root,calls,complete,modcount}
 }
 let S=[new Set([0]),new Set(),new Set()],rows=[];
 for(let depth=1;depth<=30;depth++){
  let E=arms(S),O=new Set,all=[...E.all];for(let i=0;i<all.length;i++)for(let j=i;j<all.length;j++){let a=two(all[i],all[j]);if(a>=0)O.add(a)}
  let c=compose(E);S=[O,...c.root];rows.push({depth,all:E.all.size,plain:E.shortPlain.size,F:E.shortF.size,ordinary:O.size,cycleF:S[1].size,cyclePlain:S[2].size,calls:c.calls,complete:c.complete,modules:c.modcount});
  if(!S.some(s=>s.size))break;
 }
 return {modules:modules.length,stubs:!!options.stubs,rows,last:S.map(s=>s.size)}
}
function modulusFourLiteral(shapes){
 const badSet=new Set([2,6,14]),pool=[],index=new Map;
 const uniq=a=>[...new Set(a.filter(x=>x>=0&&x<=14))].sort((x,y)=>x-y);
 function state(d,w,c){d=uniq(d);let k=d.join('.')+'|'+(+w)+'|'+c;if(!index.has(k)){index.set(k,pool.length);pool.push({d,w:!!w,c,mask:d.reduce((m,x)=>m|(1<<x),0)})}return index.get(k)}
 const proj=i=>{let s=pool[i];return s.d.join('.')+'|'+(+s.w)+'|'+(+ (s.c===2))};
 const count=S=>new Set([...S].map(proj)).size;
 const H=[...new Set(shapes.map(h=>state(h.depths,h.w,h.wc)))],empty=state([],false,0);
 const badCache=new Map;
 function bad(a,b,o){let k=a.mask+32768*(b.mask+32768*o);if(badCache.has(k))return badCache.get(k);
  let x=a.d.some(i=>b.d.some(j=>badSet.has(i+j+o)));badCache.set(k,x);return x;
 }
 function unary(i,d,w){let s=pool[i];if(w&&(s.w||s.c===2))return -1;if(d&&s.d.some(k=>badSet.has(k+1)))return -1;return state(s.d.map(k=>k+1).concat(d?[0]:[]),w,+s.w)}
 function pair(i,j){let a=pool[i],b=pool[j];if(bad(a,b,2))return -1;return state(a.d.concat(b.d).map(k=>k+1),false,+a.w+(+b.w))}
 function add(S,s){if(s>=0)S.add(s)}
 function permutations(a){let out=[];function go(r,left){if(!left.length){out.push(r);return}let seen=new Set;for(let i=0;i<left.length;i++)if(!seen.has(left[i])){seen.add(left[i]);go([...r,left[i]],left.filter((_,j)=>j!==i))}}go([],a);return out}
 function parseTree(shape){let pos=0,nodes=[],edges=[];function rec(p){let d=+shape[pos++],w=+shape[pos++];pos++;let i=nodes.length;nodes.push({d,w});if(p>=0)edges.push([p,i]);while(shape[pos]!==')'){rec(i);if(shape[pos]===',')pos++}pos++}rec(-1);return{nodes,edges}}
 const trees=shapes.map(h=>parseTree(h.shape)),modules=[];
 function arc(a,b){if(a===b)return[0];let d=(b-a+12)%12;return[d,12-d]}
 for(let ls of [[2,2,2,2,2,2],[2,2,2,2,4],[2,2,4,4],[4,4,4]].flatMap(permutations)){
  let ports=[0];for(let l of ls.slice(0,-1))ports.push(ports.at(-1)+l);let bival=Array.from({length:12},(_,i)=>i).filter(i=>!ports.includes(i)),anti=bival.includes(6)?6:-1,rest=bival.filter(i=>i!==anti);
  function inspect(markD,markW,tree){
   let N=12+(tree?tree.nodes.length:0),adj=Array.from({length:N},()=>[]),Dset=new Set(markD),Wset=new Set(markW);
   const link=(u,v)=>{adj[u].push(v);adj[v].push(u)};for(let i=0;i<12;i++)link(i,(i+1)%12);
   if(tree){link(anti,12);for(let [u,v] of tree.edges)link(12+u,12+v);tree.nodes.forEach((x,i)=>{if(x.d)Dset.add(12+i);if(x.w)Wset.add(12+i)})}
   for(let i=0;i<N;i++){let c=adj[i].filter(j=>Wset.has(j)).length;if(c>2||c&&Wset.has(i))return}
   function paths(x,collect){let seen=new Set([x]),ans=[];function go(i,l){if(Dset.has(i)){if(collect)ans.push(l);else if(i!==x&&badSet.has(l))return true}if(l>=14)return false;for(let j of adj[i])if(!seen.has(j)){seen.add(j);if(go(j,l+1))return true;seen.delete(j)}return false}let fail=go(x,0);return collect?ans:fail}
   for(let d of Dset)if(paths(d,false))return;
   let portState=ports.map(p=>state(paths(p,true),false,adj[p].filter(j=>Wset.has(j)).length));modules.push({ports,portState});
  }
  for(let m=0;m<1<<rest.length;m++){let d=rest.filter((_,i)=>m>>i&1),w=rest.filter((_,i)=>!(m>>i&1));
   if(anti<0)inspect(d,w,null);else{inspect([...d,anti],w,null);inspect(d,[...w,anti],null);for(let t of trees)inspect(d,w,t)}
  }
 }
 function arms(S){
 let long=new Set,plain=new Set,F=new Set;
 for(let ty=0;ty<3;ty++){
   let U=[new Set(S[ty]),new Set()];
   for(let l=2;l<=(ty?4:16);l++){
    let R=[new Set,new Set];for(let f=0;f<=1;f++)for(let s of U[f]){for(let d=0;d<=1;d++)add(R[f],unary(s,d,1-d));if(ty!==2)for(let h of H)add(R[1],pair(s,h))}
    U=R;if(l===2||l===4){for(let s of U[0])plain.add(s);for(let s of U[1])F.add(s)}if(l%2===0)for(let s of [...U[0],...U[1]])long.add(s)
   }
 }
 return {long,plain,F}
 }
 const stub=arms([new Set([empty]),new Set(),new Set()]);
 let S=[new Set([empty]),new Set(),new Set()],rows=[];
 for(let iteration=1;iteration<=8;iteration++){
  let E=arms(S),O=new Set,T=[new Set,new Set],calls=0,completions=0;
  for(let a of E.long)for(let b of E.long)add(O,pair(a,b));
  for(let m of modules){
   let p=m.ports,ps=m.portState.map(i=>pool[i]),opts=p.map((_,i)=>[...E.plain,...(i===0?E.F:[])].filter(s=>!(ps[i].c===2&&pool[s].w)&&!bad(ps[i],pool[s],1)));
   let st=p.map((_,i)=>[...stub.plain,...(i===0?stub.F:[])].filter(s=>!(ps[i].c===2&&pool[s].w)&&!bad(ps[i],pool[s],1)));
   for(let x=0;x<p.length;x++)for(let y=0;y<p.length;y++)for(let z=y;z<p.length;z++){
    if(x!==0&&(y===x||z===x)||y!==0&&y===z)continue;
    let list=[{port:y,set:opts[y]},{port:z,set:opts[z]}];for(let i=0;i<p.length;i++)if(i!==x&&i!==y&&i!==z)list.push({port:i,set:st[i]});
    if(list.some(a=>!a.set.length))continue;
    list.sort((a,b)=>a.set.length-b.set.length);
    let Wcnt=ps.map(s=>s.c),chosen=[];
    function join(i){
     if(i===list.length){
      completions++;let d=ps[x].d.slice();for(let [v,j] of chosen)for(let k of pool[j].d)for(let l of arc(p[x],p[v]))d.push(k+1+l);
      add(T[x?1:0],state(d,false,Wcnt[x]));return
     }
     let v=list[i].port;for(let j of list[i].set){calls++;let s=pool[j];if(Wcnt[v]+Number(s.w)>2)continue;
      if(chosen.some(([u,k])=>arc(p[u],p[v]).some(l=>bad(pool[k],s,l+2))))continue;
      Wcnt[v]+=Number(s.w);chosen.push([v,j]);join(i+1);chosen.pop();Wcnt[v]-=Number(s.w)
     }
    }join(0);
   }
  }
  S=[O,...T];rows.push({depth:iteration,all:count(E.long),plain:count(E.plain),F:count(E.F),ordinary:count(O),cycleF:count(T[0]),cyclePlain:count(T[1]),calls,completions,full:S.map(x=>x.size)});
  if(!S.some(x=>x.size))break;
 }
 return {modules:modules.length,pool:pool.length,rows,last:S.map(x=>x.size),cache:badCache.size}
}
function parallelEvenScreen(shapes,g){
 let rows=[],ban=[2,6,14],pow=n=>n>=4&&(n&(n-1))===0;
 for(let l=1;l<=17;l++)for(let h=l;h<=17;h++){
  if(l===1&&h===1||pow(l+h)||(l-h)%g)continue;let n=l+h,slots=Array.from({length:n},(_,i)=>i).filter(i=>i!==0&&i!==l),anti=n%2===0&&slots.includes(n/2)?n/2:-1,rest=slots.filter(x=>x!==anti);
  // D/W words max4; reject too long intervals before branching.
  let breaks=[0,l,n,...(anti>=0?[anti]:[])].sort((a,b)=>a-b);if(breaks.some((b,i)=>i&&b-breaks[i-1]>5))continue;
  let count=0,active=0,unsafe=0,fs=0,examples=[];for(let m=0;m<1<<rest.length;m++){let d=new Set(rest.filter((_,i)=>m>>i&1)),w=new Set(rest.filter((_,i)=>!(m>>i&1)));
   function test(F){for(let x of d)for(let a of ban)if(a<n&&d.has((x+a)%n))return;for(let x of w)if(w.has((x+1)%n))return;if(F){if(F.w&&w.has((anti+1)%n)&&w.has((anti+n-1)%n))return;for(let x of d)for(let k of F.depths){let a=(x-anti+n)%n;if(ban.includes(a+k+1)||ban.includes(n-a+k+1))return}}
    count++;if(F)fs++;let diff=[...d].map(x=>Math.abs(n-2*x)),safe=diff.every(f=>f===2||[3,4].includes(f)&&diff.some(k=>k%f));if(safe&&!F)active++;else{unsafe++;if(examples.length<6)examples.push({D:[...d],W:[...w],F:F?.shape||null,diff})}
   }
   if(anti<0)test(null);else{d.add(anti);test(null);d.delete(anti);w.add(anti);test(null);w.delete(anti);for(let F of shapes)test(F)}
  }if(count)rows.push({l,h,count,active,unsafe,fs,examples})
 }return rows
}
function evenArmChain(q,k){
 const ban=new Set([2,6,14]),pow=n=>n>=4&&(n&(n-1))===0;
 let words={};for(let l=1;l<=5;l++){words[l]=[];for(let m=0;m<1<<(l-1);m++){let s=Array.from({length:l-1},(_,i)=>m>>i&1?'D':'W').join('');if(!s.includes('WW')&&![...s].some((c,i)=>c==='D'&&s[i+2]==='D'))words[l].push(s)}}
 const adj=Array.from({length:k+1},()=>[]),mark=Array(k+1).fill('.');let N=k+1,tests=0,valid=0,examples=[];
 function link(a,b){adj[a].push(b);adj[b].push(a)}
 function paths(root){let out=Array.from({length:adj.length},()=>new Set),seen=new Set([root]);function go(v,l){out[v].add(l);for(let w of adj[v])if(!seen.has(w)){seen.add(w);go(w,l+1);seen.delete(w)}}go(root,0);return out}
 function legal(){for(let i=0;i<N;i++){let d=adj[i].filter(j=>mark[j]==='D').length,w=adj[i].filter(j=>mark[j]==='W').length;if(d>1||w>2||mark[i]==='W'&&w)return false}
  for(let i=0;i<N;i++)if(mark[i]==='D'){let mat=paths(i);for(let j=i+1;j<N;j++)if(mark[j]==='D'&&[...mat[j]].some(x=>ban.has(x)))return false}return true
 }
 function add(a,b,s){let old=N,last=a;for(let c of s){adj.push([]);mark.push(c);link(last,N);last=N++;}link(last,b);return old}
 function pop(a,b,old){if(old===N){adj[a].pop();adj[b].pop()}else{adj[a].pop();adj[b].pop();adj.length=old;mark.length=old;N=old}}
 const edges=[];for(let j=1;j<k;j++)edges.push([j,j+1,[q]]);
 for(let base=1;base<=5;base++){
   let g=2*q,arms=Array.from({length:k},(_,i)=>Array.from({length:5},(_,j)=>j+1).filter(l=>(l-base-q*i)%g===0));
   if(arms.some(x=>!x.length))continue;let es=[...edges,...arms.map((l,i)=>[0,i+1,l])];
   function rec(i,seq){if(i===es.length){valid++;if(examples.length<5)examples.push(seq.slice());return}
    let[a,b,ls]=es[i],mat=paths(a)[b];for(let l of ls){if([...mat].some(x=>pow(x+l)))continue;for(let s of words[l]){tests++;let old=add(a,b,s);if(legal())rec(i+1,[...seq,[a,b,s]]);pop(a,b,old)}}}
   rec(0,[])
 }
 return{q,k,tests,valid,examples}
}
const shapes=[{"shape":"11()","d":1,"w":1,"wc":0,"depths":[0],"height":0,"order":1,"leaves":1,"D":1,"W":1,"branch":0,"maxChildren":0},{"shape":"10(11())","d":1,"w":0,"wc":1,"depths":[0,1],"height":1,"order":2,"leaves":1,"D":2,"W":1,"branch":0,"maxChildren":1},{"shape":"01(10(11()))","d":0,"w":1,"wc":0,"depths":[1,2],"height":2,"order":3,"leaves":1,"D":2,"W":2,"branch":0,"maxChildren":1},{"shape":"00(01(10(11())),11())","d":0,"w":0,"wc":2,"depths":[1,2,3],"height":3,"order":5,"leaves":2,"D":3,"W":3,"branch":1,"maxChildren":2},{"shape":"00(01(10(11())),10(11()))","d":0,"w":0,"wc":1,"depths":[1,2,3],"height":3,"order":6,"leaves":2,"D":4,"W":3,"branch":1,"maxChildren":2},{"shape":"00(00(01(10(11())),11()),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":7,"leaves":3,"D":4,"W":4,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(11())),10(11())),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":8,"leaves":3,"D":5,"W":4,"branch":2,"maxChildren":2},{"shape":"01(00(01(10(11())),10(11())))","d":0,"w":1,"wc":0,"depths":[2,3,4],"height":4,"order":7,"leaves":2,"D":4,"W":4,"branch":1,"maxChildren":2},{"shape":"01(00(00(01(10(11())),11()),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":8,"leaves":3,"D":4,"W":5,"branch":2,"maxChildren":2},{"shape":"01(00(00(01(10(11())),10(11())),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":9,"leaves":3,"D":5,"W":5,"branch":2,"maxChildren":2},{"shape":"10(01(00(01(10(11())),10(11()))))","d":1,"w":0,"wc":1,"depths":[0,3,4,5],"height":5,"order":8,"leaves":2,"D":5,"W":4,"branch":1,"maxChildren":2},{"shape":"01(10(01(00(01(10(11())),10(11())))))","d":0,"w":1,"wc":0,"depths":[1,4,5,6],"height":6,"order":9,"leaves":2,"D":5,"W":5,"branch":1,"maxChildren":2},{"shape":"00(01(10(01(00(01(10(11())),10(11()))))),01(10(11())))","d":0,"w":0,"wc":2,"depths":[2,3,5,6,7],"height":7,"order":13,"leaves":3,"D":7,"W":7,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11())","d":0,"w":0,"wc":1,"depths":[1,3,4,6,7,8],"height":8,"order":15,"leaves":4,"D":8,"W":8,"branch":3,"maxChildren":2},{"shape":"01(00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11()))","d":0,"w":1,"wc":0,"depths":[2,4,5,7,8,9],"height":9,"order":16,"leaves":4,"D":8,"W":9,"branch":3,"maxChildren":2}];
if(typeof module!=="undefined")module.exports={modulusFourDP,modulusFourLiteral,parallelEvenScreen,evenArmChain,shapes};
