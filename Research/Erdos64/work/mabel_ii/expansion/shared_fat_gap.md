# A macroscopic cycle gap forces many long returns through different components

2 January 2027 UTC. This uses the [circular savings calculation](shared_circular_gap.md) on an arbitrary longest cycle. The new comparison takes two pairs of nested ears in alternating sectors. Retaining the correct four arcs gives **one** near-maximum cycle. This localizes a surviving sector to a bounded list of real labels. Even when all labels are on the longest cycle, an exact subpath in that sector violates power-arm service.

## 1. Statement

Let G be simple, 2-connected, dyadic-free of order \(n\le2N\) with z sites below degree three. Use the numerical one-defect test strictly below N. Let S be a longest simple cycle, of length \(m\to\infty\), with \(z=o(m)\). Suppose the integer interval of savings strictly between W and H is empty on simple cycles, where
\[
      0\le W\le m^{2/3},\qquad \epsilon m\le H\le m,
      \qquad B=1+W,\qquad L=B+\ln(2m)
\]
for a fixed \(\epsilon>0\). Thus no cycle has length strictly between \(m-H\) and \(m-W\). Under the site-deficit and local power-service inputs below,
\[
 \boxed{\quad
  \Omega_\epsilon(m/B)\ \text{different components of }G-V(S)
        \text{ each give a proper S-ear of price }
                         \Omega_\epsilon(m/L). \quad}           \tag{1}
\]
Consequently \(n\gtrsim_\epsilon m^2/(BL)\). With \(0<\delta\le1/4\) from [guarded disjoint paths](radial_uniform_all.md#1-statement-and-order-convention) and \(p=1/(1-\delta)>1\), we get
\[
        \boxed{\displaystyle n\gtrsim_\epsilon
             (m/B)(m/L)^p(1+Bz/m)^{1-p}.}                     \tag{2}
\]
Indeed drop both S ends of the ears to get disjoint paths in the 2-connected ambient graph, even if their S contacts were shared. Thus for \(k\asymp_\epsilon m/B\) of them,
\(km/L\ll n^{1-\delta}(k+z+1)^\delta\). No maximum degree or restriction on the number of incidences at one label is required.

In particular if the previous distinct cycle length is at most \((1-\epsilon)m\), at \(z=o(m)\), the order must be at least
\[
                         c_\epsilon m^{1+p}/\ln^p(2m).
\]
This exponent is strictly above two. Here use \(W=0\). In a host of smaller order by a vanishing factor the normalized gap to the preceding length therefore tends to zero. A near-linear bound on n in terms of m is not assumed. This does not bound n when m itself is small.

## 2. A window with only a fixed number of possible far ends

Argue on a contrary sequence to (1). Thus we can take integers \(r\to\infty,\ r=o(m/L)\), for which the components off S supplying a proper S-ear of price r or more number \(o(m/B)\). Indeed failure for all fixed lower constants permits a sequence with threshold \(\lfloor(m/L)/j\rfloor\) and count at most \(m/(Bj)\) as \(j\to\infty\). Pass to sufficiently large orders so the thresholds diverge. A component not in this list is called short. Every proper passage through a short component between distinct S contacts costs less than r. We allow the harmless upper estimate \(r+1\) below.

By [the circular bound §§2–4](shared_circular_gap.md#2-one-noncrossing-component-including-the-complementary-arc) all but \(O_\epsilon(W+z+1)=o(m)\) S positions are active. Each component has at most \(O_\epsilon(B)\) S contacts. Indeed cut S into a fixed number of intervals of span below H and at most \(m/2\). In each, every clean price between the extreme contacts is at least their span minus W, giving the [ordered forest count](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component). Thus contacts of the omitted long components cost \(o(m)\). A crossing is an ear or chord of true price at least H **below** the shorter S span.

Cut S into \(k=\lceil100/\epsilon\rceil\) disjoint consecutive bins of nearly equal order. Crossings have nonadjacent endpoint bins. A pair of bins is called rich if, even after excluding any two off-cycle components, one can choose two crossings using short components or chords between these bins, with distinct ends in each bin, disjoint open parts, and with the sum of the two within-bin separations greater than
\[
                               W+4(r+1).
\]
Require in this definition that the two crossings use different components whenever neither is a chord. If their ends appeared in the same order on both bins, the cycle using both ears and omitting the two within-bin gaps would save strictly more than W and less than H. It is the cycle reversing one intervening arc. Thus the two orders are opposite.

The rich bin pairs do not alternate around S. If two did, take one qualifying pair of ears for the first, then a pair for the second avoiding those components. The eight endpoints occur cyclically in the order
\[
                    a_1,a_2,c_1,c_2,b_2,b_1,d_2,d_1 ,
\]
where \(a_i b_i\) and \(c_i d_i\) denote the ears. Use the four ears and keep the four interbin arcs
\[
               [a_2,c_1],\ [c_2,b_2],\ [b_1,d_2],\ [d_1,a_1].
\]
Following the ears and arcs in order gives
\[
                    a_1,b_1,d_2,c_2,b_2,a_2,c_1,d_1,a_1 .
\]
This is one simple cycle. Its saving is the sum of the four within-bin gaps minus the four ear prices. This is greater than W by the selection, and less than H by the bin size, impossible.

Hence there is a bin I with no incident rich pair. If some rich pair exists, take a shortest such pair in cyclic bin distance. Any strictly intermediate bin on its shorter arc works. A rich neighbor there or at an end would shorten the distance, and a rich neighbor outside would alternate. If no rich pair exists take any bin.

For each other bin J exclude the at most two components witnessing failure of richness of \((I,J)\). Of the remaining short-component crossings or chords from I to J take one \(x\to y\) if any exists. Set aside the contacts of its component too, if present, and all starts in I within distance \(W+4(r+1)\) of x. Every remaining short crossing from I to J has to use y. Across the fixed number of bins this sets aside \(O_\epsilon(W+r+1)=o(m)\) sites. Let Q be the at most k recorded sites y, all on S outside I.

We have a set of all but \(o(m)\) good positions in I. They are active, see no omitted long component, and **every** crossing through their incident components or chords starting at that position ends in Q. If an off-cycle component meets a good site x, every one of its S contacts not in Q is within circular distance \(r+1+W\) of x. Indeed pick any simple passage from x to that contact through the component and use the gap test. The same conclusion holds for an incident chord.

## 3. Short chunks and removal of every positive local saving

Choose an integer J tending to infinity with
\[
                \ln(2m)=o(J),\qquad J(r+W+1)=o(m).
\]
This is possible since \((r+W+1)\ln(2m)=o(m)\). Split I into J disjoint consecutive chunks of nearly equal orders. Their lengths are comparable to \(\ell=m/(kJ)\). In each consider the good sites at distance more than \(r+W+2\) from its ends. Altogether we have excluded \(o(m)\) positions of I. Keep every incident off-cycle component at the considered sites and all its real incidences to S, and every incident chord. Each such component has all its contacts in this chunk or Q. Different chunks use private components and cannot share any of these chords. A component has at least one local contact. No edges between Q labels are kept. Keep the original rail edges in each chunk.

In every retained component with at least two local contacts use a shortest passage between the first and last of those contacts. Its saving against that rail interval is between zero and W because the entire chunk has length less than H. If the saving is zero, these are the only two local contacts. This follows from the ordered forest estimate at zero loss, or by attaching a third contact as a leaf to that shortest passage through the component. In this case every passage between them has their exact distance, by longestness. A chord between two chunk sites has positive saving.

Discard all components and local chords with a positive saving in this test. Their affected rail positions **in all chunks together** cost \(o(m)\). Here is the count. Each interval has length at most its saving plus \(r+1\). For any disjoint family of these closed intervals the total saving is at most W. Otherwise take the first partial list passing W. Its simultaneous substitutions would give one simple cycle with saving at most \(2W<H\). The open parts in those substitutions are private even across chunks, and they use no Q incidence. Greedily choose a longest interval and remove all touching intervals. Each selected interval of length s covers, after extension by s in both directions, every interval it removed. There are at most W selected intervals and the sum of their lengths is at most \(W(r+2)\). This costs \(O(W(r+2))=o(m)\) sites, including every lost local contact. At \(W=0\) there is no such discard.

Off Q, all remaining simple paths between the ends of a chunk have exactly the rail length. Indeed each portion between successive visits to the rail has price equal to the distance of those visits. The sum is at least the full rail displacement. A strictly larger sum would lengthen S, closing by the unchanged complement of the chunk. This argument allows many returns to the rail in any order.

## 4. Successful folds and degree losses

For each chunk fold all Q incidences to one fresh label. A duplicate or a new dyadic opens to a power path of at least two between **different actual** Q labels, since a return to the same label would be a forbidden cycle in G. These paths are disjoint off Q across chunks. Their prices are \(O(m^2)\): there are at most \(m+1\) portions between successive visits to the chunk rail or the Q ends, and each costs at most \(r+2\) by shortness. This bound still permits repeated visits to a component on one path. At one power at most \(\binom k2\) such paths exist by doubling at the same pair. Thus only \(O_\epsilon(\ln(2m))=o(J)\) folds can fail. A nonempty open component with internal edges of its own gives no problem if the folded label is unused.

At most \(O(1)\) other chunks have order at least N after folding, since their sites off the new label are disjoint and \(n\le2N\). In the successful strict-order chunks, ordinary low sites, not counting the folded label, total \(o(m)\). Indeed a good internal rail site outside the discarded positions keeps at least one further incidence and both rail edges. The order of each chunk was measured using actual sites. Each included off-rail vertex keeps all neighbors up to the relabeling, with no duplicate in a successful test. The original z low sites, the uncovered positions and the chunk ends together cost \(o(m)\). Hence one successful chunk of rail length \(a\asymp\ell\) has \(o(a)\) ordinary low sites, and \(r=o(a)\).

## 5. Power service in this single chunk

Remove the folded label from the test and take the through core between the rail ends. It has a 2-connected completion on adding the terminal edge, and by §3 **all** its simple terminal prices equal a. Every component outside the through core in the ordinary part hangs at one joint. Each hanging component must see the folded label unless it has an ordinary low site. Otherwise restoring its joint, pruning that joint if a leaf, violates the strict comparison. Charge one base per hanging part containing such a loss. Apart from \(o(a)\) exceptions every internal bivalent of the core now has a private full decoration to the folded label, either a direct incidence or a hanging part with no loss. Use one per needed site. Each such part has full internal stars counting its incidences to the two ends. If no label is present, the same reasoning leaves \(o(a)\) bivalents and the [finite site-deficit bound](../../astra63/site_deficit.md) already contradicts constant terminal price a.

With the label present use [damaged power service](../../astra63/damaged_gcd_service.md) or [the signed variant](shared_signed_service.md#1-a-local-replacement-for-congruence) at any sufficiently large integer g. The through menu is a singleton, so the signed gap hypothesis is automatic. The decorated test is simple, dyadic-free, and of order below N. On a terminal path of length a this gives power arms at at least \(0.9a\) positions, missing the path after their starts, with disjoint supports off the label except for a matching of possible conflicts.

Their price sum is \(\Omega(a^2)\) by [the power tail inequality](../../astra63/power_extras.md#tail-recursion). Indeed two different positions outside the exceptional matching can close their two arms with the path segment, so the prohibited power-sum condition holds. With at least \(0.9a\) entries and at most half as many exceptional pairs, the count parameter in that inequality is at least \(0.35a-O(1)\).

On the other hand the arms use the physical sites of the folded chunk. All have length at most \(r+2\) per portion between consecutive visits to the **original chunk rail**, their own starting point, or the label. To check the first portion of an arm starting off that rail, its start lies on a through-path excursion between two rail sites. Extend backwards along that excursion to its preceding rail site. The extension is disjoint from the arm except at the start, and this preceding site cannot be the first rail site reached by the arm since it lies on the service path. If the arm reaches the folded label first, restore its own actual final Q incidence. The resulting passage has different S ends and open part in one short component, bounding this first portion too. Every later portion likewise has different ends by simplicity, and an edge or a true proper passage suffices. There are at most \(2(a+1)\) visits to those rail sites over the whole list, by disjointness outside the exceptional pairs. Adding one further portion per arm bounds the sum by \(O(a(r+2))=o(a^2)\), impossible. This last comparison does not assume the path returned by power service is the original rail. Nor does it lift a cycle at the folded label. The obstruction is to existence of this successful strict-order folded test itself.

This proves (1). The all-scale path theorem enters only to deduce (2). The argument has no conclusion about a large integer gap far below the maximum when W is a positive fraction of m, and the order bound alone allows very large n.

[The exact variant](shared_fat_exact.md) removes the logarithmic loss. [Finite controls](shared_fat_check.py) and [receipt](shared_fat_check.txt) test 5,005 alternating four-ear routes, 3,845 rigid openings, 59,436 two-site tests, 797 nested paths by index sum and 85 temporary label restorations. They test the interfaces without assuming the fixtures pass the asymptotic or degree hypotheses.
