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
let tally={small:0,paths:0,generated:0,railInternal:0,offRailComponents:0,fullStems:0,chosenDoubleEntrances:0};
function check(a,P){let es=components(a,P),inter=P.slice(1,-1),chosen=es.map(()=>[]),sites=0;for(let e of es){
 if(e.tips.length!==2)throw Error(JSON.stringify({msg:"foot count",a,P,e}));
 if(e.xs.filter(v=>a[v].length===2).length<2)throw Error(JSON.stringify({msg:"low sites",a,P,e}));}
 for(let v of inter){if(a[v].length===2){sites++;continue}let j=es.findIndex(e=>e.tips.includes(v));if(j<0)throw Error("lost extra incidence");chosen[j].push(v);}
 for(let j=0;j<es.length;j++)if(chosen[j].length){let e=es[j],starts=chosen[j],lows=e.xs.filter(v=>a[v].length===2);if(starts.length>2||localFlow(a,e.xs,starts,lows)!==starts.length)throw Error("lost stem routing");sites+=starts.length;if(starts.length===2)tally.chosenDoubleEntrances++;}
 if(sites!==inter.length)throw Error("not full");tally.railInternal+=inter.length;tally.offRailComponents+=es.length;tally.fullStems+=sites;
}
for(let n=3;n<=6;n++)for(let m=0;m<1<<(n*(n-1)/2);m++){let a=graph(n,m);if(!biconRoot(a,0,n-1)||has4(a))continue;let e=exact(a,0,n-1);if(!e)continue;check(a,e.P);tally.small++;tally.paths+=e.paths;}
function build(L){let a=[[],[]];function add(){a.push([]);return a.length-1}function edge(u,v){if(a[u].includes(v))throw Error("duplicate");a[u].push(v);a[v].push(u)}
 function make(s,t,l,depth,forceBranch=false){if(l===1){edge(s,t);return [s,t]}
  if(!forceBranch&&depth<5&&l>=3&&(l&(l-1))!==0&&rnd(4)===0&&a.length<70){let k=2+rnd(2),p=null;for(let j=0;j<k;j++){let q=make(s,t,l,depth+1,true);if(!p)p=q;}return p;}
  let l1=1+rnd(l-1),x=add(),p=make(s,x,l1,depth+1),q=make(x,t,l-l1,depth+1);return p.concat(q.slice(1));
 }let P=make(0,1,L,0);return {a,P};}
for(let k=0;k<6000;k++){let {a,P}=build(3+rnd(21));check(a,P);tally.generated++}
console.log(JSON.stringify(tally,null,2));
