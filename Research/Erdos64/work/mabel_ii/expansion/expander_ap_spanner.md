# Distinct exits even when the closing arms need no marks

2 January 2027 UTC. We use [the consecutive bare pieces](expander_ap_gallai.md) in the second case there. A light connection to a **different** label is charged at power saving, even if there is no adverse slot on it. For longer connections the count has an additional term inversely proportional to the signed price gap. The paths through other rails in the proof really have to avoid the tested rail. An ordinary spanner built without this requirement would not suffice.

## 1. Data and results

Use the rigid opening and arbitrary-path inputs in [the signed charge](radial_ap_path.md#1-arbitrary-simple-path). Write \(\eta>0\) for its protection margin. In \(T-e\) use disjoint simple paths, called rails, missing the marker ends, each with at most \(D/8\) edges **all bare**. Let A be the union of their sites, m its size, b the number of rails. Let Y be a set of logical sites off A, possibly including either marker end. At some different rail sites take one simple arm each to some site of Y, internally off \(A\cup Y\), the arms vertex-disjoint except at Y. For each individual rail their last labels are distinct. An arm is a logical path in \(T-e\) with true choices of its link realizations. Different arms or rails have private interiors also on lifting. Assume each such price is through \(D^{1-\nu}\) for fixed \(\nu>0\).

For sufficiently large n and some fixed \(\delta>0\), the number of arms satisfies
\[
                 \boxed{\quad
             O(m/g)+O((b+|Y|)D^{1-\delta}) .\quad}              \tag{1}
\]
The absolute coefficient of \(m/g\) can be taken to be 20 at the fixed \(g\ge 2000\) of the rising-sequence denial. The second constant and threshold may depend on the earlier hypotheses. On just the arms of price through \(g/2\), the first term can be omitted.

In particular, in §2 of [the packing result](expander_ap_gallai.md) we have \(m=qD^{1-o(1)}\), \(b+|Y|=q n^{o(1)}\). Even if the arms have no marked link, all rails with more than \(100/g\) of their own positions serving different labels in the list can together have only \(O((b+|Y|)D^{1-\delta})\) sites. Indeed apply (1) just to these rails, using m for their order and retaining Y. The fixed order thresholds do not depend on the selection of the rails.

## 2. A spanner avoiding the generating name

Here is a finite lemma used for both counts. On u sites take a list of bins, each consisting of a bounded set of at least two different sites. Each bin has a name. The bins with the same name have disjoint site sets, and there are at most D bins per name. Fix \(r\ge 10\sqrt D\), \(u\le n\) and \(d=\lceil 10\log_2(2n)\rceil\).

Consider bins successively. At each bin, test every pair of its sites. Require a path between them of length through d using the previously stored edges **of other names**, even after any at most r vertex losses off those two sites. If some test fails, store just one edge at such a failed pair and label it by this bin and its name. Otherwise leave the bin unrepresented. Parallel edges are allowed. Then the total number stored is \(O(ru)\). Each unrepresented bin enjoys its stated path property in the stored graph.

To see this, fix the witness set of at most r failed sites at each addition. Sample the u sites independently with probability \(p=1/(4r)\). Keep a stored edge if its ends are sampled, its witness has no sampled site and no earlier edge of its name has both ends sampled. Conditional on the ends, the probability of either obstruction is at most
\[
                         rp+Dp^2<1/2.
\]
Here the edges of this name are a matching. The kept graph has no cycle of length through \(d+1\), including a parallel pair. Indeed the last edge on the cycle would have had an eligible earlier path missing its witness, with no edge of its name.

A graph of this girth on \(v\le n\) vertices has at most \(2v\) edges. Otherwise pruning through degree two leaves minimum degree three. A breadth-first tree to depth \(\lfloor d/2\rfloor\) would contain more than n vertices since no two branches can meet. Thus the expected count kept is at most \(2up\). Each stored edge is kept with probability at least \(p^2/2\), proving the assertion.

## 3. Which price tests can coexist

We record the version of [the arbitrary simple path charge](radial_ap_path.md) needed here. On a single rail the number of mutually disjoint witness windows, each with
\[
                         2(S-S)\cap[1,g]\ne\varnothing,          \tag{2}
\]
is \(O(D^{1-\eta})\) if all replacement costs at each window are bounded by \(D^{1-\mu}\), for any fixed \(\mu>0\). S is the set of available section prices at the window. Require the windows and their entire supports disjoint from one another, and each option to miss the rest of the rail except at the prescribed two ends.

Indeed protect the ends of the rail and the two marker ends as in that proof. Keep a fixed positive fraction of designated edges on a true pole transit and discard all windows touched by its nonrail support, costing \(O(D^{1-\eta})\) of them. Also discard any meeting a marker end in their choices, at most two. On every untouched retained window the whole portion and all alternatives are available independently. One needs only \(k F(2,D)=n^{o(1)}\) of these at a time in [signed accumulation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route). The total price fits since the unchanged rail and the off-rail protection cost at most \(D/8+O(D^{1-\eta})\) and the additional price at all chosen windows is \(D^{1-\mu+o(1)}=o(D)\). This proves the version even if the sum of all witness prices would be too large. Here and throughout, (2) concerns a sum of two signed differences.

## 4. Supplying actual witnesses at a rail

Set \(0<\epsilon<\min(\eta,1)/10\), \(r=\lceil D^{1-2\epsilon}\rceil\). Use disjoint intervals of the rails, called bins. In each select either three starts of light arms (prices through \(g/2\)), or four starts at total rail span through \(g/2\). For the moment assume the selected last labels different throughout each rail. Restrict every bin to span through \(D^{1/2}\). This last restriction applies also to the light case with three arms.

Run §2 on their label sets with names given by the rail containing the bin, and \(u=|Y|\). For a stored edge, its actual representation goes backward on one specified arm from a label, along that bin to another selected start, and forward on the other arm to the other label. Every such route has length through \(D^{1/2}+2D^{1-\nu}\). Different stored edges have disjoint interiors since each bin stores at most one edge and the open arms are disjoint.

On one tested rail use only unstored bins. For the three light arms at \(i<j<k\), use spanner paths joining the labels of i,j and of j,k respectively, internally disjoint from one another and missing the third label. No edge represented on the tested rail may be used. This makes a true tripod whose middle leg is the arm of j. Take the individual changes \(u_{ij},u_{jk},u_{ik}\) of path length when using the corresponding tripod route instead of the interval between its tips. If p is the length of the middle leg,
\[
                            u_{ij}+u_{jk}-u_{ik}=2p .
\]
The left side uses three choices relative to the original, hence two signed differences after cancellation. It gives (2).

At four different labels with \(i<j<k<l\), join i to k and j to l in the same way, now with disjoint spanner paths. The pair of resulting proper ears admits both individual replacements and the one reversal following the first ear, then the rail backward from k to j, then the other ear. The first two **savings** less the saving of the reversal give \(2(k-j)\). Thus (2) again holds. In either case the whole window is from first to last selected start and every actual price is at most
\[
                     O\big(d(D^{1/2}+D^{1-\nu})\big)
                               \le D^{1-\mu}
\]
for some fixed \(\mu>0\). A representation through a stored bin of a different rail cannot hit the tested rail. A simple spanner path uses distinct edges, so its full representation is simple as well. Only the displayed tripod turn or the two different disjoint ears are used in any one option.

Construct witnesses successively on the tested rail. Discard bins with a last label already used. Forbid all labels already used in witnesses on this rail, all unneeded labels of the current bin, and all internal labels of the other spanner path in that bin when requesting its second path. A common end j in the tripod is retained for that request. Through \(O(D^{1-\eta})\) steps at most \(O((d+1)(1+D^{1-\eta}))=o(r)\) labels are forbidden. Thus each requested path exists. These choices avoid even the stored edges used in the earlier witnesses because their ends became forbidden. All resulting supports on this rail are disjoint. No simultaneous selection for tests on different rails is claimed.

By §3 the number of witnesses cannot exceed \(O(D^{1-\eta})\). Each label hit discards at most one other bin, since the labels were different throughout this rail. Therefore the number of unstored bins on the rail is \(O((d+1)(1+D^{1-\eta}))\). Including the stored bins and summing,
\[
                \#\mathrm{bins}
                 =O\big((b+|Y|)D^{1-2\epsilon}\big).             \tag{3}
\]

## 5. The counts and endpoint repetitions

For light arms take groups of three consecutive starts on each rail, dropping at most two per rail. At most \(m/D^{1/2}\) groups have span above \(D^{1/2}\), absorbed by the error in (3). This proves the light claim. For arbitrary arms at the stated prices split every rail into intervals of \(\lfloor g/2\rfloor\) sites, allowing a shorter last one. Take groups of four consecutive starts separately in each interval. The unused positions with assignments cost at most \(3(m/\lfloor g/2\rfloor+b)\). Equation (3) proves (1).

There is a useful additional version when arbitrary repetitions are allowed at Y. On each rail set aside those labels used at more than \(D^\epsilon\) starts. This costs at most \(D^{1-\epsilon}\) distinct labels per rail. For all **remaining** starts, (1) still holds, with \(\delta=\epsilon\). In the light bound the first term is still absent.

To verify this, at light arms group five starts, selecting three with the same label or three with different labels. A common label itself gives the center of the tripod, with no spanner paths needed. At arbitrary arms group ten starts within each interval of \(\lfloor g/2\rfloor\) sites, again using disjoint spans. The unused assigned positions cost at most \(9(m/\lfloor g/2\rfloor+b)\le20m/g+9b\). Select four with different labels or four with the same label. In the latter case write \(u_{ab}=c_a+c_b-(b-a)\) for the change using two arms to that label, with respective prices \(c_a,c_b\) at positions \(a<b\). We have
\[
                         u_{ij}+u_{kl}-u_{ik}-u_{jl}=2(k-j)
                              \qquad(i<j<k<l).
\]
Each of the four terms fits one genuine simple replacement, and the common original price cancels. These are four separate choices in one window. A route through the label twice is not used.

In either case drop the wide light groups first. Within each rail select bins greedily with pairwise disjoint sets of selected labels, losing at most a factor \(4D^\epsilon\) by their multiplicity. Apply (3) to the different-label bins of this selection. Apply §3 alone to its common-label bins. Together, after restoring the multiplicity factor, the groups cost \(O((b+|Y|)D^{1-\epsilon})\), as claimed.

[Finite controls](expander_ap_gallai_check.py) and [receipt](expander_ap_gallai_check.txt) cover tiny labelled packing and hitting problems, forbidden-name paths with vertex losses, and the integer tripod and crossing identities.
