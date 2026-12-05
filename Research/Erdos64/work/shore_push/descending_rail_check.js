// Enumerate potential short covering chains, then complete only unresolved partial matchings.
'use strict';
const nmin=Number(process.argv[2]||4), nmax=Number(process.argv[3]||20);

function certify(n) {
    const target=2*n+1; // length n-1 plus desired bonus n+2
    const perm=Array(n).fill(-1), used=Array(n).fill(false);
    const stats={chains:0, placements:0, searches:0, completions:0};
    function enough() {
        // Suppress every unassigned site except the physical rail ends. No wrap edges.
        const tops=[], bots=[];
        for (let i=0;i<n;i++) {
            if (perm[i]>=0 || i===0 || i===n-1) tops.push(i);
            if (used[i] || i===0 || i===n-1) bots.push(i);
        }
        const off=tops.length, adj=Array.from({length:off+bots.length},()=>[]);
        function link(a,b,w) { adj[a].push([b,w]); adj[b].push([a,w]); }
        for (let i=1;i<tops.length;i++) link(i-1,i,tops[i]-tops[i-1]);
        for (let i=1;i<bots.length;i++) link(off+i-1,off+i,bots[i]-bots[i-1]);
        for (let i=0;i<tops.length;i++) {
            const x=tops[i], y=perm[x];
            if(y>=0) link(i,off+bots.indexOf(y),Math.max(1,Math.abs(x-y)));
        }
        const lastTop=off-1, lastBot=adj.length-1, seen=Array(adj.length).fill(false);
        function dfs(v,d) {
            if ((v===lastTop || v===lastBot) && d>=target) return true;
            seen[v]=true;
            for(const [w,a] of adj[v]) if(!seen[w] && dfs(w,d+a)) {seen[v]=false; return true;}
            seen[v]=false; return false;
        }
        return dfs(0,0);
    }
    function add(x,y) {perm[x]=y; used[y]=true;}
    function undo(x,y) {perm[x]=-1; used[y]=false;}
    function complete(bounds) {
        stats.searches++;
        if(enough()) return;
        let best=-1, moves=null;
        for(let x=0;x<n;x++) if(perm[x]<0) {
            const options=[];
            for(let y=0;y<n;y++) if(!used[y]) {
                // Between designated ends of a single descending run all entries decrease.
                let ok=true;
                for(const [l,r] of bounds) if(l<x && x<r) {
                    for(let q=l;q<=r;q++) if(perm[q]>=0 && (q<x ? perm[q]<=y : perm[q]>=y)) {ok=false;break;}
                }
                if(ok) options.push(y);
            }
            if(moves===null || options.length<moves.length) {best=x; moves=options;}
        }
        if(best<0) {
            // A full completion may be decomposable; it is outside this test in that event.
            let hi=-1;
            for(let x=0;x<n-1;x++) {hi=Math.max(hi,perm[x]);if(hi===x) return;}
            stats.completions++;
            throw new Error('insufficient path '+JSON.stringify(perm));
        }
        for(const y of moves) {add(best,y); complete(bounds); undo(best,y);}
    }
    function place(chain, slots, order, taken) {
        if(order.length===chain.length) {
            const bounds=[];
            for(let p=0;p<order.length;p++) {
                const [a,b]=chain[order[p]];
                const l=slots[2*p],r=slots[2*p+1];
                add(l,b);add(r,a);bounds.push([l,r]);
            }
            stats.placements++;
            complete(bounds);
            for(const x of slots) undo(x,perm[x]);
            return;
        }
        for(let i=0;i<chain.length;i++) if(!(taken&(1<<i)))
            place(chain,slots,[...order,i],taken|(1<<i));
    }
    function slots(chain,x,positions) {
        if(positions.length===2*chain.length) { place(chain,positions,[],0);return; }
        const left=2*chain.length-positions.length;
        for(let i=x;i<=n-left;i++) slots(chain,i+1,[...positions,i]);
    }
    function test(chain) {
        let sums=[0,0];
        chain.forEach(([l,r],i)=>sums[i%2]+=r-l);
        if(2*Math.max(...sums)>=n+2) return;
        stats.chains++;
        slots(chain,0,[]);
    }
    for(let a=1;a<n-1;a++) for(let b=a+1;b<n-1;b++) {
        test([[0,b],[a,n-1]]);
        for(let c=b+1;c<n-1;c++) for(let d=c+1;d<n-1;d++)
            test([[0,b],[a,d],[c,n-1]]);
    }
    console.log(n,JSON.stringify(stats));
}
for(let n=nmin;n<=nmax;n++) certify(n);
