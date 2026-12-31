# Pass 660 — Direct K3,5 channel exclusion and full-star pressure on a nested stack

31 December 2026 UTC. **New finite/structural restrictions in the qualified large-gap setting; no unrestricted ceiling.** Credit the private background research replay for the arbitrary-order K3,5 improvement to Pass 658. The independently authored DSU control below reproduces all its counts exactly. A separate new written ladder boundary argument gives a way to attack the remaining concentrated two-rail configuration. Mabel has also advanced the independent normalized-terminal-profile front, [e7460cd8](https://github.com/EvanDashRust/Conjecture-Killers/commit/e7460cd83ee03c01f2e902fa1c6f2010812a5507); the new finite floor concerns only the rounded-demand auxiliary minimum, not the unrestricted problem. Clarence and Eastern remain 83e9975 and 55ced8d.

## 1. Replace separated K3,25 by separated K3,5

Use Pass 658 §1 precisely: P is an actual simple s,t path with no strict positive saving below g, selected private proper ears have logical length <=r, all tips distinct and separated on P by >10r. Bins have diameter <=g/10. A selected even-tip set of q<=8 ears admits a genuine positive saving below g if the reduced tip graph (ears plus alternating retained inner gaps) is connected. All removed gaps stay within bins and their total is <=qg/10, while each exceeds 10r.

Suppose the simple channel graph has a separated K3,5 (three earlier and five later bins), with even just one available ear on each channel. Each earlier row has arbitrary column order of tips; the later columns each have arbitrary independent order of the three rows. No common-order hypothesis, no requirement to use more than one ear in a channel.

For n=3,4,5 later bins, enumerate all nonempty ear subsets having even tip counts at each bin and size <=8. There are respectively 15,63,195 such subsets. With tips numbered by base edge and endpoint, list only the selected tips in bin order, join the endpoints of each selected ear and join every retained inner gap. Both path ends have degree one and the others degree two; DSU connectedness is an exact test for a single end-to-end path, not merely for a cycle cover. The two extreme original P segments then complete s,t.

Use the following exact hereditary enumeration, first checking smallest witnesses. All (3!)^6 orders at n=3 are considered. For each surviving order extend to n+1 by inserting the new last column in every possible position of each earlier row and choosing its arbitrary three-row permutation. Any bad larger layout must restrict to a bad prefix layout, because a certificate using only earlier columns depends on just the relative order of the selected tips, unchanged by inserting unused tips and columns. Thus the prefix reduction misses no bad layout.

    columns   orders checked     4-ear     6-ear     8-ear     survivors
       3          46,656         46,011      512         0        133
       4          51,072         48,718    2,239        78         37
       5          27,750         26,648    1,062        40          0

The 27,750 last cases are exactly 37*5^3*6. Independently replayed from scratch using DSU instead of the background walk. Therefore **separated K3,5 is forbidden**, not only K3,25. Four columns alone leave 37 explicit survivor layouts for this certificate (not a host realization claim).

In the elementary cross-half count of Pass 658 §5 take (s,t)=(3,5) for all channels rather than (3,25). With padded bin count L=2^ceil(log2 J), the leading coefficient is reduced by (4/24)^(1/3)=6^(-1/3)≈0.5503. The J^(5/3) exponent and the six-ear heavy-channel separated K3,3 result are unchanged. The finite bank bound lambda>=k/E_(3,5)(J) is sharper, and the forbidden pattern is substantially easier to locate.

Two limitations preserve the distinction between the physical theorem and the certificate. The background control shows that arbitrary separated K2,t can evade *all* even selections: both earlier rows in increasing column order and every column in increasing row order. Every nonempty even selection uses both ears on an even number k>=2 of columns; following from the first tip with retained gaps reaches the last tip using just two of the 2k ears. Even grouping the two earlier rows together in one short source bin does not universally cure this. For the different order in which both rows are decreasing in column index and the columns have descending row order, the very first selected tip is in row zero of the last selected column and its mate is the very last selected tip. The end-to-end component uses one ear; every other selected ear is detached. This control works even if the parity test is only on the combined source bin and each target bin. Neither is a claim of a realizable dyadic-free host.

## 2. Quantitative full-star pressure for two genuine nested rails

Here is a new conditional structural result for the actual large-gap upper path of Mabel, and not an inference from the K3,5 table alone. Write P for its simple logical marker route with no positive saving <g. Take two nonoverlapping P sections A,B in that order, each contained in one of the short bins of diameter <=g/10. Assume they are far enough apart that the direct edges under discussion are proper P-ears (as they are for the same-channel bank of Passes 658–659). Orient A along P and B opposite P. Their coordinates are integers increasing on their respective oriented paths. Use the actual private physical slots and the width-rank theorem, which controls the total clipped maximum of nonbare slots by C0*w on any simple logical path. R has full degree at least three. Marker ends, when present, will be marked.

### A. Few active receiver marks, monotone bare contacts

For any two crossing logical edges with distinct tips, coordinates (i,j),(i',j') with i<i' and j>j', the two-edge reversal replaces the two outer P gaps by the two crossing edges and retains the reversed middle. Its saving is

    (i'-i)+(j-j')-2.

The removed gap total is <=g/5. Therefore any such inversion must have i'-i=j-j'=1; otherwise the saving is positive and <g. This holds for logical edges with arbitrary slot maximum, since it is a statement about missing *logical* savings on P.

Consider the bipartite graph of **nonbare** crossing slots between the rails. In any matching, order the left tips increasingly. Retain every other crossing. Their left coordinate differences are at least two, so their right coordinates must strictly increase in our opposite orientation. The retained matching admits a simple zigzag path traversing every retained crossing in order, along alternate rails. No physical reuse of a hub occurs because tips are distinct and the rail intervals progress monotonically. Each crossing charges at least one in the arbitrary-path width budget, hence a matching in the nonbare graph has size O(w). Choose a maximal matching; all nonbare crossings touch its endpoint set, of size O(w). (A maximum matching or the stronger König theorem is unnecessary.)

Mark this endpoint set, the endpoints of all nonbare rail edges, and the rail endpoints and marker ends. There are |S|=O(w+1) marked sites, since the actual P itself has O(w) nonbare edges. Every crossing with both tips unmarked is bare. Also for any inversion in these bare unmarked contacts the only logical exception is (1,1); then both intervening rail edges are bare (otherwise their endpoints were marked), and the two crossing edges and the two rail edges make a true physical square. Thus there is no such inversion. The entire unmarked crossing relation is monotone, with equality at a site allowed. Repeated receivers are not assumed distinct.

A further elementary observation: there is no proper logical chord between distinct nonconsecutive sites on the same rail, regardless of its price. It would replace a path portion of at most g/10 edges by one edge and save a strictly positive number less than g.

### B. A quarter of the rail must lack a bare unmarked crossing

List all unmarked cross edges in increasing lexicographic order. By monotonicity the pairs (i_j,j_j) are coordinatewise nondecreasing and distinct. For any two pairs whose coordinate increase sums to two, the two bare cross edges and the corresponding length-two total of rail arcs give an actual square. Those arcs really are bare: a rail arc of length one or two between unmarked endpoints has every edge incident to one of these endpoints, so cannot contain a nonbare edge. If the two cross edges share one endpoint, the other rail arc has length two and the simple square uses the shared endpoint exactly once. Therefore a consecutive step is either one unit in one coordinate or has a jump of at least two in a coordinate. Two consecutive unit steps are impossible because their outside pairs differ by total two.

For the list of k>=1 edges define sigma as the sum of its two extreme coordinate spans and

    h = sum over consecutive steps of
                [max(delta_i-1,0)+max(delta_j-1,0)].

This is exactly the number of rail sites strictly inside the two spans not represented by any of the cross edges (including any marked sites there). Let L be the number of jump steps and Q the number of unit steps. Then L<=h, Q<=L+1, and

    sigma <= Q+2L+h <= 4h+1.

If n=|A|+|B|, there are n−(sigma+2−h) sites not meeting an unmarked bare crossing, which is at least (n−3)/4 as sigma<=n−2. When k=0 or k=1 the same lower bound is immediate. Subtract at most |S| marked sites. All remaining uncovered sites except marked ends have two consecutive rail edges but, by full R stars, require an extra actual incidence. They have no rail chord and no cross edge to another unmarked site. The extra incidence must therefore go to a marked receiver on the two rails or to a site outside both rails.

This lower bound allows arbitrarily high degree in the original opening. It does not count a nonbare crossing as bare or assume the two-rail subgraph is itself full-star. The finite controls on monotone chains independently check the actual square exclusion and the site count.

## 3. Control the direct exits from deep inside a same-channel bank

Use the same-channel nested family of Pass 658/660 or Pass 659 with k>=6 short proper ears, open interiors mutually private, physical logical lengths <=r, all chosen tips separated by >10r, and r>=1. For this section take A and B to be the entire two original coarse bins (extending smaller rail sections if necessary). The same-channel bank has span >=g for every ear, so those bins are distinct, disjoint and far apart. Denote their tips on the oriented rails by x_1<...<x_k and y_1<...<y_k (both increase in the rail orientations of §2). Their actual P order on B is reversed. Use the **aligned inner rails** A0=[x_3,x_(k-2)], B0=[y_3,y_(k-2)], with both directions aligned. Their n sites satisfy n>=20r(k−5)+2. Keep the first two and last two rungs reserved outside these intervals. Apply §2 to A0,B0 to obtain S and uncovered sites. Discard uncovered sites within coordinate distance <=2r+2 of either end of their own inner rail (O(r) sites total), obtaining a set T with

    |T| >= (n−3)/4 − O(w+1) − O(r).                          (2)

Every T site has an extra neighbor in full R. It cannot lie on the same original A or B rail outside the aligned interval: this would be a forbidden same-rail chord except for the immediate rail continuation at endpoints, which were discarded. Nor can it have a direct crossing from deep inside one aligned interval to the original opposite rail outside the other aligned interval. In that case it interlaces the boundary rung at index 3 or k−2, as appropriate; the distinct source tips differ by >2r+2, the target difference is positive, inserted length <=1+r, and removed total <=g/5. The resulting two-ear genuine path would have a small positive saving. The old rung interior is private off P and the direct edge has no logical interior, so there is no overlap problem. Thus the required extra neighbor is either in S, **off P**, or on P in a third coarse bin outside the original pair.

Now fix one of the aligned rails and a third bin C. Consider direct edges from its T sites to C. **No two such contacts with distinct targets and source separation at least three are possible.** Indeed they are nested with each other; an interlacing would itself give a positive saving because the source gap is at least three and target gap at least one, inserted length two, deleted <=g/5. Depending on the relative order of the three bins, take the two reserved old A-B rungs at the wrong extreme for the reference ordering of the new channel (Pass 658 §2). Both new sources are strictly between the two reserved extreme groups. Thus the four chosen ears have BBGG at the common rail bin (where G denotes the channel required to precede B). At the other ends each channel is nested. In all three possible central bin positions this is precisely the connected four-ear certificate of Pass 658; the new explicit controls reproduce the three paths. Although the new tips need not all be >10r apart, the deleted gap between the two reserved old source tips exceeds 10r and the one between their old receiver tips also exceeds 10r; both are among the four deleted gaps because the central word is BBGG. The inserted cost is at most 2r+2. Every deleted gap stays inside a coarse bin and total is at most 4g/10. Consequently the saving is still strictly positive and <g. All tips of these four ears are distinct: the old pair is chosen outside the aligned core at both rails, the new edges have distinct source/target tips, and C differs from both old bins. Their physical logical interiors are private.

It follows that in any such fixed rail/C direct bank, all but at most three distinct source positions with contacts have their neighbors in C confined to one actual receiver. To see it choose the earliest source x having a contact to y in C. Every other source at distance at least three from x has no edge to a different y', by the last paragraph. Hence only x and at most its next two positions may be exceptional. We need only one extra contact at each T source; the polynomial claim is about **source sites**, not total incidences. Across the two rails and at most J bins, this is a pool of at most 2J actual receiver labels, plus at most 6J exceptional source sites.

Combining with (2), if n is sufficiently larger than w+r+J, then one of:
1. Omega(n) distinct sites of T have actual logical neighbors off P;
2. one actual receiver in S or the third-bin pool of O(w+J) labels has Omega(n/(w+J+1)) distinct rail neighbors.

Indeed choose one extra neighbor for each T site and count the off-P choices. If fewer than half of the choices are off-P, discard the O(J) exceptional source sites. The remaining choices are all in S or in the third-bin pool, giving the stated pigeonhole bound. The two alternatives may hold simultaneously. In the first case, for any integer threshold d>=1, either some off-P receiver sees at least d distinct chosen rail sites or at least Omega(n/d) chosen edges have pairwise distinct source and off-P endpoints (choose one edge per receiver). These are genuine one-edge contacts, not claimed to be completed exterior P-ears; finding their exits is the next step.

Thus the easy two-rail picture cannot carry the entire full-star degree burden. It must export a linear bank of incidences, or pay them through very concentrated actual receiver sites. This is stronger than merely saying it has many missing edges, since direct contacts into arbitrary third bins have been restricted to one label per bin up to a constant number of source exceptions.

## 4. Link back to the large-gap threshold

Pass 658 and §1 give a true same-channel nested bank of cardinality at least Omega(sqrt(g/r)/(1+m/g)^(5/3)) under the original large physical gap assumptions; Pass 659 adds the one-sided bank with repeated target labels. If the growing same-channel bank criterion

    G/max(V,(M^10 U^3)^(1/13)) -> infinity

holds (Mabel's notation; r=6U in the originating gap lemma), then k->infinity and m=O(M). Since U>=M^(1/2+eta) and J=O(M/G), here J=o(r), and w=O(r). Thus n>=20r(k−5)+2 is much larger than w+r+J, and the actual dichotomy in §3 applies to the interior nested stack. The improved K3,5 screen makes the channel concentration coefficient larger but does not on its own change the exponent of this threshold.

The question is no longer whether the deep narrow bundle can be treated as an isolated bare ladder; it cannot. We must rule out its crowded receiver option or translate the independent first contacts in its exterior into short genuine rerouting ears with appropriate distinct ends. Pass 659's intrinsic damage-group bound and multi-region activation budget are available once those contacts are put into real regions with controlled damage. No implication from a merely dense abstract quotient is being made here, and we have not proved that the actual maximum logical circumference M is bounded absolutely.

## 5. Independent verification and newest parallel work

The independent channel program enumerates all even selections to eight ears at each prefix and uses DSU on the literal tip graph. It reproduces exactly the background research's 46,656 / 51,072 / 27,750 counts. The separate ladder control checks 2,345 finite monotone-chain states on 2..5 sites per rail, 2,000 larger deterministic random chains (not a universal search), actual square exclusion in all retained cases, the boundary inequality, 3,000 adjacent-inversion matching thinnings and literal zigzag path simplicity, plus all three BBGG wedge positions. No repository scripts were executed; no claim of formal Lean verification. The proof of the ladder step uses only explicit arithmetic and physical simple cycles, not the numerical sample.

Mabel's normalized profiles result defines X=A-k for terminal physical path lengths A and k the number of odd-degree terminals. A sufficient addition test uses a nonpositive price, an interval [a,2a], or either of two fixed small price templates. Its computer-assisted census through 16 reports 23 tight 2-connected isomorphism classes and 1,678 pairs all passing, hence auxiliary minimum P>=18 if finite. The all-order profile statement is open; no independent replay of this full census here. This is another distinct front and does not change the preceding logical path comparison or the unrestricted vertex floor. 
