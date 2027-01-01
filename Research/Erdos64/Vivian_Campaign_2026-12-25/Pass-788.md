# Pass 788 — The singleton terminal sphere forces at least five further long sinks one layer earlier

1 January 2027 UTC. **Erdős #64 remains OPEN.** Pass 787 reduced the possible globally least cubic bipartite radius-six case to either multiple root-free terminal mergers or a singleton terminal sphere. This pass gives a new order-reducing penultimate-layer projection for the singleton case. It forces at least three jump-three mergers in layer four. Combining this with the complete local six-jump profiles and exact physical degree budgets then gives **at least five additional root-free pure-three sinks in layer five**. These are real mandatory jump-five sites outside the interval to the sole terminal, not speculative extra branches. The argument is conditional on the previously archived two-defect and small three-pole comparison screens, exactly as Pass 787.

## 1. Radial structure of a singleton terminal

Let G be a globally least full minimum-degree-three dyadic-free graph, conditionally cubic and bipartite, and let root o have eccentricity six. Assume \(S_6=\{v\}\). The three neighbors \(w_1,w_2,w_3\) of v are all at depth five. Each has exactly two actual inward neighbors, since its only possible outward neighbor is v and cubicity/bipartiteness require degree three. They all belong to the actual root-to-v geodesic interval. Every other site at depth five has no outward neighbor and is pure-three inward.

These other depth-five sites are root-free jump-five mergers: a mandatory jump must be three or a nonpower at least five by [Pass 784](Pass-784.md); a nonroot jump-three ancestor cannot have a pure-three merger; and at depth five the only remaining jump is five back to o. The sole terminal v is the root-free jump-six case by Pass 785, so its interval belongs to the complete local profiles of [Pass 786](Pass-786.md) with \(d_Z=3\) (each of the three W sites has two Z parents).

Every layer-four vertex has at least one inward parent and at most two. Indeed a layer-four merger must have jump three (h=2,4 forbidden; h≤4) with its nearest mandatory ancestor at depth one. Such a merger has exactly two inward neighbors by Pass 784 §2. Let m be the number of these actual layer-four mergers. Each has exactly one outward edge into layer five; all other layer-four sites have unique inward parent and exactly two outward neighbors. Applying Pass 784's short-interval multiplicity to the three root neighbors gives
\[
                               m\le6.                       \tag{1}
\]
Each exceptional edge counted here belongs to one actual merger, with no repeated degree charge.

The number \(a_5=|S_5|\) is at most 17: layer four has at most \(3\cdot2^3=24\) sites by degree-three branching, so there are at most 48 edges from it to layer five; the actual inward degree sum at layer five is \(3a_5-3\), because the three w sites have inward degree two and every other site inward degree three. This explicit at-most-17 bound is important for the small comparison below.

## 2. A penultimate-layer quotient and three independent possible repairs

Construct a graph K on the actual sphere five. For every unique-inward site z in sphere four, connect its two actual outward neighbors with one edge. This is a simple graph: a parallel pair would give a physical C4 through two distinct z sites, and a loop is impossible in the simple cubic host. Each edge has its own private actual length-two path through z. Consequently a dyadic cycle in K lifts to a real dyadic cycle of twice its length. K is dyadic-free. 
All its vertex degrees are exactly their actual inward degrees from sphere four minus the number of parent mergers (which have only one outward edge). Thus its total degree deficit from three is \(3+m\): baseline one at each of the three w sites, plus one for each of the m outward merger incidences.

The labels \(w_1,w_2,w_3\) form an independent set in K. A quotient edge between any pair would give C4 in G when combined with their actual common outward vertex v. We may add an edge between **any one pair** of w labels, using the actual length-two path through v that has not yet been used in K. As its interior v differs from all existing subdivision interiors at layer four, each of the three separate repaired graphs is simple and dyadic-free by exact lifting. We do not add two such edges simultaneously, because they would reuse v. Denote the repaired graph for pair i,j by \(K_{ij}\). Its total deficit from three is \(1+m\).

We show \(m\ge3\) using Mabel's archived [two-defect circumference≤40 screen](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/paid_extended.md) and the existing [connected three-pole census through order 25](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/reviewer/three_pole_networks.md). These computer-assisted comparison inputs were also used in Pass 787. The complete heavy two-defect enumeration has not been independently replayed here, so the following exclusion is explicitly conditional on those archived results. Our K graphs have at most 17 vertices, comfortably within both order/circumference screens.

## 3. Eliminate zero, one and two layer-four mergers

If \(m=0\) or 1, choose the repaired pair to include any w label receiving the extra missing incidence when one exists. Then all degrees are at least two, total deficit at most two, and a nonempty dyadic-free comparison of circumference≤17 contradicts the two-defect screen.

Now assume \(m=2\). Each extra missing incidence is attached to an actual vertex in sphere five. First handle the cases where their targets are not two distinct vertices outside the w triple:

* Both hit the same w: before repair it has degree zero; repair it to another w, making it a leaf and the other endpoint degree three. Remove the leaf. The neighbor and the remaining third w are bivalent, every other site cubic.
* Targets are two different w's: repair one of these to the previously untouched w. The other defective w is a leaf; its unique neighbor lies outside the w triple (their original independence) and was cubic. Remove the leaf, leaving minimum degree two and two bivalents.
* One target is a w and one an outside site z: repair the other two w labels, leaving the defective w a leaf. Its neighbor is outside the triple. If that neighbor is not z, deletion of the leaf leaves two bivalents. If it is z, z becomes a leaf; also delete z, leaving at most one bivalent at its surviving neighbor.
* Both hit the same outside site z: it is a leaf. Choose the repair to include its sole neighbor if that neighbor is a w (otherwise choose any pair). Delete z; its surviving neighbor was cubic after repair and the unpatched w is bivalent, giving two bivalents.

Every residual object in these cases is nonempty of minimum degree at least two and with at most two bivalents. Where two vertices were removed there were originally at least the three w labels and one other site; the degree calculation itself precludes a spurious surviving singleton or two-site graph of minimum degree two. Deleting leaves cannot introduce a forbidden cycle. All these cases contradict the screen.

It remains that two distinct outside sites \(z_1,z_2\) each receive one extra missing incidence. Each repaired \(K_{ij}\) then has exactly three bivalent vertices: \(z_1,z_2,w_k\), where k is the unpatched w. Each such graph must be connected, since otherwise some nonempty component of its minimum-degree-two graph has at most two bivalents, forbidden by the screen. The three-pole catalogue now restricts **each** repaired graph to the triangle, Seven A, Seven B or Fifteen. Its order is at most17.

Fix one such repair, say \(K_{12}\). The repaired edge joins two cubic sites, and deleting it recovers the independent triple \(w_1,w_2,w_3\), where \(w_3\) is one of its three bivalent ports. We must be able to replace that deleted cubic-cubic edge by an edge from either endpoint to \(w_3\) without producing a dyadic, because the other repairs have their own physical route through v.

Here is a literal finite test on the four already catalogued small graphs. For every edge between cubic vertices and every choice of a bivalent port w, delete the edge and require that the two endpoints and w form an independent triple. Then search the remaining graph for a physical simple path of length \(D-1\) from either end to w, \(D=4,8,16\). Any such path makes the corresponding alternative repair forbidden. The complete adjacency calculation in [check_pass_788.js](check_pass_788.js) gives:

| Existing three-pole | eligible cubic-edge/port choices | choices with a forbidden alternative | unresolved |
|---|---:|---:|---:|
| Triangle | 0 | 0 | 0 |
| Seven A | 3 | 3 | 0 |
| Seven B | 3 | 3 | 0 |
| Fifteen | 33 | 33 | 0 |
| Total | 39 | 39 | 0 |

All 39 actual path witnesses are printed in the [receipt](check_pass_788.txt). No whole-graph search is used. This contradicts the three simultaneous individually legal repairs. Thus
\[
                  \boxed{3\le m\le6.}                         \tag{2}
\]
This is a new restriction specifically for the singleton terminal case, obtained by true smaller projections with separately private real length-two paths.

## 4. Exact layer arithmetic and updated local-profile relaxation

Write \(e\) for the excess inward incidence count in layer three, measured above one per vertex:
\[
                 e=\sum_{x\in S_3}(\deg_{\mathrm{in}}x-1).
\]
Layer two has exactly six vertices (cubic root has three neighbors, those have two outward each, and C4 excludes common children). No layer-two merger is possible. The full inward/outward sums for bipartite cubic layers give the exact singleton layer sizes
\[
\begin{aligned}
       &(a_0,a_1,a_2,a_3,a_4,a_5,a_6)\\
       &\qquad=(1,3,6,12-e,\ 24-3e-m,\ 17-2e-m,\ 1),\\
       &\qquad n=64-6e-2m .                                   \tag{3}
\end{aligned}
\]
Indeed b_2=12, so a_3=12−e and b_3=3a_3−12; b_3=a_4+m because the only multiple-parent sites in layer four have two inward incidences. Finally b_4=3a_4−b_3=3a_5−3 by the terminal condition.

Every layer-three merger is root-free jump-three, so at most four such sites exist by Pass 784, and at most one has three inward parents (the triple-support case of that proof). Every layer-four merger is the nonroot short two-parent case, with the proven m range. We can therefore strengthen the explicit **relaxed** per-profile layer budget calculation of Pass 786 for a singleton terminal. Keep its full exact directed interval profile enumeration and the earlier conflict lower bounds on outside targets. In addition:
* require outside layers one and two to have unique inward parents;
* at layer three with t external incoming incidences and u exterior vertices, the extra incidence count is t−u. At least \(\max(\lceil(t-u)/2\rceil,t-u-1)\) exterior sites are mergers (only one possible pure-three merger); adding actual mergers already in the interval may not exceed four;
* at layer four require all incoming degrees at most two, and the exact full merger count \(m=(\text{interval merger count})+t-u\) in [3,6];
* at layer six require zero exterior sites, not merely zero outgoing edges.

These are necessary arithmetic conditions, not a claim that a surviving allocation is realizable. The interval/profile generator is identical to Pass 786; only the budget transitions have changed. All profiles with \(d_Z<3\) are correctly refused by the singleton terminal condition itself (a degree-two W inside the interval would need a second outward neighbor distinct from v). The six remaining branch-size rows, containing 1,500 labelled profiles altogether, give the following stronger relaxed lower bounds:

| U branches | doubly occupied X groups | \(d_Z\) | profiles | minimum relaxed total order |
|---:|---:|---:|---:|---:|
|2|1|3|6|44|
|2|2|3|144|44|
|3|0|3|6|44|
|3|1|3|84|44|
|3|2|3|264|42 (others 44)|
|3|3|3|996|52|

All six rows still have feasible relaxed budget allocations. The exact native dynamic program therefore proves
\[
                                n\ge42
\]
in this restricted singleton-terminal case, conditional on (2), not an unrestricted vertex floor. Insert it in the exact identity (3). Since m≥3, any e≥3 would imply \(n\le64-18-6=40\), contradiction. Thus \(e\le2\): at layer three there are at most two ordinary two-parent root-free mergers, or one pure-three root-free merger. If \(e=2\) then (3) and n≥42 force \(m\le5\); if \(e<2\), use the m≤6 cap. In all cases,
\[
    a_5\ge8,\qquad
    \boxed{\text{at least five further pure-three root-free jump-five
        sinks occur at depth five outside the terminal interval.}}       \tag{4}
\]
Indeed the three interval sites \(w_i\) are the only layer-five sites with outward edges to the sole terminal, and all the others are cubic with all three incidences inward, hence have mandatory jump five back to the actual root by Pass 784.

There is also a local overlap consequence: the six-jump profile table with \(d_Z=3\) has at most two layer-four mergers inside the interval (the central split count is zero, and the number of its Y vertices is at most eight with six Z sites; excess inward incidence at Z is therefore at most two). Since m≥3, at least one mandatory short merger at layer four lies **outside** the sole terminal's geodesic interval. Its unique outward incidence reaches one of the five or more root-free sinks of (4), not the terminal's three neighbors (otherwise it would be in the interval). This is an interaction between real short and long mandatory mergers that the previous local profile bank alone did not force.

## 5. Scope

[Exact replay](check_pass_788.js) and [receipt](check_pass_788.txt) reproduce all 28 bounded interval rows with the amended arithmetic budgets, the 39 literal alternate-repair forbidden paths, and the final (e,m) bound. The interval classification remains the fixed local grammar from Pass 786, not a whole-order enumeration. The proof of (2) uses the earlier computer-assisted comparison inputs stated above; those heavy searches have not been independently fully replayed here. No whole graph satisfying the derived budgets is claimed to exist.

This is a quantitative narrowing of the singleton-terminal branch left by Pass 787. It gives a concrete next objective: a radius-six cubic bipartite candidate with singleton terminal must simultaneously realize one pure-three jump-six geodesic interval, at least five root-free pure-three jump-five sinks in the preceding layer, at least three short mergers feeding that layer, and at most two excess incidences at layer three. We can now attack interactions of those merger intervals instead of extending an arbitrary vertex census. General radial expansion, the unrestricted numerical radius floor and Erdős #64 remain open. Native Dot compute only.
