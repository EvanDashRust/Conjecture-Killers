// Local terminal trimming and actual-path tests for one-joint sides.
// Synthetic graphs need not be dyadic-free: smaller-comparison-invalid
// coincidences are recorded, while legal trims are checked explicitly.
let st=59617;function rnd(n){st=(Math.imul(st,1664525)+1013904223)>>>0;return st%n;}function ck(a,m){if(!a)throw Error(m);}
let sides=0,legal=0,trivial=0,smallCompare=0,trimTwice=0,paths=0,powerOpens=0;
for(let tr=0;tr<5000;tr++){
 let n=2+rnd(7),z=n,h=n+1,h2=n+2,A=Array.from({length:n+3},()=>new Set());
 function add(a,b){if(a!==b){A[a].add(b);A[b].add(a);}}
 for(let i=1;i<n;i++)add(i,rnd(i));for(let i=0;i<n;i++)for(let j=0;j<rnd(4);j++)add(i,rnd(n));
 let x=rnd(n),w=rnd(n);while(w===x)w=rnd(n);
 let type=rnd(3),twoZ=rnd(2)===0,b=rnd(n),c=rnd(n);while(c===b)c=rnd(n);
 add(h,x);if(type===1)add(h,w);if(type===2)add(h2,w);add(z,b);if(twoZ)add(z,c);
 // Complete internal degrees where possible, without changing boundary data.
 let ok=true;for(let i=0;i<n;i++)while(A[i].size<3){let opts=Array.from({length:n},(_,j)=>j).filter(j=>j!==i&&!A[i].has(j));if(!opts.length){ok=false;break;}add(i,opts[rnd(opts.length)]);}if(!ok)continue;sides++;
 const B=A.map(a=>new Set(a));let chosen=h;
 // Two K labels: choose the one actually used by a presumed power link.
 if(type===2&&rnd(2)===0)chosen=h2;
 let oth=chosen===h?h2:h;if(type===2){for(let u of [...B[oth]])B[u].delete(oth);B[oth].clear();}
 let a=chosen,t=z,used=new Set(type===2?[oth]:[h2]),leads=[];
 function remove(v){used.add(v);for(let u of [...B[v]])B[u].delete(v);B[v].clear();}
 function trim(v){let k=[...B[v]][0];leads.push([v,k]);remove(v);return k;}
 if(B[a].size===1)a=trim(a);if(B[t].size===1)t=trim(t);
 if(a===t){if(type===2){trivial++;}else{smallCompare++;}continue;}
 if(B[t].size===1){t=trim(t);trimTwice++;}
 if(a===t||B[a].size<2||B[t].size<2){smallCompare++;continue;}
 let spare=0;for(let i=0;i<n+3;i++)if(!used.has(i)&&i!==a&&i!==t){ck(B[i].size>=2,"hidden low site");if(B[i].size===2)spare++;}
 ck(spare<=1,"too many spare sites");legal++;
 // Check fixed lead restoration on sampled actual simple root paths.
 let seen=new Set([a]),p=[a];function dfs(v){if(v===t){paths++;return p.slice();}for(let u of B[v])if(!seen.has(u)&&!used.has(u)){seen.add(u);p.push(u);let q=dfs(u);if(q)return q;p.pop();seen.delete(u);}return null;}
 let path=dfs(a);ck(path,"disconnection");
 const leA=leads.filter(e=>e[0]===chosen),tail=leads.slice(leA.length).map(e=>e[0]).reverse();
 let actual=[...(leA.length?[chosen]:[]),...path,...tail];
 ck(actual[0]===chosen&&actual.at(-1)===z&&new Set(actual).size===actual.length,"bad expansion");
 for(let j=1;j<actual.length;j++)ck(A[actual[j-1]].has(actual[j]),"invented edge");
 // Search any power link in original side to validate the boundary opening form.
 let labels=new Set(type===2?[h,h2,z]:[h,z]),found=false;
 for(let root of labels){let path=[root],seen2=new Set(path);function go(v){if(path.length>1&&labels.has(v))return v!==root&&[2,4,8,16].includes(path.length-1);
   for(let u of A[v])if(!seen2.has(u)){seen2.add(u);path.push(u);if(go(u))return true;path.pop();seen2.delete(u);}return false;}
  if(go(root)){ck(path.slice(1,-1).every(v=>!labels.has(v)),"boundary reentry");found=true;break;}}
 if(found)powerOpens++;
}
console.log(JSON.stringify({sides,legal,trivial,smallCompare,trimTwice,paths,powerOpens}));