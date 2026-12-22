# Cutting all paths between the optimal cycles

**Written proof.** In the notation of [the packing estimate](all_scale_perimeter_links.md)
there is a set X of O(m L^(−1/4)) sites meeting **every path** between
different rims, even if it follows one or more rim edges. Sites of X
can be on rims. This controls all exterior components simultaneously.
There is no hypothesis on ambient order or degrees.

## A self-contained reduction to ordinary flow and finite LP duality

Give disjoint terminal sets distinct colors. Let ν be the maximum
number of vertex-disjoint paths between differently colored
terminals, allowing interior terminals. Such a path always contains
a subpath between consecutive terminals of different colors. The
maximum for the rim classes is therefore bounded by the link theorem.

The fractional packing with capacity one per vertex, **including
terminals**, has value at most 2ν. Color whole classes independently
red or blue, and keep only paths crossing between the colors. At least
half the fractional weight survives for some split. The integral
red-to-blue maximum is at least this weight by the integral flow
theorem with split vertices of capacity one. By finite LP duality
there are nonnegative vertex weights w with sum at most 2ν giving
length at least one to every different-class path.

For each vertex v reachable from a terminal let d(v) be the minimum
length from any terminal up to but excluding v. In particular d(v)=0
at terminals. Choose s uniformly in (0,1/2), and delete the vertices
with d(v) ≤ s ≤ d(v)+w(v). Their expected number is at most twice the
sum of the weights. Each remaining vertex with d(v)<s can be reached
including its own weight at cost less than s. Its remaining neighbors
all have the same property. Two adjacent such vertices cannot be
reached at those costs from different classes, since concatenation
and loop erasure would give a path of cost less than one. The same
holds for two sources reaching one vertex. Hence no two surviving
terminals from different classes communicate. This proves the bound
4ν on a simultaneous blocker without relying on a colored-path
min-max theorem.

## The remaining components

Delete X, then restore all blocked rim sites with only their two rim
incidences, restoring the whole rim edge set. Each connected component
now contains at most one rim. In fact any route between different
rims contains a subpath between successive different rims missing X,
since a restored site has no incidence leaving its own rim. Keep the
components meeting rims. Those containing a rim C are denoted J_C.

* The rim C is a longest cycle in J_C. A longer cycle there could
  replace C by itself since it misses all other rims and the score
  strictly increases from L onwards. Every cycle of J_C−C has
  length at most L, since a longer one could be added.
* If the original graph has z sites of degree below three and
  maximum degree Δ, then the total number of sites of degree below
  three in the J_C is at most z+(Δ+1)|X|. Lost incidences are
  confined to X and its old neighbors. In unbounded degree, the
  same estimate uses the actual size of that union, which need not
  be small. One may instead keep X as a shared boundary. Adjoining
  X and all original edges within the retained union leaves at most
  z+|X| deficiencies, but no longer separates the rims.
* In a sequence passing the two [local comparison tests](perimeter_exits.md)
  through growing orders with L tending to infinity, a nonempty
  packing, z=o(m) and bounded degree, almost all the **rim mass** lies
  in J_C with o(|C|) deficiencies and |J_C|/|C| tending to infinity.
  For the first assertion discard components above a sufficiently
  slowly vanishing threshold by the aggregate estimate. For every
  fixed A the stronger assertion follows from the linear budget of
  the same reference on the single cycle C in J_C, which inherits
  the two tests. The induced graph in that reference is taken within
  J_C, not in the original graph. Take A to infinity slowly. This is
  a necessary asymptotic structure under the stated tests.

The assertion about large exterior order holds **even in unrestricted
degree** if z=o(m). For a fixed A take all J_C with |J_C|≤A|C|.
If their rims together have order M comparable to m, keep those J_C
and adjoin the single shared set X with all induced edges. The union
has order at most AM+|X| and at most z+|X|=o(M) sites below degree
three. Every old neighbor of a selected nonblocked site lies in its
own selected component or in X. The linear budget on this subpacking
is contradicted. This argument for unrestricted degree concerns the
orders, not a bound on lost incidences within each separate J_C.

In particular, at bounded degree a remaining obstruction is already
visible in a single longest cycle, with no exterior cycle longer
than the threshold, few defects on its own scale, and possibly very
large total exterior order. The estimate does not bound the error
by the number of components or by a constant per rim.
