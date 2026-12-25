// Verify the improved affine density certificates from the existing exact density data.
const fs=require("node:fs"),path=require("node:path");
const D=JSON.parse(fs.readFileSync(path.join(__dirname,"PortDensityBounds.json"),"utf8"));
const rows=Object.values(D.dens).map(x=>({b:x.b,n:x.n,g:x.min,a:x.b<6?-3:3*(x.b-2)-(x.b===6&&x.n===18?1:0)}));
for(const [key,d,x,y,c] of [["n",2439,405,1694,60360],["b",575,4,85,3166]]){
 const s=rows.map(r=>c+x*r.g+y*r.a-d*r[key]);
 if(s.some(v=>v<0))throw Error("negative slack");
 console.log(JSON.stringify({key,rows:s.length,minSlack:Math.min(...s),maxSlack:Math.max(...s)}));
}
