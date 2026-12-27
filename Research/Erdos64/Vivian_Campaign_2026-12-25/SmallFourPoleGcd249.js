/* Complete labeled small four-pole degree-sequence search. */
function gcd(a,b){while(b){let t=a%b;a=b;b=t;}return a;}
let results=[];
for(let n of [4,6,8,10]){
 let g=Array.from({length:n},()=>[]),d=Array.from({length:n},(_,i)=>i<4?2:3);
 let out={n,graphs:0,noC3C4C8:0,apex3conn:0,gcd:{},firstBad:null};
 function cycle(k){let seen=new Uint8Array(n);function dfs(s,v,l){if(l===k)return g[v].includes(s);for(let w of g[v])if(w>s&&!seen[w]){seen[w]=1;if(dfs(s,w,l+1))return true;seen[w]=0;}return false;}for(let s=0;s<n;s++){seen[s]=1;if(dfs(s,s,1))return true;seen[s]=0;}return false;}
 function connected(a,b){let G=[...g.map(x=>x.slice()),[0,1,2,3]];for(let i=0;i<4;i++)G[i].push(n);let seen=new Set([a,b]),s=G.findIndex((_,i)=>!seen.has(i));if(s<0)return false;let q=[s];seen.add(s);while(q.length){for(let w of G[q.pop()])if(!seen.has(w)){seen.add(w);q.push(w);}}return seen.size===n+1+(a<0?1:0)+(b<0?1:0);}
 function check(){out.graphs++;if(cycle(3)||cycle(4)||cycle(8))return;out.noC3C4C8++;for(let a=0;a<=n;a++)for(let b=a+1;b<=n;b++)if(!connected(a,b))return;out.apex3conn++;
 let h=0,menus=[];for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){let L=new Set(),used=new Uint8Array(n);used[a]=1;function dfs(v,k){if(v===b){L.add(k);return;}for(let w of g[v])if(!used[w]){used[w]=1;dfs(w,k+1);used[w]=0;}}dfs(a,0);let a0=Math.min(...L);for(let l of L)h=gcd(h,l-a0);menus.push([...L].sort((x,y)=>x-y));}out.gcd[h]=(out.gcd[h]||0)+1;if(h!==1&&h!==2&&!out.firstBad)out.firstBad={g:g.map(x=>x.slice()),menus,h};}
 function rows(i){while(i<n&&d[i]===0)i++;if(i===n){check();return;}let count=d[i],opts=[];for(let v=i+1;v<n;v++)if(d[v]>0)opts.push(v);function choose(k,need){if(!need){let saved=d[i];d[i]=0;rows(i+1);d[i]=saved;return;}if(opts.length-k<need)return;for(let j=k;j<=opts.length-need;j++){let v=opts[j];d[v]--;g[i].push(v);g[v].push(i);choose(j+1,need-1);g[i].pop();g[v].pop();d[v]++;}}choose(0,count);}
 rows(0);results.push(out);
}console.log(JSON.stringify(results,null,2));
