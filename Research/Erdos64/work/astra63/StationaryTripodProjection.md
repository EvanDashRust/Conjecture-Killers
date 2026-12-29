# A stationary packing theorem for rigid three-terminal records

29 December 2026 UTC. Written proof. This removes a scale-aggregation loss in the stationary-walk approach. The endpoint sampling and rank-threshold idea comes from the density investigation. The new ingredient here is a lower bound on both endpoints' degrees relative to all internal degrees on the **same** walk, closed under prescribed finite compositions.

## Theorem

Consider a finite set of labels and a family of three-foot records. Each record uses three different labels. For each pair of its feet the record offers an actual simple route of a specified positive integer price, with no other label visited. Distinct records have disjoint open supports off the labels and do not share edges. Assume that this is a physical dyadic-free system, including all cycles lifting along such disjoint record choices. A projected digon using two different records is a genuine cycle whenever the two routes have total length at least three.

Suppose the three prices at every record come from a fixed finite list of triples. In every price triple the **gcd of the three prices** is a power of two, allowing one. Let h bound the number of records using any particular pair of labels. Then the number of records is at most

    C h times the number of labels,                           (1)

with C depending only on the finite list. No maximum degree or comparison order is required. For example, three different unary sites in order on a bare path with unit spokes have pair prices a,b,c, where a,b are for the two consecutive pairs. Then a+b-c=2, so the gcd requirement holds.

## 1. Three symmetric families of walks

Suppose the ratio in (1) is unbounded. By peeling labels and their incident records, first obtain a nonempty family of minimum degree at least Dh with D tending to infinity. For example start with more than Dh records per label. Let d(v) count records at v in this peeled family. Use this original rank even after the following thinning.

Sort each record's three vertices as A,B,C in nonincreasing order of rank, breaking ties consistently. Partition by the finite price data to keep a positive fraction with fixed prices

    a=AB,   b=AC,   c=BC.

Independently color vertices by the three roles, keeping records whose assignments match. Keep a choice retaining a positive fraction. Finally peel any vertex with remaining degree less than eta times its old d(v), taking eta>0 sufficiently small and constant. The cost of the last peeling is at most 3 eta times the size of the original peeled family, so a positive fraction survives. Every remaining vertex has degree

    e(v)>=eta d(v)>=eta Dh.

Let M be the number of retained records. On each role class use the probability measure mu(v)=e(v)/M. For a prescribed sequence of roles with consecutive roles different, begin with this measure on the first class and at every step take a uniformly chosen incident record, moving to its indicated role. Every position has this same degree law on its role. Reversing a role word and its recorded walk preserves its probability: the starting degree cancels the first denominator and the remaining denominators are just those at internal vertices. Equivalently each individual record choice out of a stationary position has mass 1/M.

Call a walk good if **both** endpoints have rank at least every internal rank. For now repetitions are allowed. A symmetric family of walks from A to A will mean a subprobability measure obtained by choosing from finitely many fixed role words with fixed mixing probabilities and retaining events on their walks. It is invariant under reversal. We require that for every subset S of the A class of measure s>0, the mass of good walks with both ends in S is at least f(s)>0, for a fixed positive nondecreasing function f independent of the particular input graph.

The walks ABA and ACA have this property with f(s)=s^2. For example at the middle B, conditionally choose two independent records. The two A endpoints both dominate the middle by the sorting rule, and the probability that they both belong to S is at least s^2 after averaging the squares of the conditional probabilities.

The third family is AC B CA, meaning the word A,C,B,C,A. It has the property with f(s)=s^4/4. To see this, consider a stationary flank A,C,B. At C choose the incoming and outgoing records independently. Restrict to choices whose associated A labels are both in S, including the unused A of the outgoing CB record. This has mass at least s^2 by the same square bound. By exchangeability at least half the mass has the starting A rank greater than or equal to that of the other record's A. Thus along these successful flanks

    d(starting A) >= d(middle B) >= d(C).

Here the middle B means the endpoint of this flank that becomes the midpoint of the full path. Reverse the flank and choose two such successes independently conditional on B. Their average joint mass is at least (s^2/2)^2. Both final A endpoints dominate **both** C sites and B. The argument used the second record's A rank only for a comparison. The physical route does not take its unused arm.

## 2. Prescribed compositions

Restrict each family to good walks. Any two such symmetric families of the above property can be combined at their common A role, still with the property. The new walk prices are the sum of their old prices, when each family has a fixed price.

Indeed for a given family and set S of mass s, let p(v) for v in S denote the conditional retained mass starting at v and ending at a site w in S with d(w)>=d(v). This means the submeasure of these walks divided by mu(v). For any T subset of S of mass at least s/4,

    sum over v in T of mu(v)p(v) >= f(s/4)/2,

by restricting both ends to T and reversing. Thus the set of v in S with p(v)<f(s/4)/4 has mass less than s/4. For the two families at least s/2 mass of possible middle sites meets both lower bounds. Pick such a midpoint with the original mu measure, use the reverse of one successful walk and then another independent successful walk departing there. Both outer ends dominate the midpoint. All internal sites in each half are no higher than the midpoint, since each half was good. This gives retained mass at least

    s f1(s/4) f2(s/4) / 32

of good walks ending in S on both sides. The measure obtained by independently generating the two flank words and paths at the stationary midpoint is precisely the original stationary walk measure on the combined word, using reversal on the first flank. Symmetrize by a fair reversal of the whole walk. Importantly the retained event defining the combined family can be chosen independently of S: retain both good halves and the domination comparisons only. The conditions involving S were used to lower-bound its mass.

The three elementary prices are 2a, 2b, 2(b+c). Their gcd is 2 gcd(a,b,c), a power of two. Some fixed sufficiently large power P>=4 is therefore a nonnegative integer combination of the three prices. For completeness divide by their gcd, take the smallest generator and choose fixed nonnegative sums representing every residue modulo that generator. All larger sufficiently large integers are obtained by adding copies of the smallest. Apply the composition rule finitely often to this one fixed combination. We obtain positive constant probability of a good walk of price P and bounded step count l, in a fixed finite mixture of role words. The count is at least two.

## 3. One degree scale for both endpoints

Below use the unconditioned stationary measure on the mixture and restrict it to the successful event when counting successes. Write l for the maximum number of steps and gamma>0 for a uniform lower bound on success probability. The chance of revisiting a vertex on a fixed word is O(l^2/(eta D)), since the next vertex has probability at most h/e(v) at any current site v. Reusing a record also has probability O(l^2/(eta D)). Discard these events.

Use a small fixed delta>0. At the first interior site, among incident records going to the first role A, require at least a delta fraction to have their A rank at least the rank of the starting vertex. Failure has probability at most delta by reversal and the upper quantile test under the unconditioned walk, ties included. Require the analogous test at the last interior site, again losing at most delta. For delta small there remains probability at least gamma/2.

Classify these remaining walks by the integer j>=0 where the lesser of the two endpoint ranks lies in [2^j,2^(j+1)). Let p_j denote their mass. All interior ranks are below 2^(j+1), and both ends are in

    Y_j = {v of role A : d(v)>=2^j}.

The scale count needed here is

    sum_j 2^j |Y_j| <= 2 sum_{v of role A} d(v) <= 2M/eta.

Thus some j has p_j>0 and

    p_j >= (gamma eta / 4) 2^j |Y_j| / M.                     (2)

Fix it and write Y=Y_j. The two endpoint quantiles ensure at least delta e(v)/h >= delta eta D distinct Y choices from each respective interior neighbor. The unconditioned bound, rather than a union bound over scales, was used before choosing j.

## 4. Sampling, rerouting and charging

Sample each name of Y independently with a fixed small probability pi>0, obtaining Z. For every good simple record-walk still counted at this scale, the chance an internal name is sampled is at most l pi. At either end the set of at least delta eta D alternative A names supplies at least 4l+4 sampled names except with probability tending to zero, uniformly, by the binomial tail bound. For large D and small pi there is a sample with |Z|<=4 pi |Y| and surviving mass at least p_j/2 by Markov's inequality on sample size and lost mass. In particular choose pi with l pi<1/16 and then make the total loss probability below 1/8.

On any surviving walk one can reroute both end steps into Z, keeping all internal visits and every prescribed role and price. Avoid all other visited vertices as new endpoints, avoid a repeated endpoint, and avoid reusing a record of this path. Each forbidden record can eliminate at most one distinct candidate A name. The 4l+4 choices suffice, also when a path has just one internal name.

Take a maximal collection of these rerouted paths with all internal names and all used records private across different paths. Endpoints can repeat in Z. Every simple projected circuit on Z lifts to a real simple physical cycle. The routes avoid Z internally and each has the same dyadic price P. Two parallel routes would already give a cycle of length 2P. Thus the projection is simple and misses all dyadic circuit lengths. By [Liu and Montgomery, Theorem 1.1](https://arxiv.org/abs/2010.15802) it has at most C0 |Z| edges for an absolute C0. In the original order-comparison setting one may also use 2-degeneracy when |Z|<N.

Let U contain **all three labels** of every record used by this collection, including its unused foot. Its size is at most 3l C0 |Z|. Every surviving unrerouted walk must have an internal name in U. Otherwise reroute as above. Every step of a path of at least two steps has an internal name at one end, so no record of the old collection could then be used, and no internal name could be shared. This contradicts maximality. No assignment of mutually private alternatives to all candidate walks was needed.

At each internal position the unconditioned stationarity bound on a name of rank below 2^(j+1) is 2^(j+1)/M. Thus

    p_j/2 <= l |U| 2^(j+1)/M
           <= 24 l^2 C0 pi 2^j |Y|/M.

Taking pi sufficiently small contradicts (2). All choices of the constant pi precede making D large. This proves (1).

## Scope

A bounded pair multiplicity or a successful thinning relative to it is essential in this proof. Even a common signed relation equal to two is insufficient for a bound on the number of *different* pairs of a single color if both pairs through a third label may repeat without restriction. For example, take labels x_i,z_j and a single y. For each i,j attach a private tripod with arm lengths 4,8,1 to x_i,z_j,y respectively. Its x,z route costs 12 and its two routes to y cost 5 and 9. Any simple physical cycle avoiding y has length divisible by twelve. A cycle through y has length two modulo four. Thus no dyadic is forced in this degree-relaxed example, which has many internal bivalents. For a long tree of unary marks this particular obstruction cannot simply be used independently for every triple. More than three sites impose overlapping distance conditions.
