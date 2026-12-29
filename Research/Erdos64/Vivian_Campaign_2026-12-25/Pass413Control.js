/* Pass 413 independent short-theta and local topology controls. */
"use strict";
let s=0x4131dea;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function p2(n){let p=1;while(p<n)p*=2;return p;}
function hit(l,c){let p=4n;while(p<l)p*=2n;let u=2n*l-c;return p<=(u>l?u:l);}
let out={randomThetaFixtures:0,avoidingThetaFixtures:0,deliberateDiamondFixtures:0,diamondEarComparisons:0,smallGraphs:0,minDegreeThreeGraphs:0,forbiddenThetaGraphs:0,K4Graphs:0,blockFixtures:0};
function delta(A,a,b){let x=a>b?a-b:b-a;let d=x<=A-x?x:A-x;return A-2n*d;}
function th(X,P,K,Ds,js,ports,paths,W){
 let Z=BigInt(3*X+1+P),J=(BigInt(K)*Z-1n)/2n,Dmin=Ds.reduce((a,b)=>a<b?a:b),A=Ds.map((d,i)=>d+js[i]),pairs=[[0,1],[0,2],[1,2]],da=[],db=[],internalBad=[];
 for(let [i,j] of pairs){da.push(delta(A[0],ports[0][i],ports[0][j]));db.push(delta(A[1],ports[1][i],ports[1][j]));}
 for(let i=0;i<3;i++){let b=paths[i].some(x=>x.delta>J);internalBad.push(b);}
 let shell=[];
 for(let l=0;l<3;l++){
  let [i,j]=pairs[l],Zs=[{A:A[0],delta:da[l]},{A:A[1],delta:db[l]},...paths[i],...paths[j]],k=Zs.length;
  if(k<3||k>K)return;
  let base=W[i]+W[j],ds=[];for(let x of Zs){base+=(x.A-x.delta)/2n;ds.push(x.delta);}
  for(let mask=0;mask<2**k;mask++){let L=base;for(let u=0;u<k;u++)if((mask>>u)&1)L+=ds[u];if(hit(L,BigInt(k)*Z))return;}
  shell.push(k);
 }
 out.avoidingThetaFixtures++;
 ok(internalBad.every(x=>!x),"no internal bad turns");let ba=da.map((d,i)=>d>J?i:-1).filter(i=>i>=0),bb=db.map((d,i)=>d>J?i:-1).filter(i=>i>=0);
 ok(ba.length===1&&bb.length===1&&ba[0]!==bb[0],"branch bad pair pattern");ok(Ds[0]===Ds[1],"equal branch phase");
 let i=pairs[ba[0]].find(x=>pairs[bb[0]].includes(x)),D=Ds[0],Y=paths.map((p,n)=>2n*W[n]+p.reduce((s,x)=>s+x.D,0n));
 ok(paths[i].length===0&&2n*Y[i]<=3n*BigInt(K)*Z,"direct cheap common branch");
 for(let j=0;j<3;j++)if(j!==i){let T=paths[j].reduce((s,x)=>s+x.D,0n);ok(T<=D,"internal phase budget");if(T<D)ok(W[j]>Dmin/3n||T===D,"expensive deficit");}
}
for(let i=0;i<18000;i++){
 let X=8+r(20),P=1+r(20),K=8,Z=BigInt(3*X+1+P),D0=BigInt(p2(Number(16n*BigInt(K)*Z)+1));
 let paths=[[],[],[]],d=[D0*(1n<<BigInt(r(3))),D0*(1n<<BigInt(r(3)))],j=[2n,2n],W=[1n+BigInt(r(100)),1n+BigInt(r(100)),1n+BigInt(r(100))];
 let direct=r(4);for(let t=0;t<3;t++){if(t===direct)continue;let n=1+r(2);for(let p=0;p<n;p++){let D=D0*(1n<<BigInt(r(3))),A=D+2n,delta=2n*BigInt(r(8));paths[t].push({D,A,delta});W[t]+=1n+BigInt(r(80));}}
 let ports=d.map(D=>[BigInt(r(Number(D))),BigInt(r(Number(D))),BigInt(r(Number(D)))]);if(ports.some(A=>new Set(A).size<3))continue;
 out.randomThetaFixtures++;th(X,P,K,d,j,ports,paths,W);
}
for(let i=0;i<3000;i++){
 let X=10+r(20),P=2,K=8,Z=BigInt(3*X+1+P),D=BigInt(p2(Number(16n*BigInt(K)*Z)+1)),A=D+2n;
 let mk=()=>({D,A,delta:0n}),ports=[[0n,1n,A/2n],[0n,A/2n,1n]],paths=[[],[mk()],[mk()]];
 th(X,P,K,[D,D],[2n,2n],ports,paths,[1n,2n,2n]);out.deliberateDiamondFixtures++;
}
for(let z=0;z<10000;z++){
 let X=1+r(50),P=1+r(40),Z=BigInt(3*X+1+P),K=5+r(10),J=(BigInt(K)*Z-1n)/2n,D=BigInt(p2(Number(16n*BigInt(K)*Z)+1)),j=BigInt(1+r(X)),A=D+j;
 let w1=3n*D/2n+BigInt(r(Number(2n*J+1n)))-J,w2=3n*D/2n+BigInt(r(Number(2n*J+1n)))-J,g=BigInt(r(Number(A/2n)+1));
 ok(hit(w1+w2+g,8n*Z),"two common-parent diamond ears");out.diamondEarComparisons++;
}
// Check small minimum-degree-three graphs always exhibit a K4 or a theta with
// three branch paths of at least two edges. Not a substitute for the ear proof.
for(let n=4;n<=6;n++){
 let E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);
 for(let mask=0;mask<(1<<E.length);mask++){let G=Array.from({length:n},()=>new Set());for(let i=0;i<E.length;i++)if(mask>>i&1){let [u,v]=E[i];G[u].add(v);G[v].add(u);}out.smallGraphs++;
 if(G.some(x=>x.size<3))continue;out.minDegreeThreeGraphs++;
 let K4=false;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++){if([b,c,d].every(x=>G[a].has(x))&&G[b].has(c)&&G[b].has(d)&&G[c].has(d))K4=true;}
 if(K4){out.K4Graphs++;continue;}
 let theta=false;for(let a=0;a<n&&!theta;a++)for(let b=a+1;b<n&&!theta;b++){let ps=new Set();function dfs(v,mask){for(let w of G[v])if(w===b){if(v!==a)ps.add(mask);}else if(w!==a&&!(mask&(1<<w)))dfs(w,mask|1<<w);}dfs(a,0);let p=[...ps];for(let i=0;i<p.length&&!theta;i++)for(let j=i+1;j<p.length&&!theta;j++)if(!(p[i]&p[j]))for(let k=j+1;k<p.length;k++)if(!((p[i]|p[j])&p[k])){theta=true;break;}}
 ok(theta,"small min-degree graph");out.forbiddenThetaGraphs++;
 }
}
for(let i=0;i<3000;i++){let n=1,e=0,mu=0,d=0;for(let k=0;k<1+r(20);k++){if(r(3)===0){n+=3;e+=5;mu+=2;d++;}else{let l=3+r(8);n+=l-1;e+=l;mu++;}}ok(mu===e-n+1&&3*mu<=e+d,"cycle diamond rank");out.blockFixtures++;}
console.log(JSON.stringify(out,null,2));
