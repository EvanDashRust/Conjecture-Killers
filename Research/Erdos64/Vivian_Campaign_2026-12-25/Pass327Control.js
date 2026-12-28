// Pass 327 independent finite controls for weighted-expander routing arithmetic.
function assert(x,m){if(!x)throw Error(m);}
let seed=327;function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%n;}
function bits(x){let a=[];while(x){let k=31-Math.clz32(x&-x);a.push(k);x&=x-1;}return a;}
function pop(x){let p=0;while(x){x&=x-1;p++;}return p;}
function comps(A,allowed){let rem=allowed,out=[];while(rem){let q=rem&-rem,seen=q;rem^=q;while(q){let newq=0;for(let v of bits(q))newq|=A[v]&rem;rem&=~newq;seen|=newq;q=newq;}out.push(seen);}return out;}
function blocks(A,allowed){let n=A.length,time=0,num=Array(n).fill(0),low=Array(n).fill(0),st=[],out=[];
 function dfs(v,p){num[v]=low[v]=++time;for(let w of bits(A[v]&allowed)){if(!num[w]){st.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=num[v]){let m=0,e;do{e=st.pop();m|=1<<e[0]|1<<e[1];}while(e[0]!==v||e[1]!==w);out.push(m);}}else if(w!==p&&num[w]<num[v]){st.push([v,w]);low[v]=Math.min(low[v],num[w]);}}}
 for(let v of bits(allowed))if(!num[v])dfs(v,-1);return out;}
let graphs=0,centralChecks=0,branchChecks=0,damageCharges=0;
for(let it=0;it<1600;it++){
 let n=7+rand(8),full=(1<<n)-1,A=Array(n).fill(0);function e(u,v){A[u]|=1<<v;A[v]|=1<<u;}
 for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rand(4)===0)e(i,j);
 let alpha=Infinity;for(let S=1;S<full;S++){let k=pop(S);if(k>n/2)continue;let N=0;for(let v of bits(S))N|=A[v];alpha=Math.min(alpha,pop(N&~S)/k);}
 let D=0;for(let i=0;i<1+rand(3);i++)D|=1<<rand(n);let E=comps(A,full^D).sort((a,b)=>pop(b)-pop(a))[0];D=full^E;graphs++;
 let b=blocks(A,E).sort((a,b)=>pop(b)-pop(a))[0];if(!b)continue;
 let branches=comps(A,E&~b);
 if(branches.every(U=>pop(U)<=n/2)){
 let charge=0;for(let U of branches){let N=0;for(let v of bits(U))N|=A[v];let outside=N&~U,nd=pop(outside&D);assert(pop(outside&E)===1,"unique block joint");assert(nd>=1,"original 2connected damage");assert(alpha*pop(U)<=1+nd+1e-9,"expansion branch charge");charge+=nd;branchChecks++;}
 let maxdeg=Math.max(...A.map(pop));assert(charge<=maxdeg*pop(D),"distinct damage incidence bound");assert(alpha*(pop(E)-pop(b))<=2*maxdeg*pop(D)+1e-9,"central block linear loss");damageCharges+=charge;centralChecks++;
 }
}
let groupCases=0,padCases=0,parityCases=0;
for(let i=0;i<1200;i++){let D=10+rand(120),ones=rand(600*D+1),twos=600*D-ones;assert(Math.floor(ones/2)+twos>=300*D,"three adjustable banks");groupCases++;}
for(let i=0;i<1500;i++){let D=25+rand(300),p=2**Math.ceil(Math.log2(2*D**3)),bases=[],turns=[];for(let r=0;r<3;r++){let a=p/2-30*D-1-rand(D-1);while(a<p/2-30*D)a+=1+rand(D-1);a+=1+rand(D-1);assert(a>=p/2-30*D&&a<=p/2-28*D,"padding bounds");bases.push(a);turns.push([rand(Math.floor(D/10)+1),rand(Math.floor(D/10)+1)]);}
 let cols=bases.map((x,i)=>(x+turns[i][0]+turns[i][1])%2),pair;for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)if(cols[a]===cols[b])pair=[a,b];
 assert(pair,"parity two of three");let [a,b]=pair; // use endpoint trees as lines, turn distance exact
 let len=bases[a]+bases[b]+Math.abs(turns[a][0]-turns[b][0])+Math.abs(turns[a][1]-turns[b][1]);assert(len%2===0&&len<p&&p-len<=60*D,"exact even positive deficit");assert((p-len)/2<=200*D,"available two-flips");padCases++;parityCases++;
}
let budgetCases=0;
for(let R of [10000n,20000n,100000n,1000000n,10000000n]){
 let alphaDen=R**2n,nLower=R**1000n,D=R**24n;
 assert(R**440n*8n*alphaDen**2n<nLower/2n,"candidate pruning room");
 assert(12n*R**110n*R**112n < R**240n-R**110n,"sampling union bound");
 assert(32n*R**130n*alphaDen < R**200n/2n,"re-pruning survival");
 assert(2n*R*R**313n*alphaDen < R**318n,"central block loss");
 assert(600n*D*2n+12n*D**3n < R**110n,"reserve count");
 assert(600n*D*R**14n+12n*D**3n*R**5n<R**130n,"thin support count");
 assert(R**6n<D,"padding step scale");budgetCases++;
}
console.log(JSON.stringify({graphs,centralChecks,branchChecks,damageCharges,groupCases,padCases,parityCases,budgetCases},null,2));