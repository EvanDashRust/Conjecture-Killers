# Diagonal crossings improve the three-foot exponent to any number below one

Use exactly the setting and notation of [the vine proof](vine_triples.md).
For every fixed a<1 there is a constant h=h(Δ,a)>0 such that

    τ ≥ h B^a.

In fact for B≥4 we obtain

    τ ≥ B exp(−O_Δ(√(log B log log B))).

The proof uses neither dyadic exclusion nor a permutation theorem.
The key is to charge several long additional paths simultaneously.
The two tracks are allowed to **exchange ends** inside each window.

## Data from the vine

We recall the needed parts of the construction. W is connected with
a nonempty set of exterior labels, degrees are at most Δ, and each
nonempty subset of W has at least three outside neighbors, counted
as vertices in W and the label set. The maximum price between a pair
of labels is the longest simple passage between them with its
nonempty interior in W. B is the greatest such price and τ the
greatest minimum price of a triple of distinct labels.

The elementary estimate (3) of the vine proof gives exponent 1/2.
For the improvement, use its block-chain observation, bypass cycle
construction and middle-third restriction. With c the circumference
of W, we have c≤2τ. Unless B is bounded or τ=Ω_Δ(B) already,
a length Ω_Δ(B) of the middle third of a maximum passage is bounded
by 3c plus the sum of lengths of the omitted intervals Jᵢ wholly
in that third. There are at most c of them, each of length ≤c.
These facts did not use the later exponent estimates.

Group the intervals by index parity and by dyadic lengths [L,2L).
Ignore lengths below four at total cost at most 3c. In a group
of n≥2 intervals we have a ladder in W with disjoint rails and
disjoint rungs of length at least L. Their common order on the
rails gives ranks 1,…,n. As in the vine proof give the entire rung,
including its two tips, its rank as coordinate. Interpolate
strictly along rail gaps. An additional path has distinct ends
on the ladder and otherwise avoids the ladder, using no ladder
edge. Any unused edge between ladder vertices also counts.
The earlier additional-path bound gives coordinate span at most

    K = ⌈c/L⌉+3.

An isolated rung has its own component Sᵢ off the two rails,
containing its interior and no other rung interior. At most 2+2Δ
isolated rungs have Sᵢ incident to an original label, by the
middle-third argument. For every other isolated rung, Sᵢ with
the rail sites as labels satisfies the same degree and three-neighbor
hypotheses. It has a label passage of length at least L, namely
the original rung.

## Few ranks have any long jump

Call rank i bad if an additional path from an **interior** site
of rung i reaches a ladder site at coordinate distance at least
eight. Then

    # bad ranks = O(c/L).                                       (1)

To prove this, group the additional paths by the components of W
minus the entire ladder containing their interiors. A single unused
edge forms its own group. In a component group any two different
ladder contacts can be joined by an additional path in that group.
Consider groups witnessing at least one bad rank. In each take a
path of greatest coordinate span subject to having at least one end
in a rung interior. Write its endpoint coordinates as u<v. Its span
is at least eight. All contacts of this group lie within v−u of
the chosen interior endpoint coordinate, by maximality. In
particular this controls every bad rank witnessed by the group.

Use the closed integer window [floor(u),ceil(v)]. Its width w is
between v−u and v−u+2. Windows meeting 1 or n may be discarded
at a cost of O(K) bad ranks in total, since v−u≤K and all contacts
of these groups lie within 2K+2 of the corresponding extreme.

From the other windows select disjoint closed ones greedily in
order of decreasing width. The union of all bad ranks still to
count has size O(Σw), summing over the selected windows. Indeed each
unchosen window meets a chosen one of at least its width. Its
group's bad ranks are within its width of one of its own points,
so all ranks charged to a chosen window lie within twice its width
of that window.

For each selected window we now give two disjoint paths in W
between the rail pairs at the two integer boundaries of the window.
They exchange the two rails. The chosen additional path will be a
diagonal jump.

* At either endpoint in a rung interior, extend along that rung
  to a rail tip. Choose the two jump tips on **different** rails,
  possible since at least one end is interior. When both are
  interior, their rungs differ. Extend on those rails from the lower
  window boundary to the lower tip and from the upper tip to the
  upper boundary, allowing zero-length extensions.
* Start on the unused rail at the lower boundary. Move forward,
  switching at the largest possible odd number of rungs of rank
  strictly between u and v. Finish at the other unused rail tip
  at the upper boundary. There are at least w−1 strictly intermediate
  integer ranks, so at least w−2 rungs are used.

The switches are at strictly increasing ranks. Each lies between
the jump tips in the coordinate order. The second path before its
first switch is on the rail opposite the lower jump tip, and after
its last switch on the rail opposite the upper one. No intermediate
switch uses either terminal partial rung. Thus the passages are
simple and disjoint, including at nonintegral rail contacts. They
use at least wL/2 edges together.

Selected windows are disjoint on the ladder. Their chosen additional
paths have disjoint interiors since the groups are different.
Concatenate the pairs in order, matching actual sites and using
the original rail segments in the gaps. This produces two simple,
disjoint through paths from the two first tips to the two last,
in some pairing. The two extreme rungs remain unused and close them
into one simple cycle in W, regardless of that pairing. Therefore
Σw≤2c/L, proving (1). We have not required an additional path
between two rail sites to give a diagonal jump.

## The remaining ranks

Assume a previously established bound τ≥h B^a for every graph
in the theorem, with 1/2≤a<1 and 0<h≤1. For every good rank
other than the 2+2Δ possible isolated exceptions, take a simple
return to one rail as follows.

* If a different rung interior is reachable off the rails, use
  an additional path to such a rung. The usual last hit of the
  original rung and first hit of a different one give this path.
  The two ranks differ by less than eight. Of the two returns
  obtained by leaving both ends via one rail or both via the
  other, one has length at least L by summing the lengths.
* For a nonexceptional isolated rung its component Sᵢ has a triple
  of rail sites with pairwise maximum prices ≥h L^a by the
  assumed bound. Two are on the same rail. Every rail contact
  of Sᵢ has coordinate within eight of i. For contacts other
  than its own tips approach the rung through Sᵢ to its first
  hit, using goodness of i.

Hence every such return has length at least h L^a, its interior
misses the rails, and all its ladder sites have coordinates within
eight of i. Omit ranks within eight of either extreme and select
greedily at mutual rank distances greater than 32. Their ladder
sites are disjoint. They cannot meet off the ladder either.
An isolated component cannot meet another such return. For the
nonisolated returns, any off-ladder component used by the chosen
additional path has a contact on the original rung interior at
rank i. A common component would link the two original rung
interiors, contradicting goodness.

Substitute all selected returns on their respective disjoint
rail intervals, closing the two rails with the first and last
rungs. This is a single simple cycle in W and costs at most c.
Thus at most c/(h L^a) returns were selected. By (1) and the
bounded greedy loss, the number of rungs in the group satisfies

    n ≤ C_Δ c/(h L^a).                                          (2)

The constant is independent of a,h. This also covers n≤1.

## Iteration

Sum (2) times 2L over dyadic scales L≤c and the two index
parities. By the geometric series the total price is at most

    C'_Δ c^(2−a)/(h(1−a)).

With c≤2τ and the middle-third reduction, this gives

    B ≤ M_Δ τ^(2−a)/(h(1−a))

for a fixed M_Δ≥1 independent of a,h. Increase M_Δ for the
bounded B and linear cases. Thus we pass from exponent a to
1/(2−a). In particular the first step takes 1/2 to 2/3.

Starting at a₂=1/2 with a fixed h₂>0 we may take

    aⱼ=1−1/j,       h_{j+1}=(hⱼ/(jM_Δ))^(j/(j+1)).

This proves every fixed exponent less than one. Also
log(1/hⱼ)=O_Δ(j log j), for instance by dropping the factor
j/(j+1) in the logarithmic upper bound and summing. Choosing
j of order √(log B/log log B) gives the stated near-linear
estimate, with an adjusted constant at bounded B.

For the application to [nested price scales](scaled_triples.md)
we can therefore take any fixed κ<9/16, by choosing a fixed
a with 16κ/9<a<1. The three prices remain separate physical
maxima, with no simultaneous-use assumption.
