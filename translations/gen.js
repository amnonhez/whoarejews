// node gen.js xx -> deploy/lang/xx.js from the numbered translations
const fs=require("fs"),vm=require("vm"),l=process.argv[2],D="/home/claude/deploy/lang/",c={T:{},window:{}};vm.createContext(c);
for(const f of["en","en2"])vm.runInContext(fs.readFileSync(D+f+".js","utf8"),c);
const L=JSON.parse(fs.readFileSync("/home/claude/tr/en.list.json")),M=new Map();
for(const p of fs.readdirSync(".").filter(x=>new RegExp("^"+l+"\\d+\\.txt$").test(x)))for(const r of fs.readFileSync(p,"utf8").split("\n")){const m=r.match(/^(\d+)\|(.*)$/);if(m&&m[2])M.set(L[m[1]-1],m[2])}
const miss=[],bad=[],REF=s=>(s.match(/\{(\d+|s|n)\}/g)||[]).sort().join(),TAG=s=>(s.match(/<[^>]+>/g)||[]).join();
const nb=s=>l==="fr"?s.replace(/ ([;:?!»%])/g,"\u00a0$1").replace(/« /g,"«\u00a0").replace(/(\d) (\d{3})\b/g,"$1\u202f$2"):s;
const t=s=>{if(!s||/[א-ת]{2}|[\u0621-\u064a]{2}/.test(s)&&!/<b>/.test(s)||/^(he|en|ar)$/.test(s))return s;const v=M.get(s);if(v===undefined){if(!/^[\d–\-\s.,%]*$/.test(s)&&s!=="…")miss.push((L.indexOf(s)+1)+"|"+s.slice(0,60));return s}
const A=REF(s),B=REF(v);if(A!==B&&!/World English Bible/.test(s))bad.push((L.indexOf(s)+1)+" "+A+" vs "+B);if(TAG(s)!==TAG(v))bad.push("tag "+(L.indexOf(s)+1));return nb(v)};
const w=o=>typeof o==="string"?t(o):Array.isArray(o)?o.map(w):o&&typeof o==="object"?Object.fromEntries(Object.entries(o).map(([k,v])=>[k,w(v)])):o;
const R=w(c.T.en);fs.writeFileSync(D+l+".js","T."+l+"="+JSON.stringify(R)+";\n");console.log(l,"missing",miss.length,miss.join(" ; "),"\nBAD",bad);
