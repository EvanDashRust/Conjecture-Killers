# A path series with an exact cycle and endpoint transfer

The two lists in [full partitions](full_partition.md) can be replaced by **just powers of two**, including one and two, on every cubic graph. The same conclusion holds in arbitrary degree if at most one site has even degree. Here is a direct proof that also handles all even-degree sites by explicit boundary terms. It gives a shorter route to the [normal transfer](normal_transfer.md), and a second proof of the path and cycle description for [short completions](short_completion.md).

## General theorem

Let G be a finite simple graph. Use a formal series \(f(z)=\sum_{j\ge1} f_jz^j\) in characteristic two, with \(f_1=f_2=1\). Define
\[
               c(z)=1+\frac{zf'(z)}{f(z)},\qquad
               h(z)=1+z^{-1}+\frac1{f(z)}.                        \tag{1}
\]
Both are ordinary power series with zero constant term. Let the roots be **all sites of even degree in G**.

The following sums in the coefficient ring are equal.

* Partition **every edge** into nonempty simple paths, with exactly one endpoint at every odd site and none at a root. Each path of length j contributes \(f_j\), multiplied across that partition.
* Take edge-disjoint simple cycles and simple paths pairing any subset of the roots, with distinct ends across the paths. A cycle of length j contributes \(c_j\), a path of length j contributes \(h_j\). Multiply across the collection. Include the empty choice.

All objects are unordered and unoriented. An endpoint can occur internally on another path or cycle. There is no vertex-disjointness condition other than distinct ends. The latter condition is automatic on the first side once at most one end is allowed at any site, by degree parity.

### Partial pairings

In the first sum pair incident half-edges at each site, leaving one loose incidence at an odd site and none at an even one. Require no closed trail. We may initially count open trails of the stated lengths, since the nonsimple ones cancel. In fact a single open trail on a prescribed edge set has distinct ends from the boundary rule. Add a distinguished edge between those ends. At a site of degree \(2d\ge4\) in this closure, fix all pairings elsewhere. The number of completions to one closed trail is zero or \(2^{d-1}(d-1)!\), even. This follows by fixing a first pair and direction among the d returning portions at the site and ordering and directing all the others. Only a simple path contributes one. The same proof without an added edge applies to a closed trail. Grouping by the actual trail edge sets makes these cancellations valid independently even at shared sites.

Now choose arbitrary partial pairings at every site and independently break or keep each paired transition. Count the resulting open trails with weights f, retaining weight zero if a closed trail remains. This gives the same sum. Indeed for prescribed kept pairs at a site there are as many completions as partial matchings on its remaining d incidences, the further pairs being broken. Their numbers satisfy
\[
          I_0=I_1=1,\qquad I_d=I_{d-1}+(d-1)I_{d-2}.
\]
They are even for all \(d\ge2\). Thus parity leaves exactly the required loose-end rule.

For a fixed partial pairing before breaking, a nonempty open trail of length j contributes the coefficient of \(z^j\) in
\[
                         g=\frac{f}{1+f}.
\]
This enumerates ordered compositions into nonempty subtrails. A closed trail needs at least one break and gives the coefficients of \(zf'/(1+f)\), by fixing one edge and one direction. A first block of length l admits l positions for this reference edge and the remainder is an ordinary composition. This counts positions, without dividing by the length. Both calculations use the actual edge order, allowing repeated vertices.

### Sum out the tips

Now \(g_1=1\) and \(g_2=0\). Leave the closed components unchanged. Erase the first and last edges from each open trail of length at least three, retaining a nonempty segment of j edges with weight \(g_{j+2}\). The length-one trails will be exactly the edges not otherwise used. Retained segments can at this stage return to their own start. The two end incidences of each segment are distinguished by their actual edges and sites, without orienting the segment.

At a vertex v let p be the number of segment ends there and let b be the number of available incidences there, counting only edges not already in a segment or a closed component. A completion chooses one available incidence for each end, injectively at that vertex. The tips must not use the same edge from both sides. Apply inclusion-exclusion on those edge collisions, with all signs positive in characteristic two. For a prescribed set of collisions among the available edges let a be its incidence count at v. The local multiplicity is
\[
                        (p)_a\, (b-a)_{p-a},                      \tag{2}
\]
where \((s)_j\) is the falling factorial, with \((s)_0=1\), and impossible selections contribute zero. Indeed assign the prescribed incidences to distinct ends first, and assign the remaining ends to other incidences. A further unprescribed collision is allowed during inclusion-exclusion.

Since \(b\equiv d_G(v)-p\bmod2\), the parity in (2) is the parity of this alternative rule:

* Pair each of the a collision incidences with a different segment end at the site.
* At most one segment end can remain, and one can remain only at a root.

For \(p-a\ge2\) the second factorial in (2) vanishes modulo two. For \(p-a=1\) the remaining multiplier \(b-a\) is odd precisely when the original degree is even. For \(p=a\) the multiplier is one. Keeping the full first factorial in the alternative rule matters in high degree.

The collision edges now **join** the segments. Each open joined trail has nonempty segments between successive joins and at both ends. A closed joined trail uses at least one join and has a nonempty segment between successive joins. In either case these data are reversible by cutting at its marked joining edges. Multiple joining incidences at one site are allowed in this calculation. Every unused edge has just the former singleton weight one. In particular an unpaired segment end no longer requires a real extension edge in this new sum. That incidence has already been summed in (2).

### Compute the joined lengths

Use the series
\[
                 U(z)=\sum_{j\ge1}g_{j+2}z^{j+1}=g(z)/z+1 .
\]
For an open joined trail the block lengths count a segment and a joining edge, with the final edge omitted. Its weight series is therefore
\[
                  \frac1z\,\frac{U}{1+U}=\frac1z+1+\frac1f=h.
\]
For a closed joined trail use the reference-edge calculation again. Together with the original closed components the series is
\[
               \frac{zf'}{1+f}+\frac{zU'}{1+U}
                    =\frac{zf'}{1+f}+1+\frac{zg'}g
                    =1+\frac{zf'}f=c .
\]
After these sums each open or closed trail is weighted only by its full length. The same cancellation used at the start deletes every nonsimple trail. The open ends are distinct roots by the alternative rule. This proves (1).

## Specializations

Write \(T=z+z^2+z^4+z^8+\cdots\), with \(T+T^2=z\). Then \(T'=1\).

* If \(f=T\), then \(c=T\) and \(h=1+T/z=z+z^3+z^7+\cdots\). In particular in the absence of dyadic cycles and with at most one even site, there is an odd number of full-edge partitions into **simple paths of power lengths**, exactly one end at every odd site. In a cubic graph on n vertices the number of paths is \(n/2\) with average length three. If the graph is cubic except for a single bivalent q, it is \((n-1)/2\) and q occurs internally.
* For \(f=T/(1+T^2)\) the lengths in f are \(1,2,3,6,7,14,15,\ldots\). Indeed \(f=R+R^2\) with \(R=T/(1+T)\). This gives \(c=T,\ h=R+T\), the root lengths \(2,3,4,7,8,15,16,\ldots\). This recovers the earlier all-length formula in subcubic graphs.
* Taking \(f=z+z^2+z^3\) gives \(c=(z+z^2)/(1+z^3)\) and \(h=(z^2+z^3)/(1+z^3)\). For this choice the cycle lengths are prime to three and the root path lengths are not one modulo three. This recovers the short formula and extends its packing side to higher degrees.

### Simultaneous identities over all scales

In fact the full freedom preserving \(c=T\) is
\[
                         f=TJ(z^2),\qquad J(0)=1.                 \tag{3}
\]
Equality of the two logarithmic derivatives is equivalent to zero derivative of \(f/T\). This means exactly that \(f/T\) has only even powers. For graphs with at most one even site the root terms cannot occur, so the entire normal partition sum is independent of J.

For example take independent variables \(x_0,x_1,\ldots\) and a graph with at most one even site, having \(2p\) odd sites. Then
\[
 \sum_{\mathcal P}\prod_{P\in\mathcal P}
   \left(\sum_{\substack{|P|=2^j+2i\\i,j\ge0}} x_i\right)
          =x_0^p\cdot \#\{\text{dyadic cycle packings}\}\pmod2 .  \tag{4}
\]
The sum is over ordinary full-edge partitions into simple paths with the prescribed endpoints. To get (4), first set \(x_0=1\) in (3). Every partition uses exactly p paths, so homogenization restores the general identity. The left side concerns **one** partition at a time. It is not a sum of signed changes obtained by reusing a single path.

For more even sites formula (3) gives
\[
                      h=1+z^{-1}+\frac{1+T}{z\,J(z^2)} .
\]
At \(J(z^2)=1+qz^2\) the coefficient \(h_l\) is monic of degree \(\lfloor(l+1)/2\rfloor\) in q. In a graph without dyadics, if the maximum of \(\sum_P\lfloor(|P|+1)/2\rfloor\) over edge-disjoint root paths with distinct ends exceeds p, the number of maximizing families is therefore even. Indeed the left side of (1) has q-degree at most p and only path families, without nonempty cycle packs, occur on the right. This is a weighted parity restriction, not a numerical lower bound on the number of high sites.

The test still requires a reason why these identities cannot hold with no dyadic in a minimum. Arbitrary degrees need the even-site terms in (1). Deleting them when the graph has several even sites would give an unjustified stronger assertion.

## Checks

Run `python -B check_path_series.py`. The [checker](check_path_series.py) compares both sides in the four-element field, including nonbinary coefficients and vertices of degree greater than three, and tests the polynomial identity on small examples. See [the receipt](check_path_series.txt).
