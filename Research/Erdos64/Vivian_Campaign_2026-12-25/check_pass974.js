// Pass 974: exact physical bank inheritance on all three new labels.
const ck=(b,m)=>{if(!b)throw Error(m)};
let hosts=0,closures=0,checks=0;
for(let a=4;a<=12;a++)for(let x=1;x<a;x++)for(let y=1;y<a;y++)for(let z=1;z<a;z++){
 if(new Set([x,y,z]).size!==3)continue;
 let adj=Array.from({length:a+1},()=>[]);
 const e=(u,v)=>{ck(u!==v&&!adj[u].includes(v),"simple");adj[u].push(v);adj[v].push(u)};
 const v=()=>{adj.push([]);return adj.length-1};
 const path=(s,t,k)=>{let p=[s];for(let i=1;i<k;i++){let u=v();e(p.at(-1),u);p.push(u)}e(p.at(-1),t);p.push(t);return p};
 for(let i=0;i<a;i++)e(i,i+1);
 let b=v(),c=v(),Y=path(y,b,1+(x+y)%3),Z=path(z,c,1+(x+z)%4),U=path(b,c,3),j=U[1],arm=path(x,j,4),ordinary=new Set([...U.slice(1,-1),...arm.slice(1,-1)]);
 let l=4+(a+x)%4,u=l+3,bank=[];for(let p=l;p<=u;p++)bank.push(path(0,a,p));
 const rev=p=>[...p].reverse(),join=(...paths)=>paths.reduce((a,b)=>{if(!a.length)return [...b];ck(a.at(-1)===b[0],"joint");return a.concat(b.slice(1))},[]);
 const rail=(r,s)=>Array.from({length:Math.abs(r-s)+1},(_,i)=>r+(s>=r?i:-i));
 function exterior(A,B,left,right){
  let r=A.at(-1),s=B.at(-1),shift=A.length+B.length-2+(r<s?r+a-s:a-r+s);
  let actual=[];
  for(let p of bank){let q=r<s?join(A,rail(r,0),p,rail(a,s),rev(B)):join(A,rail(r,a),rev(p),rail(0,s),rev(B));ck(q[0]===left&&q.at(-1)===right,"ends");
   ck(new Set(q).size===q.length,"simple exterior");ck(q.slice(1,-1).every(v=>!ordinary.has(v)),"exterior off module");
   ck(q.every((v,i)=>i===0||adj[q[i-1]].includes(v)),"actual edges");actual.push(q.length-1);closures++;
  }
  ck(actual.every((v,i)=>v===l+shift+i),"exact translated menu");ck(actual.at(-1)-actual[0]===u-l&&actual.at(-1)-2*actual[0]===u-2*l-shift,"width and signed debt");checks++;
 }
 exterior([x],rev(Y),x,b);exterior([x],rev(Z),x,c);exterior(rev(Y),rev(Z),b,c);hosts++;
}
console.log(JSON.stringify({hosts,closures,checks}));
