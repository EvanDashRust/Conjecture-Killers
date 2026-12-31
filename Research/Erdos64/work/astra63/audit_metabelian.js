// Independent Node.js verifier. Use BigInt path prefixes for arbitrary
// abelian groups, and meet-in-the-middle on the claimed sharp example.
'use strict';
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const data = (name) => readFileSync(join(__dirname, name), 'utf8');
const tree = JSON.parse(data('abelian_circuit_witnesses.json'));

function expectedGraph(name) {
  if (name === 'theta') return Array(3).fill([0,1]);
  if (name === 'double_pair') return [[0,1],[0,1],[1,2],[1,2]];
  let out = [];
  if (['line2', 'line4', 'K4'].includes(name)) {
    let n = {line2:7, line4:8, K4:4}[name];
    for(let a=0; a<n; ++a)
      for(let b=a+1; b<n; ++b)
        if (name==='K4' || b-a===1 || b-a===Number(name.at(-1))) out.push([a,b]);
    return out;
  }
  const k={parallel:2, prism3:3, mob3:3, cube:4, mob4:4, ladder5:5}[name];
  assert(k);
  for(let a=0; a<k; ++a) out.push([a,a+k]);
  for(let a=0; a<2*k; ++a) {
    if (a%k!==k-1) out.push([a,a+1]);
    else if(name!=='ladder5') out.push([a,name.startsWith('mob')?(a+1)%(2*k):a+1-k]);
  }
  return out;
}

const key = (edges) => edges.map(([a,b])=>[Math.min(a,b),Math.max(a,b)].join('-')).sort();
function cmp(a,b) {
  for(let j=0; j<a.length; ++j)
    if(a[j]!==b[j]) return a[j]<b[j]?-1:1;
  return 0;
}
assert.equal(Object.keys(tree).length, 11);
let nodes=0, duplicates=0, branches=0, maxDepth=0;
for(const [name,[graph,root]] of Object.entries(tree)) {
  for(const edge of graph) assert(edge.length===2 && edge.every(Number.isSafeInteger));
  assert.deepEqual(key(graph),key(expectedGraph(name)));
  const queue=[[root,[]]];
  while(queue.length) {
    const [[steps, mult, children], parents] = queue.pop();
    ++nodes;
    assert.equal(mult.length,parents.length);
    assert([2,4,8,16,32].includes(steps.length));
    if(name==='theta') assert(steps.length<=16);
    maxDepth=Math.max(maxDepth,parents.length);
    const next = new Map(), visit = new Map();
    const prefix = Array(graph.length).fill(0n);
    let start, end, prev=0;
    for(const token of steps) {
      assert(Number.isSafeInteger(token) && token!==0 && Math.abs(token)<=graph.length);
      const idx=Math.abs(token)-1;
      let [src,dst]=graph[idx];
      if (token<0) [src,dst]=[dst,src];
      if(start===undefined) start=src;
      else assert.equal(src,end);
      assert.notEqual(token,-prev);
      if(!visit.has(src)) visit.set(src,[]);
      for(const old of visit.get(src)) {
        let relation=prefix.map((v,j)=>v-old[j]);
        const first=relation.find(v=>v!==0n);
        assert.notEqual(first,undefined);
        if(first<0n) relation=relation.map(v=>-v);
        if(next.has(relation.join(','))) ++duplicates;
        next.set(relation.join(','),relation);
      }
      visit.get(src).push(prefix.slice());
      prefix[idx]+=token<0?-1n:1n;
      end=dst;
      prev=token;
    }
    assert.equal(end,start);
    assert.notEqual(steps[0],-prev);
    for(let i=0; i<parents.length; ++i) {
      assert(Number.isSafeInteger(mult[i]));
      for(let j=0; j<graph.length; ++j) prefix[j]-=BigInt(mult[i])*parents[i][j];
    }
    assert(prefix.every(v=>v===0n));
    assert.equal(next.size,children.length);
    const parts=Array.from(next.values()).sort(cmp);
    for(let i=0; i<parts.length; ++i) {
      queue.push([children[i],parents.concat([parts[i]])]);
      ++branches;
    }
  }
}
console.log('Integer certificates',nodes,'branches',branches,'merged collisions',duplicates,'depth',maxDepth);

// Encode (a,i,f) by 24a+2i+f. Compute every actual neighbor by multiplication.
function triple(v) { return [Math.floor(v/24),Math.floor((v%24)/2),v%2]; }
function mul(v,w) {
  const [a,i,f]=triple(v),[b,j,g]=triple(w);
  const x=BigInt(a)+(f?-1n:1n)*BigInt(b)*43n**BigInt(i);
  return Number((x%65n+65n)%65n)*24+2*((i+j)%12)+((f+g)%2);
}
assert.equal(43n**12n%65n,1n);
const generators=[2,22,25];
const adj=Array.from({length:1560},(_,v)=>generators.map(w=>mul(v,w)));
let seen=new Set([0]);
for(const v of seen) {
  assert.equal(new Set([v,...adj[v]]).size,4);
  for(const w of adj[v]) { assert(adj[w].includes(v));seen.add(w); }
}
assert.equal(seen.size,1560);
let active=[[0]];
for(let depth=1; depth<=8; ++depth) {
  active=active.flatMap(p=>adj[p.at(-1)].filter(v=>!p.includes(v)).map(v=>p.concat([v])));
  if([2,4,8].includes(depth)) {
    const mid=new Map();
    for(const p of active) {
      const a=p.at(-1);
      if(!mid.has(a)) mid.set(a,[]);
      for(const other of mid.get(a))
        assert(p.slice(1,-1).some(v=>other.includes(v)));
      mid.get(a).push(p);
    }
    console.log('No cycle of length',depth*2,'half paths',active.length,'endpoints',mid.size);
  }
}
const report=data('check_metabelian_sharpness.txt').split('Physical C32 ')[1];
const cycle=JSON.parse(report.replaceAll('(','[').replaceAll(')',']')).map(([a,i,f])=>24*a+2*i+f);
assert.equal(cycle.length,33);
assert.equal(cycle[0],cycle[32]);
assert.equal(new Set(cycle).size,32);
for(let i=1;i<=32;++i) assert(adj[cycle[i-1]].includes(cycle[i]));
console.log('Sharpness tour verified on',seen.size,'vertices');
