# Removing the multiplicity of the original rail labels

2 January 2027 UTC. We strengthen [repeated joint discovery](radial_receiver_growth.md). No bound on the number of ordinary P contacts of an owner W will be needed. In a short transverse activation wave, all those contacts together cost a small fraction of the **actual wave**, by the three-contact price comparison. Selecting the nearest previously exposed joint also avoids spending the full current label count every time the search advances in distance.

## 1. A local transverse statement

Use the [angular setting](radial_active_return.md#1-result), with the clean four-price condition on P at scale \(B=D^{1-o(1)}\) and sufficiently large fixed \(g_0\). Let x be a clean station as there, at least B in P coordinates from all exceptions and the ends of I. Take \(A=D^\gamma\), fixed \(0<\gamma<1\). Let W be an actual component off P and y. Take a connected induced nonempty \(K\subseteq W\). Assume its exterior labels Y are connected outside K, and put
\[
        h=|Y-(V(P)\cup\{y\})|.
\]
Take a label \(a\ne y\), which is either x, or is off P and can be reached from x by a path off K and y of cost at most A meeting P just at x.

Write M for the maximum price between any two different Y labels with nonempty open part inside K. Suppose
\[
                n^c\le v\le \min(M/2,A),\qquad h=o(v)
\]
for fixed \(c>0\). Then there exists a proper passage through K from a to some other actual label, with a fixed bounded private unit change, both prices at most v. We require the true [activation-cut inputs](shared_anchor_cut.md#1-statement) at one unit and fixed band tolerance, including the ordinary [price mesh for the cut](shared_power_cut.md#4-the-graph-on-actual-labels). The private open network is wholly inside K and preserves every physical incidence at its open sites.

## 2. Uniform loss inside a wave

Use the cut \(\{a\},Y-\{a\}\). A maximum across this cut is at least \(M/2\), by extending an approach to the open part of a longest witness in one of its two directions. If a is not on that witness, approach its open part using K and take its longer continuation. The connected-exterior price mesh therefore supplies an actual transverse path L of price \(m\in[v/3,2v/3]\) by testing at \(v/2\). Use the [activation proof on this path](shared_anchor_cut.md#3-the-wave-with-the-original-stars), for a fixed tolerance \(1/8\). We show that its wave works with h replacing its transversal charge. No restriction on matching of the original P-label incidences is made.

In that proof project just the two **endpoint names** of L for the transverse test. Keep every incidence to its true label in Y for the waves. Let J be the position graph on L there at the indicated short budget, \(\mathcal M\) its active ends, Z the initial blocked open sites off L with the indicated sublinear cost. For any \(E\subseteq V(L)-\mathcal M\), use the sparse-loss procedure without any of the auxiliary blocks from §2 there. Start one group per site of Z, block their current union \(Z'\), and at each step use the remaining starts \(E'\subseteq E\). In the notation of that proof we need its threshold (4) with h replacing \(\kappa\) and no additional set Q.

For this threshold run the original edge growth on the actual incidences, stopping at L, Y and \(Z'\). Denote the current graph by F, and retain in F all tested open sites and true labels. The graph induced by its sites in K has at most
\[
                        c_F=1+|\partial_J E|+|E-E'|
\]
components. Indeed the initial L edges incident to \(E'\) have at most this many runs, and deleting the two possible label endpoints cannot split a run. Every added open site is reached from a start by a witness with no internal labels, as in [the first-hit construction](shared_anchor_local.md#2-the-localized-wave). Thus the labels themselves are never needed to join a newly added site to a run.

For each different P label reached by F choose one tested incidence on K and its foot there. Every such label t lies within \(3A\) positions of x on P. Indeed follow the original access from x to a, the initial part of L to the start and the witness up to t, at cost at most \(A+m+o(m)\) off y, and use geodesicity of P in the deletion. Initial labels themselves use the same reasoning directly along L. None of these walks is used as a price option.

Choose an arbitrarily large fixed integer l needed for the wave estimates below, then \(g_0>10(l+1)\). In a ball of radius \(2l\) in the tested ordinary graph \(F-Y\) there are feet of at most two different P labels. Otherwise attach their three incidences as leaves of a shortest path tree and prune to a tripod. Its three proper prices through K are at most \(4l+2\) and realize three P replacements on a single clean window of length B about x, since \(6A=o(B)\). The difference of two savings less the third saving can be chosen to equal twice the middle leg, a positive integer at most \(8l+4\). This contradicts the [four-price test](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale). In each component a maximal set of feet at mutual distance greater than \(2l\) now gives
\[
              |Y\cap P\cap V(F)|\le 2c_F+2|V(F)|/l .
\]
Indeed use the covering balls of radius \(2l\) and disjoint balls of radius l, charging a lone center separately.

Thus at most \(1+h+2c_F+2|V(F)|/l\) label sites require marking or exclusion from growth. Choose l sufficiently large to absorb the last fraction both at the [finite private test](finite_private.md#1-local-lemma) and at the missing-incidence growth step of the activation proof. More explicitly, take its small missing-star fraction \(\lambda\) sufficiently below the inverse private coefficient. Require \(2/l<\lambda/100\). If the threshold on \(|E'|\) holds at a sufficiently large coefficient then the remaining additive costs, including \(c_F,h,|Z'|\), are each below \(\lambda|V(F)|/100\) with any further fixed factor required by the wave calculation. Thus small missing-star fraction still gives the private alternative, and larger fraction still gives a fixed multiplicative growth. The cost of the rounds remains \(O(s\ln(2n))\), with fixed enlarged coefficient.

The resulting activated witness, if neither immediate nor an activated link from E, must still end in \(Z'\). Two sufficiently close starts at one group still give the prohibited activated band by joining inside that group, exactly as in [the sparse-loss step](shared_anchor_cut.md#3-the-wave-with-the-original-stars). This proves the position inequality (3) there with h. Its [screening and physical lift](shared_anchor_cut.md#4-screening-and-the-actual-lift) uses only that inequality and the original price, support and bisection tests. In particular the actual exterior is connected when a formal landing has to be joined to the old label for a bisection estimate. It gives one unit change on a true transverse path in the band of L. Its upper price is at most \(9m/8<v\), proving §1.

## 3. The number of accessible hanging pieces

Return to an x not counted in [the improved approach bound](radial_active_augmentation.md#1-statement), using the fixed size cutoff of §1. Let \(M_W\) be the largest price of a proper P-to-P passage through W, requiring two different contacts. Use j for the number of different joints in the return core \(C\cap W\) reached by an activated x-to-y approach through A whose open adjustment is in a hanging component at that joint, as in [the first discovery proof](radial_receiver_growth.md#1-result). Then
\[
              \boxed{\displaystyle
                      j+1\ \ge\ D^{-o(1)}\min(A,\sqrt{M_W}) .}   \tag{3}
\]
This bound has no P-label count. Here \(D^{-o(1)}\) means that any fixed small power loss suffices at large D. In particular, with \(M_W\ge D^{1-o(1)}\) and \(\gamma<1/2\), the count is \(D^{\gamma-o(1)}\) or larger. Each of these joints has an actual separate hanging component with a true unit adjustment by construction. Their prices need not have large maxima.

To prove (3), fix \(0<\lambda<\gamma/4\), put \(L_0=D^\lambda\), and suppose
\[
                       j+1 <D^{-2\lambda}\min(A,\sqrt{M_W}).
\]
Select exposed joints in a set Z. At \(b=|Z|\) maintain the following invariant on their distances from x measured inside \(W\cup\{x\}\): in increasing order, the ith distance is at most \(2iL_0\), for \(1\le i\le b\). Begin with Z empty.

At each step some component K of \(W-Z\) meeting C has a proper maximum above \(4(b+1)L_0\) between distinct exterior labels. Indeed split a longest ordinary W passage at all its Z visits. Its open sites are in C. At most \(b+1\) pieces result, including direct edges. Otherwise \(M_W\le4(b+1)^2L_0\), contradicting the assumption for all \(b\le j\). Each selected joint connects to y through its hanging part in at most s steps by the short incidence test. These hanging parts miss K since it meets C. Thus all K labels are connected outside K, through P, y and the hanging parts.

Write \(h=|Z\cap N_X(K)|\). If x sees K choose \(a=x\) and use the trivial prefix. Otherwise \(h\ge1\) and choose the **nearest** of these h sites as a. Its distance is at most \(2(b-h+1)L_0\). As in [the source rule](radial_receiver_growth.md#2-discovering-the-next-joint), a shortest such prefix misses K and all other K labels. Use §1 at
\[
                              v=(h+1)L_0 .
\]
This is polynomial and \(h=o(v)\). The full cost after prepending the prefix is at most \(2(b+1)L_0\), since \(2(b-h+1)+(h+1)\le2(b+1)\) for \(h\ge1\). With the trivial prefix this bound is immediate. The full cost plus s is still below A.

If the last label is on P the clean four-price test fails at x. If it is in Z, append its short y approach, giving a prohibited activation on C. Indeed a simple path in \(X-y\) between C sites never enters a branch with a sole C joint, and the short appendage misses the prefix and K. The remaining endpoint is y. Thus [the discovery step](radial_receiver_growth.md#2-discovering-the-next-joint) gives a new joint inside K, at distance at most \(2(b+1)L_0\). Insert it in Z. Sorting cannot increase any of the old order statistics and the largest distance meets the new bound. This proves the invariant. At \(b=j\) a further joint is impossible. All uses of §1 are uniform under the displayed assumptions by choosing a failing step in each graph of any contrary sequence.

## 4. Different starts of the same owner

In particular, take a list of clean uncounted starts farther than \(2A\) apart on P, each seeing an owner of ordinary maximum \(D^{1-o(1)}\), with \(\gamma<1/2\). Then the summed joint count is at least the list size times \(D^{\gamma-o(1)}\). A repeated joint would give a walk between two starts off y of cost at most \(2A\). This is impossible by geodesicity, even if all those starts see the very same W. After the bounded original losses of [the return argument](radial_active_return.md#4-where-the-other-activations-are-located), this many different full two-contact parts are obtained with their true price restrictions. In particular a linear number of such starts before the separation selection gives \(D^{1-o(1)}\) distinct joints. The conclusion does not force their prices to grow as a power of D.

[Finite controls](radial_angular_labels_check.py) and [receipt](radial_angular_labels_check.txt) cover core seeds with exterior tails, sorted joint-distance bounds and fan continuations with both price choices. The [tripod tests](radial_four_check.py) check the individual short-label identities.
