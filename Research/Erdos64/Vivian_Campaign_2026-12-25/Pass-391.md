# Pass 391 — one exceptional weak slot and an absolute escape gap in an entire rigid atom

**28 December 2026; written proof with independent finite arithmetic controls.** The unrestricted ceiling remains open. The new restriction uses neither a fixed relative gap ratio nor a degree bound. It bounds the *initial connected price component* on every nonbare slot other than one globally designated slot, and identifies the precise gap needed to escape that component. It does not bound the full actual maximum after such a gap.

Inputs: the actual private-slot/physical path interpretation in [Pass 388](Pass-388.md), [Pass 390](Pass-390.md), Mabel's [absolute prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/absolute_prices.md) and the earlier [arm-chain bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/arm_chain_bound.md). The latter bounds chosen prices under a fixed relative gap and charged-margin premise. Below we derive a different, absolute-gap, near-minimum/escape restriction with no such ratio. No new Lean claim.

## 1. An elementary interval-reserve lemma

Let L >= 3 be an actual baseline cycle length. Each independent term i has actual chosen price p_i, and may instead use p_i + x for x in {0} union [a_i,b_i], where a_i,b_i are integers, 0 <= a_i <= b_i and b_i >= 2a_i. Other actual alternatives may exist. Fixed edges can be included as a_i=b_i=0 or in the fixed part of L. Suppose **every** independent choice produces a length missing all powers of two >= 4.

Choose an index e with width W_e=b_e-a_e such that a_j <= W_e for every j != e. Write Q for the least dyadic strictly above L+a_e. Then, because the reserve's whole interval is available,

  L+a_e >= Q/2+1,   L+b_e <= Q-1.

Here Q/2=2 is allowed. Put R=Q-L-b_e, a positive integer. The exact **one-reserve inequality** is

  sum_{j != e} b_j < R <= L + 2a_e - b_e - 2.                 (1)

First, if b_j >= R for some j != e, the two actual intervals may be added independently. Their summed lower length L+a_e+a_j <= L+b_e < Q and their upper length L+b_e+b_j >= Q; this gives Q, impossible. Thus all other b_j < R. In particular 2a_j <= b_j < R.

For completeness, if intervals [a_i,b_i] obey b_i >= 2a_i, T >= 2 max a_i and sum b_i >= T, the independent sum of {0} union these intervals contains T. If sum a_i <= T, use all intervals. Otherwise add intervals greedily until the sum of their lower endpoints first reaches T/2. The last lower endpoint is at most T/2, so the selected lower sum is at most T and the upper sum is at least T. Apply this with T=R to the nonreserve terms. A sum of upper endpoints >= R would give an exact shift R, which with the reserve's upper endpoint gives Q. The last inequality in (1) follows from Q <= 2(L+a_e-1). This proof uses actual independent choices, not fractional ranges.

Define U=L+sum_i b_i and J=Q-U. Equation (1) implies J >= 1. Keeping e available in its full interval, keeping other terms at their selected upper prices p_j+b_j, and independently making a further positive aggregate change F in the other terms gives the entire interval [U-W_e+F,U+F]. Thus **every** F in [J,J+W_e] is forbidden.

For each j != e, start at p_j+b_j in its *full* actual menu and move upward through successive gaps of at most W_e+1. Let v_j be the final price reachable this way. Then

  sum_{j != e} (v_j-p_j-b_j) < J.                             (2)

Indeed, move along the increasing chains one coordinate at a time. If the total possible increase reached J, its first crossing of J would overshoot by at most W_e, giving a forbidden F. If a menu continues beyond v_j, its next gap is at least W_e+2. The reserve is never reused as one of these increasing coordinates. The initial intervals need not contain every actual intermediate price, and the actual menus may be arbitrarily wide.

## 2. Apply the reserve to actual cycles using true minimum prices

In an opened rigid logical atom below the actual one-defect minimum, every simple logical cycle has independent real private slot realizations and misses powers of two. On one such cycle let B be the number of bare edges, m >= 1 the number of nonbare slots, k=B+m. For each nonbare slot let p_i be its true minimum price and choose a weak interval [l_i,2l_i+1] in its actual through menu. Set a_i=l_i-p_i >= 0, b_i=2l_i+1-p_i=p_i+2a_i+1, W_i=l_i+1. Then L=B+sum p_i is the true minimum cycle length, at least 3. The baseline is physical, and any price choices in separate slots lift to actual simple cycles.

Take e having greatest l_i. This gives a_j <= l_j-1 < W_e, so the reserve lemma applies. In fact any e with W_e >= max_{j != e} a_j is eligible. Set

  H=B-m-2 sum_{i != e} a_i,
  delta=L+a_e-Q/2.

All selected upper endpoints together give U=B+sum_i (2l_i+1). The exact residual identity is

  U=2(L+a_e)-H,   J=Q-U=H-2 delta >= 1,   delta >= 1.

Hence

  2 sum_{i != e} (l_i-p_i)
    + sum_{i != e} (v_i-(2l_i+1)) <= B-m-3.                   (3)

In particular B>=m+3, and all nonreserve prices have the first-connected-component bound

  v_i <= 2p_i+1+B-m-3 = 2p_i+B-m-2.                          (4)

The component in question is the *initial* component of the actual menu at threshold W_e+1, not just an upper tail: all prices from p_i to l_i have successive gaps <= l_i-p_i <= W_e, and all actual integers through 2l_i+1 are present. Therefore (2) defines its upper endpoint exactly.

For each nonescaping nonreserve slot (v_i is its true maximum P_i), the full surplus P_i-2p_i-1 is nonnegative and paid by (3). If the full true charged margin P_i-2p_i >= gamma P_i-(1+gamma) is separately licensed, with fixed gamma>0, then

  gamma sum_{nonescaping i != e} P_i
     <= B-m-3 + (2+gamma) #(nonescaping i != e).

Thus smooth initial components pay the full maxima on a linear combinatorial budget, even without a relative gap hypothesis. Escaped prices are deliberately not counted as paid. This conditional margin calculation uses actual maxima exclusively on the nonescaping slots.

## 3. The same single exception throughout an entire opened atom

Let M bound the logical circumference of a particular opened **2-connected simple** atom. In a rigid opening this connectivity follows from the original 3-connectivity before dropping the marker. Every pair of distinct edges of a 2-connected graph belongs to a common simple cycle, by subdividing the two edges and using the common-cycle characterization of 2-connectivity.

Choose the same weak interval for each real nonbare slot throughout the atom, and fix **one** global index e of largest l. This choice is independent of the circuit; W_*=l_e+1. For any other nonbare f, put f and e on a common circuit, whose length k<=M and whose nonbare count m>=2. Applying (3) on that circuit yields

  2(l_f-p_f)+(v_f-(2l_f+1)) <= k-2m-3 <= M-7,

or equivalently

  0 <= 2(l_f-p_f) <= M-7,
  v_f <= 2p_f+M-6.                                             (5)

Here v_f is its initial price-component upper endpoint allowing gaps <= W_*+1 throughout. If the complete actual menu goes further, its first gap after v_f is >=W_*+2. Thus at most one nonbare edge in the whole atom can have its chosen weak lower endpoint more than (M-7)/2 above its true minimum, **even before a relative gap cap is established**. The estimate is vacuous when there is only one nonbare edge; if M<7 there cannot be two nonbare edges. No degree bound is used.

A stronger dominance observation: if that exceptional edge has displacement a_e>(M-7)/2, every other weak width W_f must be strictly below a_e. Otherwise f can serve as reserve on their common circuit: a_e is globally greatest by (5), and W_f>=a_e covers every other lower shift. Equation (3) would then bound 2a_e by M-7, a contradiction. We may choose maximum qualifying weak lower endpoints if desired; there is no requirement that the chosen interval reach the true maximum.

In particular, after fixing the one globally designated slot, each other menu has an exact initial component terminating at a price at most twice its true minimum plus M-6. It either ends there completely, or its very next absolute gap is larger than the widest designated weak interval in the atom (plus one). This isolates the surviving gap regime without asserting a fixed ratio. With Mabel's charged margin licensed, a nonescaping such slot satisfies gamma P_f <= M-5+gamma. The latter estimate does not apply to escaped tails.

## 4. Thin crossing witnesses with arbitrary actual selected prices

For the contextual replacement obstruction of Pass 388, suppose a new local price b in a hole a_-<b<a_+ would give b+c=D (a dyadic) with the **actual** outside return c. Let d_-=b-a_-, d_+=a_+-b, g=d_-+d_+, L=D-d_-=a_-+c, L'=L+g=a_++c. Both old cycles are dyadic-free. All choices in independent slots on that actual outside return remain physical.

Choose a weak interval [l_i,2l_i+1] for each such exterior slot, whose actual selected price is p_i, not necessarily its minimum.

* Low selected p_i<l_i: positive shifts include {0} union [a_i,b_i] with a_i=l_i-p_i and b_i=2a_i+p_i+1.
* Inside l_i<=p_i<=2l_i+1: positive shifts include [0,b_i], b_i=2l_i+1-p_i. At either endpoint at least one unit shift is available.
* High selected p_i>2l_i+1: negative magnitudes include [d_i,d_i+w_i], where d_i=p_i-(2l_i+1)>0 and w_i=l_i+1>=2. For the positive test use a_i=b_i=0.

Pick any low selected e with greatest a_i, if one exists. The reserve lemma applies to all exterior terms with these positive choices, but base L includes the old *local* price a_- and any fixed edges. As b_e=2a_e+p_e+1, (1) gives

  sum_{i != e} b_i <= L-p_e-4.

All high selected weak upper endpoints are below their already selected p_i. Hence the total chosen weak upper endpoints outside the reserve are bounded by c+L-2p_e-4. If no low selected term exists, the positive inside shifts together give a contiguous interval from L, and their total is less than the next-power gap <= L-2. Thus the total upper endpoints excluding at most **one** exterior slot are bounded on the actual old cycle scale. No logarithmic omission is needed.

The forbidden increment interval [J,J+W_e] also applies to raising the local old price a_- to a_+. Thus either g<J, or g>J+W_e. If g<=W_e, then same-phase g<J is forced, and the entire prefix-gain budget (2) is reduced to J-g by using L' as baseline. In particular g<J<=L-p_e-3. Large local separation cannot coexist with a huge nearby weak interval in a shared phase. A candidate replacement could still involve different physical cycles, different phase, or a large escaped tail.

There are further direct local budgets even without a reserve. A positive exact change d_- would close L to D. Apply the greedy interval lemma to low terms with a_i <= d_-/2 and inside terms (a_i=0). Their total b_i must be <d_-. For D>=8, a negative magnitude L'-D/2 would close the upper old length to the previous dyadic. The sum of upper negative magnitudes d_i+w_i for high terms with d_i<=w_i and 2d_i<=L'-D/2 must be less than L'-D/2. Far-high selected prices with d_i>w_i are not bounded by this latter calculation.

## 5. A signed scale-bank restriction even on a terminal witness

The local shift blockage +d_-, -d_+ also applies when the obstruction is a missing root price rather than a dyadic crossing (Pass 388). Here there need not be two old dyadic-free cycles, so sections 1-4 are not automatically licensed. The following argument only needs the signed shift blockage and actual independence.

For dyadic scale P, count low terms with a_i in [P,2P) and high terms with d_i in [P,2P). Two such positive interval choices, with optional zero, have a nonempty subset-sum interval [min a_i, b_1+b_2]. Their individual intervals overlap since starts lie in one scale and each upper is >=2a_i+2. The doubly selected interval overlaps the union since a_1+a_2<=max(2a_1,2a_2). The summed upper endpoint is >=4P+4. Two negative high terms used together have total lower magnitude in [2P,4P-2] and total width at least four. Consequently these four terms give signed shifts -1 and +1 (and zero), using actual independent choices. If r=min(d_-,d_+), r disjoint such groups would give a forbidden signed shift of magnitude r. Thus on each scale the smaller of the two populations is at most 2r-1.

The analogous cross-scale groups: if positive scale P<=negative scale Q, use 2Q/P positive terms at P and two negatives at Q. The nonempty positive subset-sum interval remains contiguous (the same overlap induction), with upper >=4Q+4 and lower <=2P-1. If P>Q, use one positive at P, adding negatives at Q greedily until the sum of their lower magnitudes first reaches its start a. This takes at most 2P/Q negatives and overshoots by less than 2Q<=P<=a; the positive interval extends past 2a and the negatives have spare width >=2. Again both signed unit shifts are available. Each disjoint such group consumes one unit of the forbidden-shift budget. With polynomial actual price bounds, there are only logarithmically many nonempty scales, but this is not a global graph bound.

## 6. Reproducibility, negative controls and next target

Run `node Pass391Control.js`; compare `Pass391Control.json`. It exercises the greedy target rule, equal- and cross-scale groups, exact circuit and two-old-cycle independent sumsets, reserve alternatives, the initial-component bound and both phases. No downloaded program was executed. Synthetic prices test arithmetic, not realizability of a physical graph.

There is an essential **negative control** for the tempting claim that escaping tails themselves are bounded in count by (5). For any m>=2 choose a power P>5m+1, B=P+1, and Y=8P-1. Each of m independent synthetic menus is {2,3,4,5,Y}, with designated interval [2,5]. Modulo Y, each sum of prices plus B lies in [B,B+5m], strictly between P and 2P. Powers of two modulo Y belong to {1,2,4,...,4P}. Thus no actual sum is a dyadic. All m slots can nevertheless have escaped tails (Y-5>4 dominates the local threshold). Choosing larger dyadic multiples in Y gives arbitrarily high such tails while maintaining this residue exclusion. These menus are not asserted to be physical bodies. In particular an argument that treats all tails as nonescaping, or declares that at most one full menu can be large, is invalid.

Next: use the physical child decomposition/fold comparison to rule out, charge, or bypass that escaped-tail regime. At a first escape above W_*+1, any representation of the lower endpoint in a private series sum has a nonmaximal coordinate, and every available next increase in such a coordinate must be at least the first gap; the large jump can therefore be followed into a constituent, rather than treated as a fictitious free menu. At a union over logical routes a new escape can instead originate at a new route minimum. The needed new result is to control those genuine jump origins across the return core, or adapt the regional proof without promoting a truncated menu to a real slot. Neither the unrestricted circumference M nor physical order is bounded here. No proof of (W), no counterexample to Erdős #64, and no final finite reduction is claimed.
