
import fs from 'fs';
import * as slh from '@noble/post-quantum/slh-dsa.js';
const alg = slh.slh_dsa_sha2_128s;
const hx = s => Uint8Array.from(Buffer.from(s.replace(/^0x/,''),'hex'));
const lines = fs.readFileSync(new URL('../cases/cases8141.txt', import.meta.url).pathname,'utf8').trim().split('\n');
const layouts = {
 'pk|msg|sig': b => [b.slice(0,32), b.slice(32,64), b.slice(64)],
 'msg|pk|sig': b => [b.slice(32,64), b.slice(0,32), b.slice(64)],
 'pk|sig|msg': b => [b.slice(0,32), b.slice(b.length-32), b.slice(32,b.length-32)],
};
for (const [ln, f] of Object.entries(layouts)) {
  let agree=0, tot=0;
  for (const l of lines) {
    const [name, exp, data] = l.split(' ');
    const b = hx(data); const [pk,msg,sig] = f(b);
    let ok=false; try { ok = pk.length===32 && sig.length===7856 && alg.verify(sig, msg, pk); } catch(e){ ok=false; }
    tot++; if ((ok?1:0)===Number(exp)) agree++;
  }
  console.log(ln, agree+'/'+tot);
}
