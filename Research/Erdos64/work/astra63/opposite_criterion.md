# A uniform criterion using opposite ends

Call a finite simple graph bad at opposite ends at width \(p\)
if it is dyadic-free and has a width-\(p\) path decomposition
with distinct vertices \(x,y\) in its first and last bags
respectively, satisfying
\[
  \deg(x)\ge2,\quad \deg(y)\ge1,\quad
  \deg(v)\ge3\quad(v\ne x,y).
\]
Connectivity is unnecessary. Dyadics mean physical simple cycles
of lengths \(4,8,16,32,\ldots\).

**Criterion.** For each fixed \(p\ge1\) the following are equivalent.

* There is no bad graph at opposite ends at width \(p\).
* There are integers \(B,C\ge1\) such that every graph of
  pathwidth at most \(p\) avoiding dyadics through \(B\) has
  \(n\le Cb\), where \(b\) counts sites of degree below three.
* For some fixed dyadic cutoff, there is a uniform bound on
  the number of consecutive full-degree forgets possible in
  a normalized width-\(p\) word avoiding the indicated lengths
  on the edges assigned to the run.

An algorithm given \(p\) terminates with a bad graph or with
working \(B,C\). This is a written theorem using the stationary
two-ended and marked-path arguments cited below. It gives no
bound uniform in \(p\).

## Easy directions

Given the bad graph, put copies in a line by identifying \(y\)
of each with \(x\) of the next. The shared vertex has degree at
least three. Concatenate the bag sequences with these names
identified. The intervals abut and width does not increase.
A simple cycle lies in a single copy, since it cannot pass
twice through an identification site. The graphs have unbounded
order with at most two deficient sites.

Use [the normalized words](width_dp.md#normalization).
A segment of \(r\) steps retains \(p+r\) vertices including
padding and only its own edges. If all forgets have full degree
in the original word, there are at most \(2p\) possible
deficient sites, the initially active sites and the final
survivors. The order bound therefore gives a run bound.
Even allowing free degree credit three on all initial slots,
a credited run itself gives a graph with at most \(2p\) defects,
whether or not earlier edges could supply the credit.

Conversely a run bound \(R\) gives \(n\le R(b+1)+b\) by splitting
at deficient forgets. A nonempty example with \(b=0\) is impossible
since disjoint copies would give arbitrarily long runs. Thus
\(C=2R+1\) suffices.

## The obstruction extracted from a long run

Assume no bad graph exists but the order bound fails. There are
graphs of growing orders, with only \(o(n)\) deficient vertices,
avoiding dyadics through lengths tending to infinity. Take
successive cutoffs and ratios tending to infinity, using disjoint
copies if necessary for a selected graph with no deficiencies.

Use [the stationary strip construction](strip_power.md#a-stationary-word)
with \(p+1\) slots in place of six. Its finite-window argument
uses only that this number is fixed. There is room for a formal
vertex \(z\) throughout any window with marks. The following
endpoint observation replaces the other width-specific inputs.

Suppose a finite nonempty set \(S\) of sites of degree at least
three has at most two external neighbors, and retain just the
edges incident to \(S\). Suppose those neighbors can be exposed
at opposite ends in width \(p\). For a single neighbor suppose
it can be present throughout.

* With two neighbors, if the first has degree one, remove it
  and extend the interval of its sole neighbor back to the
  start. Up to the first incidence there is room from the
  deletion. The new first terminal belongs to \(S\) and has
  degree at least two. The other terminal has lost no incidence.
  This works even if both leaves touch the same site.
* With one neighbor put it last and take an ordinary site as
  first terminal. With none choose two distinct ordinary ends.
  Trim to the first and last bags of size at least two. No
  vertex is lost since every vertex has a neighbor.

Thus a dyadic-free piece as above gives the forbidden graph.

A finite ordinary component of the stationary word, with \(z\)
if marked, is now impossible. Each ordinary component is
two-ended with recurring finite guards as in the strip proof.
A finite part behind one ordinary site \(x\) would be disjoint
from a double ray joining the two ends. The ray supplies space
to put \(x\) throughout. If marked, \(z\) uses a separate slot
throughout, giving opposite exposures. Thus the same
[mark sparsity proof](strip_power.md#how-an-exterior-path-frees-space-in-every-bag)
applies.

After marks disappear, use [the two-ray argument](strip_power.md#two-disjoint-rays-or-recurring-single-cuts).
Recurrent single end cuts give an opposite-end graph directly,
choosing the side with at least two incidences at the first
cut. If there are two disjoint longitudinal rays, a finite
part behind two sites either misses both, or a crossing ray
uses both boundary sites. In the first case both can be put
throughout. In the second the disjoint ray supplies space
throughout for the entrance and the crossing ray's tail lets
the exit persist to the last bag. The endpoint observation
again applies. This excludes every finite piece behind at most
two sites. The same stationary two-ended theorem as in the strip
proof now contradicts dyadic exclusion.

## Termination and the original question

Dovetail enumeration of finite opposite-end witnesses with the
credited-run test at successive cutoffs. For each cutoff use the
[matching transfer](width_dp.md) with all ranks up to
\(\lfloor p/2\rfloor\), exact rows and no state budget. This is
a finite directed graph. A reachable directed cycle permits
arbitrarily long runs. Otherwise the longest path supplies
\(R\). The proof above ensures a finite successful cutoff
if no bad graph exists. On the other side, enumerating finite
bags and graphs and testing all possible dyadic lengths finds
a bad graph if one exists. The two answers are incompatible.

The [width-five check](end_search.md) is a positive decision
of the first condition, hence also of the other two. Its cutoff
32 need not itself suffice for the run test. The argument gives
the regional packing conclusion at width \(p-1\) on the positive
side: add the formal apex to every bag, use the order bound,
and apply [the link argument](external_vertices.md) with the
threshold sum at most \(4(p-1)m\). Use bags of size at most
\(p\) in [the clipping argument](region_packing.md), replacing
20 by \(4p\) and 21 by \(4p+1\).

A positive decision for every width would suffice for #64 since
every finite graph has finite pathwidth. A negative decision
gives only the displayed terminal obstruction. The two end
deficiencies can persist no matter how long the chain is.
There is no inference to a minimum-degree-three counterexample
without further work.
