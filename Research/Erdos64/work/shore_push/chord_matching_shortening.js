// All tight small Hamiltonian pieces, ordered by their literal spine labels.
const assert = require("node:assert/strict");
const fs = require("node:fs");

function search(k, defects) {
  const full = (1 << k) - 1;
  const required = k - 1 - (k - defects) / 2;
  const adj = new Int32Array(k);
  for (let i = 1; i < k; ++i) {
    adj[i - 1] |= 1 << i;
    adj[i] |= 1 << (i - 1);
  }
  const chords = [];
  const result = {k, defects, required, nodes: 0, matches: 0, witness: null};
  const index = (bit) => 31 - Math.clz32(bit);

  function tooShort() {
    let reach = 1, frontier = 1;
    for (let d = 1; d < required; ++d) {
      let neighbors = 0;
      while (frontier) {
        const bit = frontier & -frontier;
        frontier ^= bit;
        neighbors |= adj[index(bit)];
      }
      frontier = neighbors & ~reach;
      if (frontier & (1 << (k - 1))) return true;
      reach |= frontier;
    }
    return false;
  }

  function closesDyadic(i, j) {
    // Before insertion: a vertex-simple path of length D-1 creates a D-cycle.
    const target = 1 << j;
    const longest = (1 << index(k)) - 1;
    function dfs(u, depth, seen) {
      let candidates = adj[u] & ~seen;
      if (candidates & target) {
        const cycleLength = depth + 2;
        if (cycleLength >= 4 && !(cycleLength & (cycleLength - 1))) return true;
        candidates ^= target;
      }
      if (depth + 1 >= longest) return false;
      while (candidates) {
        const bit = candidates & -candidates;
        candidates ^= bit;
        if (dfs(index(bit), depth + 1, seen | bit)) return true;
      }
      return false;
    }
    return dfs(i, 0, 1 << i);
  }

  function visit(remaining, unusedDefects, covered) {
    ++result.nodes;
    if (!remaining) {
      if (unusedDefects === 0 && covered === (full >> 1)) {
        ++result.matches;
        if (result.witness === null) result.witness = chords.map(e => [...e]);
      }
      return;
    }
    const first = remaining & -remaining;
    const i = index(first);
    const rest = remaining ^ first;
    if (unusedDefects && i !== 0 && i !== k - 1)
      visit(rest, unusedDefects - 1, covered);
    let partners = rest & ~(1 << (i + 1));
    while (partners) {
      const bit = partners & -partners;
      partners ^= bit;
      const j = index(bit);
      // The direct one-chord spine route already bounds the distance.
      if (k - j + i < required || closesDyadic(i, j)) continue;
      adj[i] |= bit;
      adj[j] |= first;
      if (!tooShort()) {
        chords.push([i, j]);
        visit(rest ^ bit, unusedDefects, covered | ((1 << j) - (1 << i)));
        chords.pop();
      }
      adj[i] ^= bit;
      adj[j] ^= first;
    }
  }
  visit(full, defects, 0);
  return result;
}

const rows = [];
for (const [defects, maximum] of [[0, 22], [1, 17], [2, 12]]) {
  for (let k = defects % 2 ? 3 : 4; k <= maximum; k += 2)
    rows.push(search(k, defects));
}
const certificate = process.argv[2];
if (certificate) assert.deepEqual(rows, JSON.parse(fs.readFileSync(certificate)));
else process.stdout.write(JSON.stringify(rows, null, 2) + "\n");
