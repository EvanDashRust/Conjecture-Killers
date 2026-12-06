// Check every way to identify at least two disjoint seams between two completed cells.
const fs = require('fs');
const tiles = JSON.parse(fs.readFileSync(process.argv[2], 'utf8').replace(/^\uFEFF/, ''));

function assemble(a, b, links) {
    const labels = Array.from({length: a.n + b.n}, (_, i) => i);
    for (const [i, j, sign] of links) {
        for (let side = 0; side < 2; side++) {
            labels[a.n + b.seams[j][side ^ sign]] = a.seams[i][side];
        }
    }
    const names = [...new Set(labels)];
    const adj = names.map(() => new Set());
    function edge(i, j) {
        const u = names.indexOf(labels[i]), v = names.indexOf(labels[j]);
        if (u === v) throw Error('loop');
        adj[u].add(v);
        adj[v].add(u);
    }
    for (const [u, v] of a.edges) edge(u, v);
    for (const [u, v] of b.edges) edge(u + a.n, v + a.n);
    return adj.map(row => Array.from(row));
}

function dyadic(adj) {
    const used = new Uint8Array(adj.length);
    function extend(start, here, left) {
        if (left === 0) return adj[here].includes(start);
        for (const v of adj[here]) {
            if (v <= start || used[v]) continue;
            used[v] = 1;
            const found = extend(start, v, left-1);
            used[v] = 0;
            if (found) return true;
        }
        return false;
    }
    for (let length = 4; length <= adj.length; length *= 2) {
        for (let s = 0; s <= adj.length-length; s++) {
            if (extend(s, s, length-1)) return length;
        }
    }
    return 0;
}

function test(a, b) {
    const count = {}, survivors = [];
    function visit(i, occupied, links) {
        if (i === a.seams.length) {
            if (links.length < 2) return;
            const n = dyadic(assemble(a, b, links));
            count[n] = (count[n] || 0) + 1;
            if (n === 0) survivors.push(links.slice());
            return;
        }
        visit(i+1, occupied, links);
        for (let j = 0; j < b.seams.length; j++) {
            if (occupied & (1 << j)) continue;
            for (let twist = 0; twist < 2; twist++) {
                links.push([i, j, twist]);
                visit(i+1, occupied | (1 << j), links);
                links.pop();
            }
        }
    }
    visit(0, 0, []);
    return {a:a.word, b:b.word, count, survivors};
}

if (require.main === module) {
    for (let i=0; i<tiles.length; i++) {
        for (let j=0; j<=i; j++) {
            console.log(JSON.stringify(test(tiles[i],tiles[j])));
        }
    }
}
