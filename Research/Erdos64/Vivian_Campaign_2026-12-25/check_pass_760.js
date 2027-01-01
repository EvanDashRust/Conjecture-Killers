const data=(()=>{
let a=[],h=[],leaf=[],seeds=Array.from({length:6},()=>[]),keys=Array.from({length:6},()=>new Set),count=Array(6).fill(0);
function add(x){a.push([]);h.push(x);return a.length-1}
function edge(u,v){a[u].push(v);a[v].push(u)}
function unedge(u,v){if(a[u].pop()!==v||a[v].pop()!==u)throw Error("unedge")}
function key(){let P=leaf.map(v=>{let p=[v];while(h[v]<6){let w=a[v].find(z=>h[z]===h[v]+1);v=w;p.push(v)}return p});
 function k(q){let s="";for(let j=1;j<=6;j++){let m=new Map;for(let row of q){if(!m.has(row[j]))m.set(row[j],m.size);s+=m.get(row[j])}}return s}
 let x=k(P),y=k(P.slice().reverse());return x<y?x:y}
function rec(prev,p){count[p]++;let k=key();if(!keys[p].has(k)){keys[p].add(k);seeds[p].push({key:k,a:a.map(r=>r.slice()),h:h.slice(),leaf:leaf.slice()})}
 if(p===5)return;
 let old=a.length,valid=h.map(v=>v>0),remain=valid.filter(Boolean).length,seen=Array(old).fill(false);seen[prev]=true;
 function path(u,l){if(valid[u]&&[4,8,16,32,64].includes(l+h[u]+1)){valid[u]=false;remain--}if(!remain||l>=62)return;
 for(let v of a[u])if(!seen[v]){seen[v]=true;path(v,l+1);seen[v]=false;if(!remain)break}}
 path(prev,0);
 for(let u=0;u<old;u++)if(valid[u]){let v=u;for(let j=h[u]-1;j>=0;j--){let w=add(j);edge(v,w);v=w}edge(prev,v);leaf.push(v);rec(v,p+1);leaf.pop();unedge(prev,v);while(a.length>old){let w=a.length-1,v0=a[w][0];unedge(v0,w);a.pop();h.pop()}}
}
let v=add(6);for(let j=5;j>=0;j--){let w=add(j);edge(v,w);v=w}leaf.push(v);rec(v,1);
console.log("roster",count,seeds.map(s=>s.length));return [50,272,399,402].map(i=>({i,...seeds[5][i]}));
})();
const result=(()=>{
const K=new Set(data.map(s=>s.key));const D=[4,8,16,32,64];
function clone(s){return {a:s.a.map(a=>a.slice()),h:s.h.slice(),leaf:s.leaf.slice()}}
function add(g,h){g.a.push([]);g.h.push(h);return g.a.length-1}
function edge(g,a,b){g.a[a].push(b);g.a[b].push(a)}
function simplePath(g,x,y,l){let seen=Array(g.a.length).fill(false);seen[x]=true;function go(v,d){if(v===y)return d===l;if(d>=l)return false;for(let z of g.a[v])if(!seen[z]){seen[z]=true;if(go(z,d+1))return true;seen[z]=false}return false}return go(x,0)}
function key(paths){function k(q){let s="";for(let j=1;j<=6;j++){let m=new Map;for(let row of q){if(!m.has(row[j]))m.set(row[j],m.size);s+=m.get(row[j])}}return s}
 let a=k(paths),b=k(paths.slice().reverse());return a<b?a:b;
}
function allowedKeys(g){let found=new Set,invalid=false;
 function arms(path){let P=path.map(x=>[x]);function level(h){if(h===7){let k=key(P);found.add(k);if(!K.has(k))invalid=true;return}
   let choice=new Map;function rec(i){if(i===P.length){level(h+1);return}let v=P[i][h-1],opts=choice.has(v)?[choice.get(v)]:g.a[v].filter(w=>g.h[w]===h);for(let w of opts){let own=!choice.has(v);if(own)choice.set(v,w);P[i].push(w);rec(i+1);P[i].pop();if(own)choice.delete(v);if(invalid)return}}
   rec(0);
 }level(1)}
 function walk(p){if(p.length===5){arms(p);return}for(let z of g.a[p.at(-1)])if(g.h[z]===0&&!p.includes(z)){walk([...p,z]);if(invalid)return}}
 for(let i=0;i<g.h.length;i++)if(g.h[i]===0){walk([i]);if(invalid)break}
 return {invalid,found:[...found]}
}
function options(g,x){let a=[];let n=g.a.length;
 for(let y=0;y<n;y++)if(y!==x){
  let b=g.h[y],l=Math.max(1,b);if(l===1&&g.a[x].includes(y))continue;
  if(D.some(d=>d>l&&simplePath(g,x,y,d-l)))continue;
  let q=clone(g),v=x;for(let i=1;i<l;i++){let w=add(q,i);edge(q,v,w);v=w}edge(q,v,y);
  let k=allowedKeys(q);if(!k.invalid)a.push({y,b,l,keys:k.found,q});
 }
 return a
}

function valleyOptions(g,x){
 let a=[],n=g.a.length,A=g.h[x];for(let y=0;y<n;y++)if(y!==x){let B=g.h[y];for(let l=Math.max(1,Math.abs(A-B));l<=A+B+1;l++){
 if(l===1&&g.a[x].includes(y))continue;
 // Exact longer path test by creating route, then searching zero paths.
 if(D.some(d=>d>l&&simplePath(g,x,y,d-l)))continue;
 let q=clone(g),v=x;for(let i=1;i<l;i++){let w=add(q,Math.max(A-i,B-l+i));edge(q,v,w);v=w}edge(q,v,y);
 function long(p){if(p.length>=6)return true;return q.a[p.at(-1)].some(z=>q.h[z]===0&&!p.includes(z)&&long([...p,z]))}
 if(q.h.some((h,z)=>h===0&&long([z])))continue;
 let k=allowedKeys(q);if(!k.invalid)a.push({y,l,q});
 }}return a
}
let aug=[];for(let s of data){let x=s.leaf[0],y=s.leaf[4];for(let p of options(s,x)){if(p.q.a[y].length>=3)aug.push({i:s.i,k:[p.y,"full"],g:p.q});else for(let q of options(p.q,y))aug.push({i:s.i,k:[p.y,q.y],g:q.q})}}
let out=[];for(let s of aug){let opt=1000,site=-1,details=[];for(let i=1;i<s.g.h.length;i++)if(s.g.a[i].length<3){let o=valleyOptions(s.g,i);if(o.length<opt){opt=o.length;site=i;details=o.map(({y,l})=>[y,l]);if(!opt)break}}out.push({i:s.i,k:s.k,site,opt,details})}
return {out,aug};

})();
console.log(JSON.stringify(result.out));
const x=result.aug.find(a=>a.i===399),y=result.aug.find(a=>a.i===402);
function normalized(g){return JSON.stringify([g.h,g.a.map(a=>a.slice().sort((x,y)=>x-y)),g.leaf])}
if(normalized(x.g)!==normalized(y.g))throw Error('different physical support');
console.log('joint endpoint cases',result.aug.length,'distinct after explicit duplicate',result.aug.length-1);console.log('399/402 identical height-preserving labelled adjacency','PASS');