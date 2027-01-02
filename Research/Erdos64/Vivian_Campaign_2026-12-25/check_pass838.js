// Pass838 exact finite arithmetic controls; no minimum graph is fabricated.
const ck=(x,msg)=>{if(!x)throw Error(msg)},pow=x=>x>=4&&(x&(x-1))===0;
function comb(n,k,j=0,a=[]){if(!k)return[a];let out=[];for(let i=j;i<=n-k;i++)out.push(...comb(n,k-1,i+1,[...a,i]));return out}
function perms(a){if(!a.length)return[[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[x,...p]))}
let tests=0,good=0,positiveH=0,perfect=0,maxSlack=0;
for(let L=2;L<=7;L++)for(let R=2;R<=7;R++)for(let m=1;m<=Math.min(L,R,5);m++)for(let X of comb(L,m))for(let Y of comb(R,m))for(let V of perms(Y))for(let p of [1,2,4]){
 let ell=L-m,r=R-m,H=L+R;
 let ok=true;
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){
  let dx=X[j]-X[i],dy=V[j]-V[i];
  if(pow(2*p+dx+Math.abs(dy)))ok=false;
  if(dy>0)H=Math.min(H,dx+dy-2*p);
 }
 if(!ok||H<1)continue;tests++;
 for(let h of new Set([1,H,Math.max(1,H-1)])){
  let K=Math.max(1,m+ell+r-h-2*p+2),rank=[0],a1=0;
  for(let i=1;i<m;i++){if(V[i]>V[i-1])a1++;rank.push(a1)}
  ck(a1+1<=K,"source run bound");
  let ord=[...X.keys()].sort((i,j)=>V[i]-V[j]),a2=0,switches=0,bad=0,consecutive=0;
  for(let k=1;k<m;k++){
   let i=ord[k-1],j=ord[k];
   if(X[j]>X[i])a2++;
   if(rank[i]!==rank[j])switches++;
   let isGood=rank[i]===rank[j]&&V[j]-V[i]===1&&X[i]-X[j]===1;
   if(isGood){consecutive++;good++;ck(consecutive<p,"forbidden diagonal streak")}
   else {bad++;consecutive=0}
  }
  ck(a2+1<=K&&switches<=K*K-1&&bad<=switches+ell+r,"hole charge");
  ck(m<=p*(K*K+ell+r),"matching bound");positiveH++;if(ell+r===0)perfect++;
  maxSlack=Math.max(maxSlack,p*(K*K+ell+r)-m);
 }
}
console.log(JSON.stringify({tests,positiveH,perfect,good,maxSlack}));
// Exact chord-only corollary bookkeeping (including the possible unique q).
let bills=0;for(let H=1;H<=1000;H++)for(let C=1;C<=60;C++)for(let e of [0,1]){
 let P=2*H+C,n=P+1,L=Math.floor(P/2)+1,R=n-L;
 for(let sL=0;sL<=Math.max(0,L-H-1);sL++)for(let sR=0;sR<=Math.max(0,R-H-1);sR++){
  let holes=2*(sL+sR)+e;if((n-holes)%2)continue;let m=(n-holes)/2;if(m<0||m>Math.min(L,R))continue;
  let K=Math.max(1,(C+1+holes)/2);
  ck(holes<=2*C-2+e,"hole estimate");if(m<=K*K+holes)ck(4*H<=9*C*C+10*C-8,"quadratic conclusion");bills++;
 }
}
console.log(JSON.stringify({bills}));
