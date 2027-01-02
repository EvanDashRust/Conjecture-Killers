# Pass 965 — Leviathan: a largest-class ceiling would already control the replacement cost of every private arm

The local copied-pole test of Pass964 requires genuine vertex slack. Large physical order alone does not guarantee that the arm is expensive relative to its terminal maximum. Here we obtain that slack from the **largest actual series class in the true H**, instead of assuming the private arm itself is a maximal-class component. The result is useful in the strongest bounded-bank strategy where the growing class under attack is globally largest and its bank is a fixed fraction of that class. It does not silently assume that an arbitrary thin-ball corridor supplies such a largest class.

## 1. Global maximum class parameter and true two-pole arms

Let K be the largest number of real physical edges in a two-edge-cut series class of the true vertex-minimal one-defect H. If there is no nontrivial series class, use K=1. The intended target remains a graph-independent absolute ceiling on K, not a bound in terms of this same unknown K.

Take any actual strict-order full-star two-terminal region A in H, with two distinct true ports of degree two inside its test, all internal ordinary sites full and no global defect inside it. Require its real exterior bypass and ordinary through completion, so its block tree is a single serial chain: any off-chain attached piece containing ordinary sites would disconnect H at its joint. In particular this includes the actual ordinary poles extracted from the private arms in Pass964, because pruning degree-one leaves promotes their original neighbors, and all other interiors retain their original H-stars. The removed terminal edges belong to the exterior of this new actual region. We count the order w of this pole and the true terminal maximum p. Ports of degree two exclude leading/trailing bridges (a port with a leading bridge has degree one inside the region).

With g nonbridge blocks, f identifications of consecutive ports and j real joining edges as in Pass815, g-1=f+j. Consecutive bridges cannot occur in this full-star ordinary chain (their common ordinary site would be globally bivalent). All actual bridges of this chain are members of a **single genuine series class in H**, not necessarily the original class from which the remote receiver arose. Indeed deleting two bridges cuts off the interior between them, since all internal H-stars are retained; equivalently a simple cycle using any one bridge must traverse the chain and use all of them. Therefore

    j <= K.                                                     (1)

If there is only one nonbridge block the subsequent argument is immediate. We do not claim that the maximal class of the local arm has length exactly j, or that it is the original ring class.

## 2. An actual chain cannot have linear block count at orders much larger than K

Fix alpha>0. If g>=alpha*w, the precise finite-test ordinary corridor comparison of Pass815 applies: f<=C_alpha(U+1) for large w, with U the largest individual block maximum, and U=o(w) uniformly in such true ordinary corridors. Here each block has both terminals bivalent and full internal stars by the strict-order comparison in Pass815. We explicitly use its uniform qualitative input, not the disputed quantitative bound of Pass804.

For sufficiently large w (threshold depending only on alpha and that input), f+1<=alpha*w/2. Thus

    j=g-1-f>=alpha*w/2.

By (1), w<=2K/alpha. This yields for **all** such actual full arms, including the bounded preliminary orders, a uniform bound

    g <= alpha*w + A_alpha(K+1).                               (2)

Indeed if g<alpha*w we are done; otherwise outside the preliminary threshold g<=w<=2K/alpha, and the finitely bounded preliminary orders are covered by enlarging A_alpha. The argument applies to a local nonmaximal ordinary corridor, not just the maximal-class physical components treated by Pass816. The only new quantity paid by it is the actual largest genuine series class.

The finite-test weak physical path coverage estimate of Pass806/808, in the same block-chain form as Pass816 §2, gives for every fixed eta>0

    p+1 <= eta*w + C_eta(5+g).

Substitute (2), choosing eta and then alpha sufficiently small after fixing any prescribed epsilon>0. We obtain an actual graph-independent family of constants B_epsilon such that

    p <= epsilon*w + B_epsilon(K+1).                          (3)

The constants do not depend on the unknown order N, on the arm's detour ratio, or on which true class supplied it. In particular along any sequence of such arms with p/(K+1) growing without bound,

    w/p -> infinity.                                           (4)

This follows for every fixed epsilon separately; the constants are not assumed uniform as epsilon goes to zero. This is conditional only on the same uniform finite-test path and identification inputs as Pass815/816, not on the desired BC-STRONG theorem. If the arm contains the original defect, lacks its full true stars, or its ordinary block chain/actual exterior bypass is missing, it is not covered by this argument.

## 3. Actual inexpensive donors now give an entire spectrum resistance test

Fix a genuine ordinary physical pole P_* with charged extremal prices a_*,b_* and physical order s, all fixed independent of the growing sequence (for example a recurrent bounded-order bank piece). Write rho=b_*/a_*. In a sequence of arms covered by (4), the local copied-pole comparison of Pass964 has automatic strict vertex slack for any real complete interval [L,U] in the original arm proper menu: choose r=max(1,ceil((L-1)/a_*)). Since L<=p, r*s=O_{P_*}(p)=o(w), using the actual pruned or unpruned region order as appropriate. If one pruned terminal leaf at either end, this changes the true terminal price and order by at most two, so use the correct real menu of the chosen test and retain those fixed flanks if replacing the original arm. The local exact replacement does **not** require altering the exterior ring bank.

Thus for sufficiently large members of the sequence every actual complete interval obeys

    U < 1+b_* max(1,ceil((L-1)/a_*))
      <= rho*(L-1)+b_*+1.                                    (5)

This excludes any complete interval whose relative spread is greater than the fixed donor ratio by a fixed margin and whose L grows, regardless of the original private arm maximum or its order. It also applies to the interval produced by any independently justified signed-price theorem on the full arm. There is no claim that consecutive options with gaps>1 form a full interval (unlike the genuine bank absorption in Pass817), and no claim a donor of ratio arbitrarily close two exists. A fragmented arm or uniformly thin intervals may satisfy (5) despite huge maximum. A growing donor from another private arm also cannot be substituted in (5) without an actual order comparison; only fixed donors give automatic vertex slack.

## 4. The largest bounded-bank class and the remaining possibilities

Suppose the initial class under attack really is a globally largest one of length K, with a bounded-order ordinary bank supplying width W>=cK for fixed c>0. At any private-leaf decomposition of Pass963 in which the resulting full q-free arms have true minima at least c'W, an unbounded local detour ratio P_i/d_i forces P_i/(K+1) to diverge. Pruning leaf contacts as in Pass964 preserves this condition. Hence such arms must obey the full local interval resistance (5) for each fixed actual donor. In particular an unbounded-ratio private arm is not permitted to purchase broad full clusters cheaply merely by moving far from the original thin ball. Conversely if no arm order dwarfs K, every arm with d_i>=c'W is of bounded ratio. In the compact-core multiple-private-arm branch of Pass963 this invokes the previously proved signed contradiction. These alternatives are restricted hypotheses and keep the true relative h_x-H0/2 guard of that pass.

For BC-WEAK a bounded-order bank linear in a near-linear ball radius is known in some actual class, but that original class need not be largest in H. We therefore retain K rather than replacing it with that smaller class length. An attempted proof that simply chooses the initial corridor class as largest would have a gap. The arbitrary-series-class and bounded-bank largest-class alternatives remain logically separate.

The obstruction (5) is a new global-to-local cost transfer, not an absolute ceiling. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass965.js) and [receipt](check_pass965.txt) enumerate true bridge-series membership on physical chain fixtures and check the exact slack algebra and integer copying cap. The artificial degree-two blocks do not verify the guarded analytic input or true-minimum assumption.
