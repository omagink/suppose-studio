# sheet at several points of every shot: sh.sh story "fracs" out
node --input-type=module - "$1" "$2" <<'N' > /tmp/ts_$1
import fs from 'fs';const [,,s,f]=process.argv;const d=JSON.parse(fs.readFileSync(`/home/claude/rob/${s}.json`));const src=fs.readFileSync(`/home/claude/rob/${s}.js`,'utf8');const at=[...src.matchAll(/\{at:(\[[^\]]+\]|\d+)/g)].map(m=>JSON.parse(m[1]));const t=at.map((a,i)=>{const[l,w]=Array.isArray(a)?a:[a,0];return i?d.L[l].w[w][0]-.04:0});t.push(d.END);console.log(at.flatMap((_,i)=>f.split(',').map(q=>(t[i]+(t[i+1]-t[i])*q).toFixed(2))).join(','));
N
timeout 580 node run.mjs $1 sheet $(cat /tmp/ts_$1) $3 240
