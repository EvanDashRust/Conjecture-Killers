# A small transversal for marked returns at the original price scale

2 January 2027 UTC. The rails in [the bare-core argument](puncture_rigid.md#6-choose-the-path-count-at-the-same-time-as-the-two-lengths) can have length \(D^{1-o(1)}\) even **after** the actual deletion, and one can account for marked returns of unbounded length. We use a packing-covering theorem for group-labelled paths once. The group does not encode lengths.

## 1. Finite calculation

Let T be a finite simple graph with some marked edges. Let \(h\ge2\) and \(\ell\ge1\) be integers. Suppose
\[
 \text{every simple path with at most }2h\ell\text{ edges
 has fewer than }h\text{ marked edges}.                         \tag{1}
\]
Choose a maximum-cardinality family of q pairwise vertex-disjoint paths of exactly \(\ell\) edges and put A equal to the union of their vertex sets. Take \(q\ge1\). Then **all** simple paths between distinct A sites that use at least one marked edge, regardless of length, are hit by a set of at most \(8qh^3\) sites. A hit at a terminal is allowed.

First take any vertex-disjoint family of such paths. Trim each to a single marked portion between successive A visits, so their interiors now miss all the rails. A trimmed member of length exceeding \(\ell\) contains a path of exactly \(\ell\) edges. Thus there are at most q such long members by the original maximum. This uses the maximum against an entirely new packing in T. Mere inclusion-maximality of the original rails would not give this count.

Use the [two-order argument](puncture_rigid.md#4-every-short-marked-return) for the other members. Here are the counts with explicit slack.

* Within one rail there are fewer than h disjoint closed tip spans. Otherwise insert the corresponding h members in that rail, costing at most \((h+1)\ell\) edges and keeping h marks. Thus fewer than h sites hit all spans by greedy interval stabbing, taking a smallest right endpoint first. At each site at most one member has a tip there. Among the spans strictly containing it, \(h^2\) members would provide h increasing left tips with right tips either increasing or decreasing. This follows by assigning the two strict monotone subsequence ranks. Traverse these h members alternately, joining successive right tips after each odd member and successive left tips after each even one. The connecting segments are disjoint by the two orders and the opposite sides. We get one simple path through h marks, using at most \((h+1)\ell\) edges. Hence at most \(qh^3\) short members have both tips on one rail.
* Between any given two different rails there are fewer than \(h^2\) members, by the same alternating path now using disjoint segments on the two rails. Their simple incidence graph on q names has fewer than hq edges. Otherwise pruning vertices of degree below h leaves a nonempty subgraph of minimum degree at least h. It has a path of h edges by the longest path argument. Use one member per step and join successive tips along each visited interior rail. The names are different and the member interiors miss all rails. This path has at most \((2h-1)\ell\) edges, another contradiction. Thus fewer than \(qh^3\) short members run across rails.

The packing number is at most \(q+2qh^3\). Each forbidden path assembled here is **one** simple path. A trimmed member reduced to one rail edge causes no problem, since both its tips are then on that one edge.

Orient T arbitrarily. In a vector space over \(\mathbb F_2\) with a basis indexed by the marked edges, assign the corresponding basis vector to each marked edge and zero to every other edge. A simple path has nonzero sum exactly when it uses a mark. In particular two marks cannot cancel. [Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour, *Packing non-zero A-paths in group-labelled graphs*, Theorem 1.1](https://web.math.princeton.edu/~mchudnov/Apaths.pdf#page=2) gives a vertex transversal of size at most twice this packing number, by using the theorem one above the maximum. This is within the claimed bound. The treatment also works with the convention that an A-path must miss A internally, by trimming as before.

## 2. Long consecutive bare pieces

Use either of the following actual rigid occurrences with strict order comparisons.

* The [short-deletion occurrence](puncture_rigid.md#1-statement), with the stated extraction and numerical inputs. Take its extraction accuracy tending to zero sufficiently slowly to retain circumference at least \(D^{1-o(1)}\).
* The [second output for the rising-sequence denial](radial_ap_rigid.md#1-ordinary-input-and-the-two-possible-outputs) with the same circumference guarantee. This does not require subpower distances after subpower deletions.

In either case \(D\ge n^a\) for fixed \(a>0\) up to changing a by a fixed factor. T denotes the simple 3-connected skeleton, e its marker, and the marks are the nonbare links other than e. The arbitrary-ends path conclusion there says that every path of at most \(J/2\) edges carries fewer than \(h=6k\) marks, with \(k=n^{o(1)}\) and \(J=D^{1-o(1)}\). Use
\[
        \ell=\min\{\lfloor J/(20h)\rfloor,\ p(T)-1\},
                 \qquad p(T)=\text{circumference of T}.
\]
Then \(\ell=D^{1-o(1)}\) and (1) holds.

Use §1 and add both marker ends to the deletion Y. With \(m=q(\ell+1)\) we have
\[
              |Y|\le 8qh^3+2=q n^{o(1)},\qquad
               |A-Y|\ge m-|Y|=(1-o(1))m .                      \tag{2}
\]
No surviving path between different sites of \(A-Y\) in \(T-Y\) has a marked edge. Take the induced return core C on \(A-Y\) as in [the genuine bare part](puncture_rigid.md#7-the-genuine-bare-part). In particular C contains the surviving rail portions, all its edges are real bare links and every component off C meeting C in this deletion has exactly one joint. No link is supplied by the omitted marker. A direct marked chord between two core sites would also lie on a simple path between surviving terminals by the return-core property.

The surviving consecutive pieces number at most \(q+|Y|=q n^{o(1)}\), counting singletons. At each fixed \(\rho>0\) those with fewer than \(D^{1-\rho}\) sites account for \(o(m)\) sites. Equivalently one can retain pieces of individual lengths \(D^{1-o(1)}\) on \((1-o(1))m\) sites. There is no simultaneous claim here about their intrinsic diameter after the entire deletion, which could be large if q is large. If \(|Y|\le D^{1-\eta}\) in the second case, [the polynomial loss test](expander_ap_losses.md#1-result-and-earlier-inputs) does bound each connected core piece's diameter by \(D^{1-\delta(\eta)}\). Every simple path between core sites in \(T-Y\) stays in C.

## 3. Genuine adverse exits with one label per choice

Apply [the adverse-slot calculation](puncture_prices.md#2-every-large-region-without-the-selected-kind-of-exit-expands) with the appropriate strict order and embedded loss assumptions. We describe its basic version, taking any nonbare link as adverse. The fixed stronger acceptance tests there are also allowed on their extra hypotheses. They all require every adverse link to be marked.

At each site u of C, an exit object may be a link to Y or an entire component W off C in \(T-Y\) attached at u with its incidences there and at Y. The latter object restores all open stars in its physical interior. Successful individual folds have exactly two logical slots to Y at two different labels y,z and one real terminal incidence each there. Indeed 3-connectivity needs at least two different Y contacts, and strict comparison on the successful fold gives at most two actual incidences. The [failed-fold count](puncture_rigid.md#7-the-genuine-bare-part) discards at most \(O(|Y|\ln(2n))=o(m)\) different u with any failure, by choosing one failure per u. These arguments concern the original physical openings and still work in the second case inside the strict ordinary block.

For the set of u remaining with some adverse exit object, [the embedded loss and flow](puncture_prices.md#3-linear-packing-of-short-entrances) give \(\Omega(m)\) disjoint approaches in C of cost \(O(\ln(2n))\) from different surviving rail sites to different such u. Indeed the only size error in the cut inequality there is \(O(1+|Y|\ln(2n))\) besides the tested boundary. The entrances can be trimmed at the last surviving rail site. Each can continue through one adverse link f in its assigned exit object to a fixed actual label, with all prices of f available. The following are upper bounds for the rest of this arm, exclusive of f.

* In the short-deletion regime this costs \(n^{o(1)}\) by [the three actual contacts](puncture_prices.md#4-an-arbitrary-specified-adverse-link-can-be-placed-cheaply).
* In the second regime the bound is \(D^{1-\xi}\) for some fixed \(\xi>0\). A direct link has no additional cost beyond the approach. In a component W the only boundary names are u,y,z, so W is a component of \(T-\{u,y,z\}\). For an internal edge f take its two ends a,b. As in the preceding argument there are disjoint paths from \(\{a,b\}\) to u and one of y,z within the object. In detail combine y,z at a sink. Deleting either sink or u still leaves access to the other by connectedness. Each component after a single W deletion sees u or the sink, by 3-connectivity in T. Thus Menger applies and the selected last incidence specifies, say, y. Now apply [the fixed rank-two price bound](expander_ap_losses.md#1-result-and-earlier-inputs) in T suppressing e and deleting z. **Every** solution to this demand must stay in W up to the last steps. The only remaining boundary names u,y are both targets, with ends included in disjointness. Neither path can use f. Join through f and restore the true incidence at y. For f incident with u or a last label use a rank-one connection inside W from its inner end to the desired other incidence, suppressing e and deleting u,y,z. The portions in W use true minima and the added contact costs are subpower. Decrease \(\xi\) to absorb constants. Only boundedly many deletions are needed here.

In both cases the supports are private off the labels, miss all surviving rails except at the starts, and allow actual unit alternatives on f. Their logical routes are fixed and, at minimum prices, each has length less than \(\ell\) for large n. Individual choices on distinct arms do not require disjointness of their terminal labels.

## 4. Concentration along a consecutive rail

For this list, or any analogous collection with disjoint open parts and different starts on the surviving rails, form the **simple** incidence graph between their piece names and Y by actual labels. Require each logical arm of the collection to have a marked link, to cost at most \(\ell\) edges, and to miss all other Y and all surviving rail sites after its start up to its label. The incidence graph has fewer than \(h(q+2|Y|)\) edges. Otherwise it would have a simple h-edge path. Follow one chosen arm at each step and use one interval at each internal piece. There is no repetition of labels or pieces, and the resulting simple path in T has length at most \(2h\ell\) with at least h marks, contrary to (1).

Consequently all but \(o(m)\) original sites are on pieces of length \(D^{1-o(1)}\) that each see only \(n^{o(1)}\) **different labels in the list**. For example, discard pieces shorter than \(\ell/(h^4\ln(2n))\) and pieces with more than \(h^6\ln(2n)\) different labels. Their total length is \(o(m)\) by (2) and this edge count. The \(\Omega(m)\) selected starts therefore include at least a fixed positive density on one such piece. In fact pieces with this density account for \(\Omega(m)\) sites by using half the mean density threshold. On one of these pieces some **one actual label** has \(D^{1-o(1)}\) starts. The intervening rail and two arms of that label give a simple physical cycle with independent full slot options. This claims no simultaneous use of three arms at one label.

[Finite controls](expander_ap_gallai_check.py) and [receipt](expander_ap_gallai_check.txt) cover tiny labelled packing and hitting problems, forbidden-name paths with vertex losses, and the integer tripod and crossing identities.
