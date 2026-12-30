// Pass 550 exact hull and full routing controls. Unit simple graphs.
let seed=550;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function graph(n,mask){let a=Array.from({length:n},()=>[]),k=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,k++)if(mask&(1<<k)){a[i].push(j);a[j].push(i)}return a;}
function connected(a,d=-1){const v=a.findIndex((_,i)=>i!==d);if(v<0)return true;let seen=new Set([v]),st=[v];while(st.length){for(let u of a[st.pop()])if(u!==d&&!seen.has(u)){seen.add(u);st.push(u)}}return seen.size===a.length-(d>=0?1:0)}
function biconRoot(a,s,t){let b=a.map(l=>l.slice());if(!b[s].includes(t)){b[s].push(t);b[t].push(s)}return connected(b)&&b.every((_,i)=>connected(b,i));}
function has4(a){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(a[i].filter(x=>a[j].includes(x)).length>=2)return true;return false;}
function exact(a,s,t){let P=null,L=null,valid=true,paths=0;
 function dfs(v,path,seen){if(!valid)return;if(v===t){paths++;if(L===null){L=path.length-1;P=path.slice()}else if(L!==path.length-1)valid=false;return}for(let u of a[v])if(!(seen>>u&1))dfs(u,path.concat(u),seen|1<<u)}
 dfs(s,[s],1<<s);return valid&&L!==null?{P,paths}:null;
}
function components(a,P){let rail=new Set(P),seen=new Set,es=[];for(let u=0;u<a.length;u++)if(!rail.has(u)&&!seen.has(u)){let st=[u],xs=[],tips=new Set;seen.add(u);while(st.length){let v=st.pop();xs.push(v);for(let w of a[v])if(rail.has(w))tips.add(w);else if(!seen.has(w)){seen.add(w);st.push(w)}}es.push({xs,tips:[...tips]})}return es}
function localFlow(a,E,starts,lows){let vs=E.concat(starts),idx=new Map(vs.map((v,i)=>[v,i])),n=2*vs.length+2,s=n-2,t=n-1,cap=Array.from({length:n},()=>new Int8Array(n));for(let i=0;i<vs.length;i++)cap[2*i][2*i+1]=1;
 for(let i=0;i<vs.length;i++)for(let w of a[vs[i]])if(idx.has(w)&&!starts.includes(w))cap[2*i+1][2*idx.get(w)]=1;
 for(let v of starts)cap[s][2*idx.get(v)]=1;for(let v of lows)cap[2*idx.get(v)+1][t]=1;
 let f=0;while(true){let prev=new Int32Array(n).fill(-1),q=[s];prev[s]=s;for(let j=0;j<q.length&&prev[t]<0;j++){let v=q[j];for(let u=0;u<n;u++)if(cap[v][u]>0&&prev[u]<0){prev[u]=v;q.push(u)}}if(prev[t]<0)return f;for(let v=t;v!==s;v=prev[v]){cap[prev[v]][v]--;cap[v][prev[v]]++}f++;}
}
function build(L){let a=[[],[]];function add(){a.push([]);return a.length-1}function edge(u,v){if(a[u].includes(v))throw Error("duplicate");a[u].push(v);a[v].push(u)}
 function make(s,t,l,depth,forceBranch=false){if(l===1){edge(s,t);return [s,t]}
  if(!forceBranch&&depth<5&&l>=3&&(l&(l-1))!==0&&rnd(4)===0&&a.length<70){let k=2+rnd(2),p=null;for(let j=0;j<k;j++){let q=make(s,t,l,depth+1,true);if(!p)p=q;}return p;}
  let l1=1+rnd(l-1),x=add(),p=make(s,x,l1,depth+1),q=make(x,t,l-l1,depth+1);return p.concat(q.slice(1));
 }let P=make(0,1,L,0);return {a,P};}

let tally={networks:0,unusedAlternatives:0,rootedPieces:0,retainedFullInterior:0,bivalentLowerBound:0,crossingFailures:0};
for(let k=0;k<10000;k++){
 let {a,P}=build(3+rnd(21)),es=components(a,P),pos=new Map(P.map((v,i)=>[v,i]));for(let e of es)e.tips.sort((a,b)=>pos.get(a)-pos.get(b));tally.networks++;
 for(let i=0;i<es.length;i++){let e=es[i],x=e.tips[0],y=e.tips[1],l=pos.get(x),r=pos.get(y),rail=P.slice(l,r+1),other=rail.slice(),all=rail.slice();
  if(r-l<3)throw Error("short alternative");for(let j=0;j<es.length;j++){let f=es[j],p=pos.get(f.tips[0]),q=pos.get(f.tips[1]);if(l<p&&p<r&&r<q||p<l&&l<q&&q<r)throw Error("cross exact");
   if(l<=p&&q<=r){all.push(...f.xs);if(j!==i)other.push(...f.xs);}}
  let set=new Set(all);for(let v of all)if(v!==x&&v!==y&&!a[v].every(w=>set.has(w)))throw Error("lost full star");tally.retainedFullInterior++;
  let eSet=new Set(e.xs.concat(x,y)),aSet=new Set(other),lowE=e.xs.filter(v=>a[v].filter(w=>eSet.has(w)).length===2).length,lowA=other.filter(v=>v!==x&&v!==y&&a[v].filter(w=>aSet.has(w)).length===2).length;
  if(lowE<2||lowA<2)throw Error(JSON.stringify({a,P,e,lowE,lowA}));tally.bivalentLowerBound++;tally.unusedAlternatives++;tally.rootedPieces+=2;
 }
}console.log(JSON.stringify(tally,null,2));
