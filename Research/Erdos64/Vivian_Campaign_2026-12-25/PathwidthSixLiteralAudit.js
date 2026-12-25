undefined
const fs=require("node:fs");const data=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));if(!data.samples)throw Error("generate with --audit-all");const report=x=>console.error(JSON.stringify(x));console.log(JSON.stringify(independentClosure(data.n,data.limit,data.triangleFree,data.samples,report),null,2));
