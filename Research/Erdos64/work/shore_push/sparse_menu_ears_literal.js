// Independent physical-edge replay of the six-value menu obstruction.
// No disjoint-path sums or formulas for new cycle lengths are used.
// --longest selects the required spine and removes all longer allowed values.
// --one-spare permits one unidentified degree-two interior. Selecting it at
// a node consumes the exemption without adding an ear or increasing depth.
// --first-leaf permits degree one at terminal 0 and requires degree two at t.
// Both these modes omit all degree upper bounds. Any saturated, depth-limit,
// or node-limit leaf prevents this run from certifying the proposed exclusion.
"use strict";

const sixValues = [4, 7, 8, 9, 10, 14];
const arguments_ = process.argv.slice(2);
const longest = arguments_.filter(x => x.startsWith("--longest="));
const t = longest.length ? Number(longest[0].slice("--longest=".length)) : 14;
if (longest.length > 1 || !sixValues.includes(t)) throw Error("Invalid longest path.");
function limit(name, fallback) {
    const options = arguments_.filter(x => x.startsWith(name + "="));
    const number = options.length ? Number(options[0].slice(name.length + 1)) : fallback;
    if (options.length > 1 || !Number.isSafeInteger(number) || number < 1) throw Error(name);
    return number;
}
const depthLimit = limit("--depth", 6), nodeLimit = limit("--nodes", 5000);
const menu = new Set(sixValues.filter(x => x <= t));
const flags = new Set(arguments_.filter(x => !["--longest=", "--depth=", "--nodes="].some(p => x.startsWith(p))));
const modes = ["--free-terminals", "--one-free", "--one-spare", "--first-leaf"];
if ([...flags].some(x => !modes.includes(x)) || flags.size > 1) {
    throw Error("Use at most one mode from " + modes.join(", "));
}
const caps = [flags.size && !flags.has("--one-free") ? Infinity : 2,
              flags.size ? Infinity : 2];

function extend(graph, a, b, length) {
    const next = graph.map(row => [...row]);
    let prev = a;
    for (let step = 1; step < length; ++step) {
        const fresh = next.length;
        next.push([prev]);
        next[prev].push(fresh);
        prev = fresh;
    }
    next[prev].push(b);
    next[b].push(prev);
    return next;
}

function pathExists(graph, from, to, forbiddenEdge, accept) {
    const onPath = new Uint8Array(graph.length);
    function visit(v, length) {
        if (v === to) return accept(length);
        onPath[v] = 1;
        for (const w of graph[v]) {
            if (onPath[w]) continue;
            if (forbiddenEdge && ((v === forbiddenEdge[0] && w === forbiddenEdge[1]) ||
                                 (v === forbiddenEdge[1] && w === forbiddenEdge[0]))) continue;
            if (visit(w, length + 1)) return true;
        }
        onPath[v] = 0;
        return false;
    }
    return visit(from, 0);
}

function dyadic(length) {
    return length >= 4 && (length & (length - 1)) === 0;
}

function domain(graph, u, stopAfter) {
    const choices = [];
    for (let v = 0; v < graph.length; ++v) {
        if (v === u || (v === 0 && graph[v].length >= caps[0]) ||
                       (v === t && graph[v].length >= caps[1])) continue;
        // Every ear is on a simple terminal path of the extended graph:
        // in its two-connected cap an ear edge and the virtual st edge share a cycle.
        for (let length = 1; length <= t; ++length) {
            if (length === 1 && graph[u].includes(v)) continue;
            const next = extend(graph, u, v, length);
            if (pathExists(next, 0, t, null, d => !menu.has(d))) continue;
            // All newly created cycles use the first new edge of this ear.
            const w = length === 1 ? v : graph.length;
            if (pathExists(next, u, w, [u, w], d => dyadic(d + 1))) continue;
            choices.push([u, v, length]);
            if (choices.length >= stopAfter) return choices;
        }
    }
    return choices;
}

const spine = Array.from({length: t + 1}, (_, i) =>
    [i-1, i+1].filter(v => v >= 0 && v <= t));
const stats = {nodes: 0, contradictions: 0, saturated: 0, depthStops: 0, budgetStops: 0,
               nodesByDepth: [], firstSurvivor: null};
function visit(graph, ears, spare = null) {
    if (stats.nodes >= nodeLimit) {
        stats.budgetStops++;
        return;
    }
    const depth = ears.length;
    stats.nodes++;
    stats.nodesByDepth[depth] = (stats.nodesByDepth[depth] || 0) + 1;
    let best, root;
    for (let u = 0; u < graph.length; ++u) {
        const minimum = u === 0 && flags.has("--first-leaf") ? 1 :
                        u === 0 || u === t || u === spare ? 2 : 3;
        if (graph[u].length >= minimum) continue;
        const choices = domain(graph, u, best ? best.length : Infinity);
        if (!best || choices.length < best.length) {
            best = choices;
            root = u;
        }
        if (!best.length) break;
    }
    if (flags.has("--one-spare") && spare === null && root > 0 && root !== t) {
        // The unidentified exceptional interior site might be this vertex.
        visit(graph, ears, root);
    }
    if (!best) {
        stats.saturated++;
        stats.firstSurvivor ??= {ears, graph, spare};
    } else if (!best.length) {
        stats.contradictions++;
    } else if (depth >= depthLimit) {
        stats.depthStops++;
    } else {
        for (const ear of best) visit(extend(graph, ...ear), [...ears, ear], spare);
    }
}
visit(spine, []);
console.log(JSON.stringify({longest: t, mode: [...flags][0] || "two-exact",
                            caps: caps.map(x => Number.isFinite(x) ? x : "unbounded"),
                            depthLimit, nodeLimit, ...stats}));
