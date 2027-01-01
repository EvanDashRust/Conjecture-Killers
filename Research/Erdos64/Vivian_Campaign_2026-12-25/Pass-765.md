# Pass 765 — Seven-edge marked-start escape and the eight-edge residual

1 January 2027 UTC. **Open.** [Pass 762](Pass-762.md) gave a four-edge marked-start escape analytically. The exact local profile machinery of [Pass 763](Pass-763.md) and [Pass 764](Pass-764.md) extends it through seven edges under the natural additional six-edge marked-path exclusion used in the compact-contact problem. At length eight the local method finds explicit partial obstructions; those are retained and not counted as exclusions.

## 1. Theorem and adapted state

Let F be a simple dyadic-free graph with marks M, marks degree at least two, nonmarks degree at least three. No simple path of exactly two **or six** edges joins distinct marks. Let \(Q=(p_0,\ldots,p_d)\) be a shortest path from M, with \(p_0=s\in M\) and \(d\ge k\), \(k=5,6,7\). Then each off-Q component adjacent to s admits a simple k-edge path from s otherwise entirely in that component.

The proof is the complete DFS-profile induction of Pass 764 with the following orientation changes, listed explicitly to avoid treating a marked start as a full unmarked terminal.

* The only marked geodesic label is \(p_0\), and represented mark distances of the spine sites are exactly their indices \(i\), rather than \(q-i\). The first k sites after s suffice as labels: any site of an obstructed off-path DFS tree has depth at most k−1, hence can see Q only at index at most k.
* Any off-Q ancestor except those at depths two and six may itself be marked, subject to the real prohibition of two marks at spine distance two or six. Actual degree is two at marks, three at nonmarks. This enlarges the ancestor-mask rosters, and all such masks are checked against the actual bare spine before continuing.
* The exact graph tests retain the literal no-two/six-marked-path, no-dyadic, shortest-from-all-represented-marks levels, and no-k-edge-rooted-escape checks. All root contact sets are enumerated with the actual DFS parent, and all degree-sufficient combinations with the completed child roster. Duplicate compatible subtree handling is verified on physical two-copy supports. Extra edges between old labels may be omitted for these necessary tests.
* For the starting mark s a single off-Q neighbor together with \(p_1\) would already meet its degree requirement. Consequently the max-one-neighbor obstruction used in the last case of Pass 764 would **not** suffice here. The new positive cases really have no surviving root profile at all.

These are the same exact finite induction and completeness argument as Passes 763–764, with every actual off-path mark role recorded. Any actual component with no escape has DFS depth at most k−1, all exterior labels on its ancestor-plus-Q spine, and a profile at parent depth zero. No graph-order limit is assumed.

## 2. Complete results and the honest boundary

| Escape edges k | Root profiles | Compatible root families incl. empty | Maximum actual off-Q neighbors of s | Graph tests |
|---:|---:|---:|---:|---:|
|5|0|1|0|662|
|6|0|1|0|2,659|
|7|0|1|0|13,332|
|8|16|17|1|132,881|

All four runs completed without guard failure. The first three root rosters are empty and prove the theorem independently of the ambient order and degree. The fourth has sixteen genuine surviving local profile states and a maximum of one off-Q neighbor, enough for a **marked** root. Unlike the previous unmarked terminal case, this is only a partial obstruction, not a contradiction. Its maximal-family witness and actual marked state counts are archived. No claim that these local partial profiles extend to a global dyadic-free graph with all stars satisfied.

[Exact native JS source](check_pass_765.js), [receipt](check_pass_765.txt). Replay \`node check_pass_765.js\` or specify a subset of 5,6,7,8. This is an exact finite-depth local proof and explicit negative result at the next depth, not an ambient graph census or a Lean certificate.

## 3. Asymmetric two-ended escape

In a contact region with no proper price 2,4,8, the actual served marks have degree at least two and satisfy the required two/six marked-path restrictions. On a shortest route from a mark to a site x at distance \(d\ge9\), the new theorem supplies a seven-edge extension at the mark, and Pass 763 supplies a nine-edge extension at the full far endpoint (all vertices within eight steps of x are nonmarked). Both avoid the geodesic except their own endpoints.

As in Pass 762, if they meet, their first physical prefix intersection gives a genuine alternate route of at most sixteen edges between the endpoints. If \(d>16\) this contradicts geodesicity; at \(d=16\) equality makes a forbidden cycle of length 32. Thus for d≥16 they are disjoint and yield a real simple path of \(d+16\) edges. For smaller d a meeting gives an actual cycle with length between \(2d\) and \(d+16\), not an imaginary modular cycle. This extends the two-ended marked mechanism without assuming a marked endpoint is full. The next task is to exploit the overlapping branch or the remaining eight-edge marked-start profiles.

No new radius-six exclusion, universal expansion or full Erdős–Gyárfás proof is asserted. Native Dot compute only.
