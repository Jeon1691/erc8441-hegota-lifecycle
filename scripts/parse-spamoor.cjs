// Pull the tx hashes this demo needs out of a spamoor frametx-lean log.
const fs = require('fs');
const [log, pk, out] = process.argv.slice(2);
const L = fs.readFileSync(log, 'utf8');
const m = (re) => { const x = L.match(re); return x ? x[1] : null; };
const leanpk = JSON.parse(fs.readFileSync(pk, 'utf8'));
const r = {
  migrationTx: m(/migrated EOA[^\n]*tx=(0x[0-9a-fA-F]{64})/),
  frameTxs: [...L.matchAll(/sent frame tx #\s*\d+: (0x[0-9a-fA-F]{64})/g)].map((x) => x[1]),
  sweepTx: m(/swept account[^\n]*tx=(0x[0-9a-fA-F]{64})/),
  template: m(/account template at (0x[0-9a-fA-F]{40})/),
  leanpk: { keccakPk: leanpk.keccakPk },
};
fs.writeFileSync(out, JSON.stringify(r, null, 2));
console.log(JSON.stringify({ migrationTx: r.migrationTx, frameTxs: r.frameTxs.length, sweepTx: r.sweepTx, template: r.template }));
