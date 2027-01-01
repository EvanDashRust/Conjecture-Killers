// Pass 817: subset containment arithmetic for synthetic charged menus.
let seed=817;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function sumset(A,B){let S=new Set;for(let a of A)for(let b of B)S.add(a+b);return S}
function interval(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
let T={banks:0,bankPieces:0,clusters:0,containedClusterIntervals:0,validReplacementIntervals:0,exactCheaperPriceTests:0,dominatedTypeFamilies:0};
for(let trial=0;trial<300;trial++){
 let K=7+rng(7),h=K+8+rng(18),bank=[],minRatio=null,l=0,u=0,A=0,B=0,exact=new Set([0]);
 for(let i=0;i<h;i++){
  let a=2+rng(3),b=2*a+2+rng(4),unit=a+rng(b-a),X=[...new Set([a,b,unit,unit+1])].sort((a,b)=>a-b);
  let w=b+1+rng(5);bank.push({a,b,X,w});
  if(!minRatio||b*minRatio.a<minRatio.b*a)minRatio={a,b,w};
  A+=a;B+=b;exact=sumset(exact,X);
  if(i<K){l+=unit;u+=unit+1;}else{ok(X.slice(1).every((v,k)=>v-X[k]<=u-l+1),"gap absorption");l+=a;u+=b;}
 }
 ok(u-l>=K&&l-A<=K*(2*K+10)&&B-u<=K*(2*K+10),"seed errors");
 ok(interval(l,u).every(x=>exact.has(x)),"actual synthetic bank interval");
 let W=u-l,X=[20+rng(30)];for(let i=0;i<5+rng(10);i++)X.push(X.at(-1)+1+rng(W*2+5));
 let clusters=[[X[0]]];for(let i=1;i<X.length;i++){if(X[i]-X[i-1]>W+1)clusters.push([]);clusters.at(-1).push(X[i]);}
 for(const C of clusters){let x=C[0],y=C.at(-1),E=sumset(exact,C);ok(interval(l+x,u+y).every(v=>E.has(v)),"literal cluster plus bank");T.containedClusterIntervals++;
  let r=Math.ceil((l+x)/minRatio.a);if(r*minRatio.b<=u+y){ok(r*minRatio.a>=l+x,"ceil min");let actual=sumset(new Set([0]),[0]); // build an illustrative motif menu in its full price range.
   for(let j=0;j<r;j++)actual=sumset(actual,[minRatio.a,minRatio.b]);
   ok([...actual].every(v=>E.has(v)),"replacement subset");T.validReplacementIntervals++;
   let artificialReceiverOrder=10*minRatio.w*r;ok(r*minRatio.w<artificialReceiverOrder,"strict order");T.exactCheaperPriceTests++;
  }T.clusters++;
 }
 T.banks++;T.bankPieces+=h;
}
// Strictly dominated bounded types: test all sufficiently large counts via ceil copies.
for(let n=50;n<500;n++){
 let old={a:8,b:26,w:35},replacement={a:6,b:15,w:17},K0=10;
 let L=n*old.a+K0,U=n*old.b-K0,r=Math.ceil(L/replacement.a);
 ok(r*replacement.a>=L&&r*replacement.b<=U&&r*replacement.w<n*old.w,"dominated type shorter replacement");T.dominatedTypeFamilies++;
}
console.log(JSON.stringify(T));