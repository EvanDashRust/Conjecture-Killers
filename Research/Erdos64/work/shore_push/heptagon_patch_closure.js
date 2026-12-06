/* Physical seven-cycle completions at one deficient site, in a simple subcubic
   graph of girth at least seven excluding C8, C16 and C32. */
"use strict";
const forbidden = k => k < 7 || k===8 || k===16 || k===32;
const clone = g => g.map(a => [...a]);
function add(g,u,v) { g[u].push(v); g[v].push(u); }
function undo(g,u,v) { g[u].pop(); g[v].pop(); }
function forbiddenEdge(g,s,t,mark=null,allPowers=false) {
    if (!g[s].length || !g[t].length) return false;
    const seen = new Uint8Array(g.length);
    function walk(u,length,marked) {
        if (u === t) return marked ? length+1<7 :
            (forbidden(length+1) || (allPowers && !(length&(length+1))));
        if (length>=(marked?5:(allPowers?g.length-1:31))) return false;
        seen[u]=1;
        for (const v of g[u]) if (!seen[v]) {
            const crosses=mark && ((u===mark[0] && v===mark[1]) || (u===mark[1] && v===mark[0]));
            if(walk(v,length+1,marked||crosses)) {seen[u]=0;return true;}
        }
        seen[u]=0; return false;
    }
    return walk(s,0,false);
}
function rings(g,length) {
    const out=[];
    for(let s=0;s<g.length;s++) {
        const path=[s];
        function walk(u) {
            if(path.length===length) {
                if(g[u].includes(s) && path[1]<u) out.push([...path]);
                return;
            }
            for(const v of g[u]) if(v>s && !path.includes(v)) {
                path.push(v);walk(v);path.pop();
            }
        }
        walk(s);
    }
    return out;
}
function unitIntersections(g) {
    const lists=rings(g,7).map(r=>new Set(r.map((u,i)=>{
        const v=r[(i+1)%7];return Math.min(u,v)*g.length+Math.max(u,v);
    })));
    return lists.every((r,i)=>lists.slice(0,i).every(s=>[...r].filter(e=>s.has(e)).length<=1));
}
function extensions(old,site,unit,limit=Infinity,mark=null,pole=null,allPowers=false) {
    if(old[site].length!==2) throw Error("expected a deficient site");
    const g=clone(old), out=[], keys=new Set();
    for(const s of old[site]) {
        const path=[s,site], edges=[];
        function walk(u) {
            if(out.length>=limit) return;
            const n=g.length, last=path.length===7;
            const options=last?[s]:Array.from({length:n+1},(_,v)=>v);
            for(const v of options) {
                if(!last && path.includes(v)) continue;
                const existing=g[u].includes(v);
                if(path.length===2 && existing) continue;
                if(!existing && ((u!==pole && g[u].length>=3) ||
                    (v<n && v!==pole && g[v].length>=3)))continue;
                if(v===n)g.push([]);
                if(!existing && forbiddenEdge(g,u,v,mark,allPowers)){if(v===n)g.pop();continue;}
                if(!existing){add(g,u,v);edges.push([Math.min(u,v),Math.max(u,v)]);}
                if(last){
                    const key=edges.map(e=>e.join(".")).sort().join(",");
                    if(!keys.has(key)){
                        keys.add(key);
                        if(!unit || unitIntersections(g)) out.push(clone(g));
                    }
                }else{path.push(v);walk(v);path.pop();}
                if(!existing){undo(g,u,v);edges.pop();}
                if(v===n)g.pop();
                if(out.length>=limit)break;
            }
        }
        walk(site);
    }
    return out;
}
function belt(k,A,c) {
    const g=Array.from({length:2*k},()=>[]);
    for(let i=0;i<k;i++)add(g,2*i,2*i+1);
    for(let i=0;i<k;i++)for(let side=0;side<2;side++) {
        let u=2*i+side;
        const a=1+(A>>i&1), L=side?5-a:a;
        for(let j=1;j<L;j++){const v=g.length;g.push([]);add(g,u,v);u=v;}
        add(g,u,2*((i+1)%k)+(side^(c>>i&1)));
    }
    return g;
}
function admissible(g) {
    for(const n of [3,4,5,6,8,16,32]) if(n<=g.length && rings(g,n).length)return false;
    return true;
}
function choose(g,unit,mark=null,pole=null,allPowers=false) {
    let best=null,site=null;
    for(let v=0;v<g.length;v++)if(v!==pole && g[v].length===2) {
        const xs=extensions(g,v,unit,best?best.length:Infinity,mark,pole,allPowers);
        if(!best || xs.length<best.length) { best=xs;site=v; }
        if(!xs.length)break;
    }
    return {best,site};
}
function survive(g,unit,depth,stats) {
    stats.calls[depth]=(stats.calls[depth]||0)+1;
    if(!depth)return true;
    const {best}=choose(g,unit);
    return !best || best.some(h=>survive(h,unit,depth-1,stats));
}
function main() {
    const k=Number(process.argv[2]||4), depth=Number(process.argv[3]||1);
    const unit=process.argv[4]!=="mixed", stats={k,depth,unit,calls:[],seeds:0,survivors:[]};
    for(let A=0;A<1<<k;A++)for(let c=0;c<1<<k;c++) {
        const g=belt(k,A,c);
        if(!admissible(g) || (unit&&!unitIntersections(g)))continue;
        stats.seeds++;
        if(survive(g,unit,depth,stats))stats.survivors.push([A,c]);
    }
    console.log(JSON.stringify(stats));
}
if(require.main===module)main();
module.exports={admissible,belt,choose,extensions,rings,survive,unitIntersections};
