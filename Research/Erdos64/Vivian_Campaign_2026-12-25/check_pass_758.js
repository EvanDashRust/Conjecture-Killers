// Pass 758: finite controls on longest-path geometry, full-star served masks.
function pc(x){let k=0;while(x){x&=x-1;k++}return k}
function conn(g){let s=1,f=1;while(f){let b=f&-f;f^=b;let z=g[31-Math.clz32(b)]&~s;s|=z;f|=z}return s===(1<<g.length)-1}
function c4(g){for(let i=0;i<g.length;i++)for(let j=0;j<i;j++)if(pc(g[i]&g[j])>=2)return true;return false}
function getPath(g,k){function dfs(i,u,p){if(p.length===k)return p;let w=g[i]&~u;while(w){let b=w&-w;w^=b;let j=31-Math.clz32(b),q=dfs(j,u|b,[...p,j]);if(q)return q}return null}
 for(let i=0;i<g.length;i++){let p=dfs(i,1<<i,[i]);if(p)return p}return null}
let masks=0,graphs=0,ledgers=0,leafCharges=0,deep=0,compact=0,price4=0;
function verify(g,p){
 graphs++;let P=p.reduce((s,i)=>s|(1<<i),0),H=p.slice(1,5).reduce((s,i)=>s|(1<<i),0),outside=((1<<g.length)-1)&~P;
 if((g[p[0]]|g[p[5]])&outside)throw Error("endpoint outside");
 let req=0;for(let x=0;x<g.length;x++)if(pc(g[x])<3)req|=1<<x;
 for(let served=0;served<(1<<g.length);served++){
   if((served&req)!==req)continue;masks++;
   if(!served)continue; // radius-five input excludes an entirely unserved comp.
   let covered=served;for(let j=0;j<4;j++){for(let i=0,old=covered;i<g.length;i++)if(old&(1<<i))covered|=g[i]}
   if(covered!==(1<<g.length)-1)throw Error("distance from served set");
   let twoStep=g.some(z=>pc(z&served)>=2);
   if(twoStep)price4++;
   let charged=0;
   for(let x=0;x<g.length;x++){
     let bx=1<<x;if(H&bx)continue;
     if(pc(g[x])<=1){if(!(served&bx))throw Error("leaf unserved");continue}
     if(served&bx){if(!(g[x]&H))throw Error("served nonleaf missing hub");continue}
     if(pc(g[x]&H)>=2)continue;
     if(!(outside&bx)||pc(g[x]&H)!==1)throw Error("unserved endpoint/isolated");
     let leaves=g[x]&outside;
     if(pc(leaves)<2)throw Error("not enough leaves");
     for(let y=0;y<g.length;y++)if(leaves&(1<<y)){
       if(g[y]!==bx)throw Error("non-private leaf");
       if(charged&(1<<y))throw Error("double leaf charge");
     }
     charged|=leaves;leafCharges+=pc(leaves);
   }
   if(g.length===6)compact++;
   ledgers++;
 }
}
for(let n=6;n<=7;n++){
 let g=Array(n).fill(0),E=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)E.push([i,j]);
 function go(k){
   if(k===E.length){if(!conn(g))return;let p=getPath(g,6);if(p)verify(g,p);return}
   go(k+1);let [i,j]=E[k];g[i]|=1<<j;g[j]|=1<<i;
   if(!c4(g)&&(n===6||!getPath(g,7)))go(k+1);
   g[i]^=1<<j;g[j]^=1<<i;
 }go(0);
}
console.log("exhaustive connected P6-containing short-path graphs",graphs);
// Larger constructive controls: long spine, extra depth-two stars at
// its middle sites and leaves at interior sites. Only keep P7-free forms.
let generated=0;
for(let left=0;left<=3;left++)for(let right=0;right<=3;right++)for(let at=1;at<=4;at++){
 let adj=Array(6).fill(0);
 function add(){adj.push(0);return adj.length-1}
 function e(x,y){adj[x]|=1<<y;adj[y]|=1<<x}
 for(let i=0;i<5;i++)e(i,i+1);
 let x=add();e(at,x);for(let j=0;j<left;j++)e(x,add());
 for(let j=0;j<right;j++)e(at,add());
 if(getPath(adj,7))continue;
 verify(adj,[0,1,2,3,4,5]);generated++;
}
console.log("larger generated long-component controls",generated);
console.log("compatible served masks",masks,"projection/leaf ledgers",ledgers,"compact ledgers",compact,"price-four ledgers",price4,"charged leaves",leafCharges);
console.log("PASS");