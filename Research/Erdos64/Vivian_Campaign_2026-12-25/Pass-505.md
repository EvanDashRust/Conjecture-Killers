# Pass 505 — All small crossing bands collapse, and the four-band range at 4g is closed

30 December 2026 UTC. Follow [Pass 504](Pass-504.md). We prove a local normal-form theorem for an arbitrary internal band whose complete cross-foot price maxima are at most 3h, with no assumed equality of terminal lead prices or prescribed foot phases. This strictly enlarges the scope of the earlier odd-price census. We then apply the result to the next phase-zero no-arm price range P=4g: every four-band root is excluded, and both possible three-band end configurations are sharply classified. Higher-price roots are not closed in general.

## 1. The genuine local band

Write h=g/2 for a pure-power modulus g>=4. Work in a genuine connected band interior J of a simple 3-connected local capped skeleton, with two distinct left feet X and two distinct right feet Y (the sets may overlap). Every internal link has private physical expansion and complete true prices positive multiples of h. The two-phase law on internal anchors makes the normalized parity of a true path its endpoint phase difference.

Assume that for every x in X and y in Y, the maximum real simple internal passage price is at most 3h. A coincident pair can use the zero passage. There is no condition about a common parity for different foot pairs. No arbitrary price is assigned to an actual contracted outside shore.

**Small-band theorem.** Necessarily X=Y, and J consists of exactly those same two anchors connected by one actual internal link.

The link itself need not have a constant menu: its normalized allowed prices could be one and three if its two phases differ. In the same-phase case it has exactly price two. The theorem is a classification of the actual interior skeleton and its price cap, not a bound on physical decoration order.

## 2. Completeness of the nonidentical-foot census

If the two foot sets coincide, removing both shared anchors from the capped local graph separates any further interior anchor from the surviving outside terminals. By 3-connectivity there are no such anchors. Connectedness and simplicity of J give its one link. We prove the other cases impossible.

Every local internal edge occurs on an actual terminal route between some X and Y (the 2-connected capped graph has a common cycle through the given edge and the marker, whose remainder goes through the band). Every internal vertex likewise lies on a cross-foot route. Choose an arbitrary true representative for every link, then normalize by h. Every representative price is a positive integer at most three, and every edge with a nonfoot endpoint has price at most two, since its cross-foot route uses at least one other positive internal link. Thus, once phases are assigned, nonfoot incident representatives are uniquely one for opposite phases or two for equal phases. A direct foot edge can be absent, one or three across phases, or two within the same phase.

Every nonfoot vertex lies on a cross route of at most three logical links, hence is adjacent to some foot. Let S be a connected component of J minus its distinct feet. It has at least three distinct foot neighbors; otherwise deleting those at most two neighbors from the capped graph isolates S from the outside terminals. The no-extra-incidence argument uses the genuine topology of the band, with contracted terminals only for connectivity.

### Four distinct feet

Let U,V in S be the vertices seeing an X or Y foot. They cover S and are both nonempty. For distinct u in U,v in V, any true simple path inside S between them extends by real foot incidences to a cross-foot path of price at most three. Hence it consists of a single internal link of price one. Its skeleton edge is a bridge, since an alternate simple u-v path uses at least two internal links and would make the cross path too long.

As in the component proof of Pass 501, if U intersect V contains at least two vertices, any third site would make a triangle of these bridges. If the intersection is a singleton, all other sites attach to it via a bridge, and the presence of both pure types would make a triangle. If U,V are disjoint and both have size at least two, the forced cross links create a four-cycle of bridges. The only potentially larger component is therefore a star whose leaves are all of one pure type, and its center of the opposite type (possibly mixed).

Each such pure leaf needs two foot incidences by the root minimum degree three, hence sees BOTH feet of its own side. Two such leaves are impossible even if their edge prices are unequal: use the first leaf to pass from one side foot to the other, and then the second leaf, center and an opposite-side foot. This is a simple cross-foot path of at least five real links. Thus every nonfoot component has at most two vertices.

Moreover if two distinct components both touch both X-feet (and some Y-foot), concatenate an X-X passage through one component with an X-Y passage through the other. Both passages have at least two internal links and are physically independent, contradicting the cross cap three. The same holds for Y. Every component sees at least three of the four feet and therefore contains a complete side pair. There can be at most two nonfoot components altogether.

### One shared foot

Let X={z,x}, Y={z,y}, with three distinct feet. Every nonfoot component must touch all three. In an individual component use only the exclusive x and y contacts for the bridge argument: for any distinct contact pair to x and y, every real path between them inside S is one internal edge of price one. These edges are bridges. The union of all such paths is a connected tree K containing all the exclusive x/y contacts (zero paths at common contacts are allowed). Any additional component of S off K would attach to at most one vertex of K, because its edges are bridges. It would have no x/y contact; deleting that attachment and the shared foot z separates it in the capped skeleton, impossible. Thus K=S. In particular each vertex is an exclusive contact of one or both types (all such cross paths are one link).

The same bridge logic makes S either a singleton, a pair, or a star with pure leaves with respect to the two exclusive contact types. Such a leaf must see both its exclusive foot and z to attain logical degree three. Two pure leaves on the same side would give a real path from that exclusive foot via the first leaf to z and via the second leaf and center to the opposite exclusive foot, of at least five links. Thus S has at most two vertices here too. Two distinct such components would give a simple x-to-z passage through one and z-to-y through the other, of at least four internal links. Therefore at most ONE nonfoot component can occur when there is one shared foot.

### Complete finite census with arbitrary phases

The two preceding arguments give an actual finite reduction, not an order cutoff imposed on the original expanded supports. The [standalone control](Pass-505-controls.js) enumerates both nonidentical-foot configurations: four distinct feet or three with one shared. Enumerate all foot phase assignments up to simultaneous flipping of every phase. A singleton component must see at least three distinct feet. For a paired component each site has at least two distinct foot neighbors, the union has at least three, and the pair has its one real edge. Assign each component vertex its phase and arbitrary allowed port mask, which fixes all its incident representative prices (one across phase, two within phase). Pair types are canonical up to renaming the two vertices.

For disjoint feet take at most two components, never two that see the same complete side. For one shared foot take at most one component. There is no need for a dyadic resource test to bound this count; the preceding real path argument proves it. Independently take each possible direct foot link absent or with allowed price one/three across phases or two within phase.

Use the two local outside terminals with **symbolic zero-price leads solely in the cross-path test**. The resulting simple terminal path through the selected partial interior must have price <=3. A simple weighted cycle in the genuine interior of price equal to a power of two is forbidden, but cycles through either symbolic terminal are NOT tested, and the parent marker is NOT an actual edge. During insertion check all newly formed genuine internal cycles by traversing prior simple paths between the new link's ends, and all current cross paths. These monotone rejections eliminate no admissible completion. Finally check actual local capped skeleton minimum degree three and 3-connectivity, using the marker only topologically.

The receipt is exact:

* four distinct feet: 372 path/cycle surviving graphs, all 372 fail capped minimum degree three;
* one shared foot: 35 path/cycle surviving graphs, all 35 fail capped minimum degree three.

No graph survives either configuration, independent of its foot phases. These are necessary-condition tests on one arbitrary simultaneous selection of genuine internal representatives; any actual band satisfying the cross cap would produce such a graph. This proves the small-band theorem without relying on any cycle at a contracted terminal's fictitious price.

A useful special case also follows directly without enumeration: at cross cap 2h, distinct endpoints have at most two links of fixed parity. Two distinct simple projected paths of price two make a real dyadic, while price-one paths are unique. Thus every path between distinct cross feet is unique in the skeleton, every edge of J is on such a path (by the marker common-cycle argument), and every such edge is a bridge. J is a tree. Its leaves require both outside incidences, so both feet sets coincide on its two leaves and there can be no intermediate degree-two vertex. This gives the same two-anchor normal form and its internal rung is exact of price h or 2h. The price-three census above extends this direct bridge argument.

## 3. Both-thin ends and the baseline route

We now apply the theorem to the next actual no-proper-arm root price P=4g, h=g/2. All previous hypotheses remain: phase zero, pure-power modulus g, true W terminal paths multiples of g, root R and literal equal terminal-lead prices A and B in {1,2} at the two ends. A thin end is precisely the normal form from Pass 502: its root band has coincident two foot sets and a single internal link with constant actual price (2h=g). To avoid artificial shortening, always use the actual terminal lead to the chosen seam foot. Such a route has zero internal price at the thin end; independently we may enter by the other terminal lead and traverse its real g-link, adding exactly g, since both leads have equal prices. Both paths are genuine and meet the rest of the route only at the chosen seam.

If both ends are thin, define a baseline terminal route to mean a true route with zero internal passage at each end. Its price R is positive, a multiple of g, and since both end turns can independently add g,

    R <= P-2g = 2g.

Thus its possible prices are exactly a subset of {g,2g}. Two disjoint baseline tracks exist: two disjoint terminal routes in the open R skeleton use both seam incidences at each end, and in a thin end we can replace their end passages by the two respective direct literal leads to the chosen distinct seam feet. This leaves the two middle paths unchanged, so both zero-end routes are physically disjoint. They must use one price g and one price 2g (equal powers would close a dyadic), with total exactly 3g=6h. Varying any one used genuine seam passage with the other route fixed shows its true menu is exact, since the disjoint pair total always equals 3g. Both links at every seam are so covered. This is an exact-seam inference at P=4g WITH BOTH ends thin, not a claim about disjoint unrestricted P=4g terminal paths.

For such baseline routes every combination of seam choices is allowed, since each middle band is connected. The external bill A+B+sum selected seam prices is positive and a multiple of h, thus at least h. Middle cross-foot paths have price at least h when their feet are distinct, or zero when the feet coincide.

## 4. Four-band no-arm roots at P=4g are impossible

By the P501 bounds, any q>=5 no-arm root needs P>=5g. At q=4, Pass 502's end bills show both end bands must be thin at P=4g: one thin and one nonthin requires P>=g ceil((q+5)/2)=5g, and both nonthin requires P>=5g as well.

There are now exactly two middle bands. Fix a pair of entry/exit feet and any actual path in one of those middle bands. It can coexist with a genuine distinct-foot turn in the other middle band: fix the seam choice shared with the other band, then choose its other seam's foot different from the occupied one. All required end leads are compatible because both ends are thin. If the first middle path had price >=3h, the other turn costs >=h and the external bill >=h; this would make a baseline of price >=5h>2g=4h. Consequently each of the two middle bands has complete cross-foot maximum <=2h.

By the small-band theorem and its direct price-two case, both middle bands have the identical-two-feet normal form and exact positive rungs of price h or 2h. Now all four bands have coincident incoming/outgoing foot sets. The two zero-turn rails across the whole skeleton form a disjoint baseline pair, of total external price 6h. For the two complementary ALL-TURN baseline routes (turn at both interior rungs) the selected seam choices are still complementary: start at either foot, turn in each middle band, and the other start gives the opposite choice at every seam because all transition maps are bijections. Their external bills therefore still sum to 6h, with the exact seam prices already proved. Each of these two all-turn routes additionally pays at least 2h in the two middle rungs. Each is a real baseline route of price <=4h, so its external bill must be at most 2h. Their combined external bill would be at most 4h, contradiction.

We emphasize that the two all-turn routes need NOT be disjoint and are not combined into a cycle. Each is an independently valid simple route, and we only add their separate price upper bounds on complementary actual choices.

Thus q=4 is eliminated at P=4g; all multiband roots at that P must have q=2 or 3.

## 5. Three-band root at P=4g: two sharply restricted alternatives

By Pass 502 both ends cannot be nonthin at q=3 and P=4g (the corresponding price lower bound is 5g). We treat the two remaining types.

### Both ends thin

A baseline price is at most 4h. With a single middle band and external bill >=h, every true cross-foot path in that middle band costs <=3h. By the small-band theorem it consists of two coincident feet joined by one internal rung. Let r be any actual positive traversal price of that rung. The two complementary zero-turn rails give the disjoint baseline pair, of external prices 2h and 4h, hence total 6h and exact seams. The two complementary middle-turn routes each add r to their external price; their external sum is again 6h and their total prices are each <=4h. Hence 6h+2r<=8h, and r<=h. The rung is therefore exact h.

Label the two disjoint zero-turn rails as 0 (price 2h) and 1 (price 4h). Let s_i and t_i be the exact first- and second-seam prices along rail i and d_0=A+B. Then

    d_0+s_0+t_0 = 2h,          d_0+s_1+t_1 = 4h.

The two turn paths have total 8h and each <=4h, so each is 4h. Their respective external bills are 3h:

    d_0+s_0+t_1 = d_0+s_1+t_0 = 3h.

Subtracting gives

    s_1-s_0 = t_1-t_0 = h.

Thus the entire three-band both-thin price class has a center exact h-rung and seam pairs whose long/short prices differ by precisely h, aligned along the longer rail. All this is about true actual prices. It is not yet a contradiction.

### One thin end, one nonthin end

Reverse the real root if needed so the first band is thin. Set its internal turn to zero in the baseline; this fixes no seam choices. The extra turn at that end could add g independently, so each baseline has price <=P-g=3g=6h. The final band is nonthin: every fixed seam foot has maximum internal exit price >=3h and at least one has maximum >=4h, by Pass 502's normal form and intrinsic odd-band census. Every chosen middle path of price >=3h could be followed by one of those <=6h baseline terminal routes with final exit >=3h and external bill >=h, giving at least 7h. Thus the middle band has complete cross-foot cap 2h and again consists exactly of two shared anchors with an exact rung r in {h,2h}. Using a middle turn to the expensive final foot gives r+h+4h<=6h, so r=h.

Index the middle anchors 0,1 and let output choice j=0 lead to the expensive last-band foot. Write s_i for the first seam true price into anchor i, t_j for the second seam true price out of anchor j, and M_j>=3 for the final end band's corresponding column maximum in units h. The middle no-turn price is zero, the turn price h. For ANY fixed genuine through choices e_ij=(A+B+s_i+t_j)/h is a positive integer, and the attainable baseline maximum obeys

    e_ij + 1_{i!=j} + M_j <= 6,       e_ij+1_{i!=j}+M_j even.

For the expensive j=0 with M_0>=4, choose i=1 (turn). The inequality forces M_0=4, e_10=1. For i=0 (no turn), parity and positivity force e_00=2. Consequently s_0-s_1=h. For j=1 the turn i=0 gives e_01+1+M_1=e_11+2+M_1<=6, so M_1=3 and e_11=1, e_01=2. In particular t_1=t_0. All these identities hold for every actual representative seam choice, with the other choices fixed, hence all seam menus are exact.

Thus the one-thin three-band price range has an exact h middle rung, first seam price difference h, second seam equal prices, and a nonthin last band with one column maximum 4h of even parity and the other 3h of odd parity. This supplies a sharply defined asymmetric local-band target rather than asserting no such band exists.

## Conclusion

Pass 504 closed all no-arm prices below 4g. At the next possible true maximum 4g, the multiband residual now excludes q>=4 and reduces q=3 to the two explicit exact middle-rung/seam configurations in §5. The q=2 and single-band ranges are not resolved here. The more broadly reusable small-band theorem removes all nonidentical crossing feet whenever the complete internal cross-price cap is 3h, without requiring a uniform parity over different foot pairs.

[Complete finite necessary-condition controls](Pass-505-controls.js) and [receipt](Pass-505-controls.txt). Both distinct-foot configurations failed the capped degree test after all genuine interior cycle and cross-price checks. The inherited band comparison and the structural completeness argument are written proofs; no whole-proof Lean replay or absolute ceiling of Erdős #64 is claimed.
