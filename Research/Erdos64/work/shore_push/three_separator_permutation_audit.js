// Verify the exported 16-edge certificate using independently generated
// permutations of visible junctions, not a walk through a traversal graph.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const { createHash } = require("node:crypto");

const file = process.argv[2] || path.join(__dirname, "three_separator_states16.json");
const raw = fs.readFileSync(file);
const states = JSON.parse(raw);
const full = (1 << 17) - 1;
const forbidden = (1 << 4) | (1 << 8) | (1 << 16);
const pairs = [[0, 1], [0, 2], [1, 2]];
const pair = (a, b) => 4 * Math.min(a, b) + Math.max(a, b);
const index = (a, b) => pairs.findIndex(([x, y]) => pair(x, y) === pair(a, b));
const bit = a => 1 << a;

function* ordered(prefix, rest) {
    yield prefix;
    for (const x of rest) {
        yield* ordered([...prefix, x], rest.filter(y => y !== x));
    }
}

// The orientation of a triangle changes when it is viewed from its parent.
// Check closure under all six relabellings before fixing increasing local labels.
const stateKey = (degrees, masks) => degrees.join(",") + "/" + masks.join(",");
const stateKeys = new Set(states.map(([d, p]) => stateKey(d, p)));
assert.equal(states.length, 59);
assert.equal(stateKeys.size, states.length);
for (const [degrees, masks] of states) {
    assert.equal(degrees.length, 3);
    assert.equal(masks.length, 6);
    assert(degrees.every(d => d === 1 || d === 2));
    assert(masks.every(m => Number.isInteger(m) && m >= 0 && m <= full));
    for (const perm of ordered([], [0, 1, 2])) {
        if (perm.length !== 3) continue;
        const p = pairs.flatMap(([a, b]) => {
            const i = 2 * index(perm[a], perm[b]);
            return masks.slice(i, i + 2);
        });
        assert(stateKeys.has(stateKey(perm.map(x => degrees[x]), p)));
    }
}

// A circuit has two or more visible junctions. The two-junction case has
// two distinct resources and is evaluated by twoCycle below.
const circuits = [];
const paths = [];
for (const seq of ordered([], [0, 1, 2, 3])) {
    const n = seq.length;
    if (n < 2) continue;
    const sites = seq.reduce((s, x) => s | bit(x), 0);
    const steps = seq.slice(1).map((x, i) => pair(x, seq[i]));
    const start = seq[0], last = seq[n - 1];
    if (n >= 3 && start === Math.min(...seq) && seq[1] < last) {
        circuits.push({ steps: [...steps, pair(last, start)], sites });
    }
    if (start < last && last < 3) {
        paths.push({ steps, sites, bin: 2 * index(start, last), third: bit(3 - start - last) });
    }
}

let nextId = 0;
function resource() {
    return { id: nextId++, options: Array.from({ length: 16 }, () => []) };
}
function child(labels, state) {
    const r = resource();
    const [degree, masks] = state;
    r.delta = [0, 0, 0, 0];
    labels.forEach((v, i) => { r.delta[v] = degree[i]; });
    pairs.forEach(([x, y], i) => {
        const choices = r.options[pair(labels[x], labels[y])];
        if (masks[2 * i]) choices.push([0, masks[2 * i]]);
        if (masks[2 * i + 1]) choices.push([bit(labels[3 - x - y]), masks[2 * i + 1]]);
    });
    return r;
}
const direct = new Map();
for (const [a, b] of [[0, 3], [1, 3], [2, 3], [0, 2], [1, 2]]) {
    const r = resource();
    r.options[pair(a, b)].push([0, bit(1)]);
    direct.set(pair(a, b), r);
}
const face = pairs.map(([a, b]) => states.map(st => child([a, b, 3], st)));
const rootFace = states.map(st => child([0, 1, 2], st));

function addLengths(a, b) {
    let result = 0;
    for (; a; a &= a - 1) result |= b << (31 - Math.clz32(a & -a));
    return result & full;
}

const twoMemo = new Map();
function twoCycle(a, b) {
    const key = nextId * Math.min(a.id, b.id) + Math.max(a.id, b.id);
    if (twoMemo.has(key)) return twoMemo.get(key);
    for (let u = 0; u < 4; u++) for (let v = u + 1; v < 4; v++) {
        const ix = pair(u, v);
        for (const [h, m] of a.options[ix]) for (const [j, n] of b.options[ix]) {
            if (!(h & j) && (addLengths(m, n) & forbidden)) {
                twoMemo.set(key, true);
                return true;
            }
        }
    }
    twoMemo.set(key, false);
    return false;
}

function evaluate(resources, wantProfile) {
    for (let i = 0; i < resources.length; i++) for (let j = 0; j < i; j++) {
        if (twoCycle(resources[i], resources[j])) return null;
    }
    const out = Array(6).fill(0);
    const options = Array.from({ length: 16 }, () => []);
    resources.forEach((resource, i) => resource.options.forEach((choices, key) => {
        for (const [hidden, mask] of choices) options[key].push([bit(i), hidden, mask]);
    }));
    // The full permutation of visible sites is fixed in advance. A child's
    // internally visited third port cannot occur in it or in another move.
    function fits(route, i, spent, sites, lengths, cycle) {
        if (i === route.steps.length) {
            if (cycle) return Boolean(lengths & forbidden);
            out[route.bin + Number(Boolean(sites & route.third))] |= lengths;
            return false;
        }
        for (const [resource, hidden, mask] of options[route.steps[i]]) {
            if ((spent & resource) || (sites & hidden)) continue;
            const total = addLengths(lengths, mask);
            if (total && fits(route, i + 1, spent | resource, sites | hidden, total, cycle)) {
                return true;
            }
        }
        return false;
    }
    for (const r of circuits) if (fits(r, 0, 0, r.sites, 1, true)) return null;
    if (wantProfile) for (const r of paths) fits(r, 0, 0, r.sites, 1, false);
    return out;
}

const counts = { branch: 0, survivingBranch: 0, twoRoot: 0, singleRoot: 0 };
function complete(chosen, degree, large) {
    const upper = large ? [2, 2, 9] : [2, 2, 2];
    for (let subset = 0; subset < 8; subset++) {
        const links = [...chosen], d = [];
        let center = degree[3];
        for (let j = 0; j < 3; j++) {
            const incident = Boolean(subset & bit(j));
            d.push(degree[j] + Number(incident));
            if (incident) {
                links.push(direct.get(pair(j, 3)));
                center++;
            }
        }
        if (center < 3 || d.some((n, j) => n < 1 || n > upper[j])) continue;
        if (large) {
            let rootZ = d[2];
            for (let j = 0; j < 2; j++) if (d[j] === 1) {
                links.push(direct.get(pair(j, 2)));
                rootZ++;
            }
            if (rootZ < 3) continue;
            counts.singleRoot++;
            assert.equal(evaluate(links, false), null, "one-branch root survives");
        } else {
            counts.branch++;
            const masks = evaluate(links, true);
            if (masks === null) continue;
            counts.survivingBranch++;
            assert(states.some(([q, p]) => q.every((x, i) => x === d[i])
                && p.every((m, i) => (m & masks[i]) === m)), "closure failed");
        }
    }
}
function enumerate(large) {
    const limit = large ? 4 : 3, cap = large ? [2, 2, 9] : [2, 2, 2];
    function chooseFromFace(which, first, chosen, degree) {
        if (which === 3) {
            complete(chosen, degree, large);
            return;
        }
        chooseFromFace(which + 1, 0, chosen, degree);
        if (chosen.length === limit) return;
        for (let j = first; j < face[which].length; j++) {
            const option = face[which][j];
            const d = degree.map((x, i) => x + option.delta[i]);
            if (cap.some((bound, i) => d[i] > bound)) continue;
            chooseFromFace(which, j, [...chosen, option], d);
        }
    }
    chooseFromFace(0, 0, [], [0, 0, 0, 0]);
}
enumerate(false);
for (let i = 0; i < states.length; i++) for (let j = i; j < states.length; j++) {
    const d = states[i][0].map((v, k) => v + states[j][0][k]);
    if (d[0] !== 2 || d[1] !== 2 || d[2] < 3) continue;
    counts.twoRoot++;
    assert.equal(evaluate([rootFace[i], rootFace[j]], false), null, "two-branch root survives");
}
enumerate(true);
console.log(JSON.stringify({ sha256: createHash("sha256").update(raw).digest("hex"), ...counts }));
