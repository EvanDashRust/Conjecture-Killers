# An all-edge use of the independent-root construction

Use [independent roots in arbitrary degree](independent_roots.md), taking R to be **all even-degree sites** of the physical graph G. Require R independent and G dyadic-free. Allow any family \(\mathcal Q\) of prescribed edge-disjoint simple paths between distinct members of R, with no repeated end. Put
\[
          s=(|R|-1)_+,\qquad \sigma=\sum_v(d_G(v)-3)_+ .
\]

**Finite conclusion.** The entire edge set can be partitioned into open trails with one end at each odd site and no other ends. All but at most s trails are simple paths of power lengths (including one and two). Each prescribed path occurs whole inside an exceptional trail. One can instead use lengths \(1,2,3,5,9,\ldots\) on the nonexceptional paths. All prescribed paths occur in the same system.

There is a second conclusion using only simple paths for **every** part. Here the exception count rises to at most \(3s+\sigma\), and there are at most \(2s+\sigma\) additional cuts, each adding two path endpoints at the cut site. The original prescribed paths stay whole. Extra endpoints can coincide. These are two different outputs, and this does not claim the extra endpoints can always be removed without changing physical lengths or losing prescribed positions.

For the actual bivalent-preferred order and edge minimum, the even sites are independent. With at most one bivalent we have \(s\le\sigma\), hence the latter bound on exceptional path count is at most \(4\sigma\). The bound is on the **number**, not the aggregate length, and counting an exceptional trail as an actual simple cycle without checking its sites would not be licensed.

## The weighted peeling

Use the A and B series of [the interpolation theorem](independent_roots.md#the-forest-and-the-rooted-trail-sum). For a normal open-trail partition give each trail the A weight of its internal vertex word, in forward or reverse order, with a singleton edge getting the empty-word weight one. We claim the sum of these weights, multiplied within a partition and added across partitions, equals (4) there. The bare segments may revisit sites in arbitrary degree.

From each open trail keep its internal sequence, dropping the first and last edges when the length is at least two. A length-two turn becomes an isolated vertex position and contributes one. A singleton is removed entirely. All remaining nonempty edge sequences carry the weights of the vertex words. They are specified as linear trails with two unpaired ends, which at this intermediate stage can be at the same site. Write D for this retained edge set and F for its complement. The positions of the isolated turns will be accounted for by the incoming pairs below.

Orient each removed edge from its endpoint role toward its internal role, using both directions for a singleton. Each odd site must send once, and each even site sends zero times. The corresponding count modulo two is exactly the condition that F be a forest with at most one even site in any tree and each rootless tree of even order. Indeed a component with n sites, m edges and b even sites uses \(n-b-m\) bidirectional edges. A tree with one even site is directed to it, a tree without one has \(n-1\) choices for the doubled edge, and a unicyclic component with no even site has two orientations. All other options fail. This argument covers the one-site cases too.

For any such orientation, the number of singly incoming edges at v is
\[
                         k=d_F(v)-[v\notin R].
\]
Let a be the number of unpaired ends of retained sequences there. Then \(k\equiv a\pmod2\) by the degree identity. To restore all trails, use different incoming edges to extend the a ends, then pair the remaining incoming edges arbitrarily into length-two turns. The count is
\[
                           (k)_a(k-a-1)!! ,
\]
with impossible choices contributing zero. Every resulting open trail has distinct ends, since a site can send at most once. Edges cannot be used more than once. Conversely the original trail system determines exactly these assignments, including the cut ends of a retained segment returning to its own start.

By parity the count is one precisely for \(a=0\) or 1 according to the common parity. At \(a=1\) a valid orientation makes k nonnegative and odd, hence positive. Thus the surviving incidence rule is one loose end at each odd site of D and none elsewhere. The isolated turns and original singleton edges carried unit weight. The original forest sum of [independent roots](independent_roots.md) follows without a degree restriction.

## Keeping the prescribed paths

Take the coefficient selecting every prescribed word in the root interpolation, with the scalar order series \(A_0=T/z\) for power lengths or \(A_0=1+T\) for the other list. The coefficient is one. A nonempty marking factor requires an endpoint of the **internal sequence** at a later root and an actual contiguous segment reaching an earlier one. At most one end of a retained sequence can use a given later root after the indicated incidence cancellations. For clarity, one may impose the bound on the number of marked ends **before** passing to simple nonexceptional trails, as follows.

In the open-trail sum group by retained nonempty segments and allocation of all marks, leaving the extensions and isolated turns to be chosen. Thus any terms with more than s marked ends vanish: there would be two retained-segment ends at some marked root, since no mark can start at the first root. The extension count just given cancels all such terms without reference to the identities of their tips. This cancellation does not require the complementary F to have survived separately.

Now fix the marked trails themselves and leave all other trails unmarked. The unmarked weights depend just on length. For an unmarked trail of specified edge set and specified endpoints, any repetition of a vertex therefore gives zero total by the [even transition count](forest_turns.md#removal-of-nonsimple-trails). This cancellation respects the bound on marked ends, since only marks on the fixed trails enter that bound. It is not necessary to retain a restriction on the positions of unmarked internal ends after the first cancellation. Thus there is a system with all unmarked trails simple. At most s trails are marked, each variable of a prescribed path occurs on one of them, and the same literal subword assertion as in the independent-root proof holds. This proves the first conclusion.

## Cutting rather than counting a repeated site twice

In the whole system a vertex v occurs in at most \(\lceil d_G(v)/2\rceil\) positions, counting one occurrence for each internal pair of incidences and one for an endpoint if present. At a site of degree at least four the total of the occurrences beyond the first on individual trails is consequently at most \(\lceil d_G(v)/2\rceil-1\le d_G(v)-3\). At degree at most three a repetition on one trail can occur only at its end. Such repetitions are confined to the marked trails, at most two per trail. Hence there are at most \(2s+\sigma\) repeated positions in all.

For each marked trail, regard the chosen occurrences of prescribed simple paths as indivisible units, and every remaining individual edge as a unit. The marked words occur as disjoint segments of positions in the interpolation. Read the units consecutively, starting a new path at the current join whenever appending the next unit would repeat a vertex. A cut can be charged to a later occurrence strictly inside the next unit or at its last site, as the present endpoint itself is used only once at the join. Different cuts charge different positions since the units are individually simple. Thus the cuts stay within the bound and never split any prescribed path. All unmarked paths stay as before. This proves the second claim.

Run `python -B check_independent_trails.py` for the [finite replay](check_independent_trails.py) and [receipt](check_independent_trails.txt). It imports the small word calculation from [the root checks](check_independent_roots.py).
