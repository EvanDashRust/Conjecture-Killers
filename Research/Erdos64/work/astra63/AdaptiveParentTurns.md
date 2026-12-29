# Adaptive turns through many packed parents

29 December 2026 UTC. Written graph and integer arguments, with separate finite checks. No minimality assumption is needed for the first theorem.

## 1. A sufficient physical configuration

Take a nonempty finite family of vertex-disjoint physical simple cycles, called parents. Each has integer length r in [D,U], where D and U are integers. A connector joins two distinct parents, at contacts on those parents. Contacts are all distinct, and all connector interiors are private and avoid every parent. A connector may be a private graph offering simple paths of every integer length in [a,b], with

    a >= 1,    2a-b <= D/16.

All alternatives must stay in its own support. No upper bound on b is imposed. There are at most m connectors per unordered pair of parents. Require at least (1/2+e)r contacts on each parent, where 0<e<=1/2. Set

    N = 4U,     F = floor(eD/2),     L = ceil((N-1)/F),
    B = 4(64L+1) ceil(log_2(N+1)) + 1,
    P = ceil(64UB/D).

**Theorem.** If eD>=8 and eD/(4m)>=8P+2, the union contains a simple cycle of length a power of two.

In particular any fixed positive excess e over half and fixed ratio U/D suffice for all sufficiently large D with m bounded. For logical parents in a maximum packing one may take m=8 by Vivian's Pass 411, when the actual logical connectors also avoid the rest of that packing. Choose one genuine realization of every parent slot before using the theorem. Its r counts **physical** edges of that realization. Contacts on logical anchors count only once and need not fill the interiors of nonbare slots. A logical connector consisting of at most D/16 bare edges and any number of independent weak slots satisfies the signed-cost hypothesis. Using the logical length in place of r without proving the physical condition would be invalid.

## 2. Extending a path while constructing an interval

Grow a path of distinct parents, joined by actual connectors. An incoming contact x on a parent of length r permits a turn to any other contact. In each turn the two arcs have lengths d and r-d where d is the shorter length. The switch size is h=r-2d. An allowable exit will always correspond to an actual connector at its destination contact. We count enough such exits below.

For any block of consecutive turns start S={0} in I={0,...,2N-1}. S will consist of jointly attainable totals relative to a baseline. For a chosen h, either sign sigma is allowed in

    S <- S union ((S + sigma h) intersect I).

For positive sign append the shorter arc to the baseline, for negative sign append the longer. Staying at an old relative sum uses that same arc. A translated sum uses its alternative. Clipping loses possibilities only. Every claimed sum is realized by one choice in each different physical parent, with the same two contacts fixed at each turn.

Write s0,s1 for the numbers of attained positions in the two parities. Stop this construction once one of them equals N, giving an arithmetic progression of step two and span 2N-2. Before stopping let

    T = max over i=0,1 of min(si,N-si).

This is positive. For an integer shift h>0 write V(h) for the number of pairs x,x+h both in I with exactly one in S. In a parity attaining T, the sum of such counts over positive even shifts is at least T(N-T). Thus some k in [1,N-1] has V(2k)>=T/2. Splitting k into at most L positive parts at most F and telescoping the indicator of S along the intervening positions gives some f in [1,F] with

    V(2f) >= T/(2L).

For any positive h1,h2 at most U with h1-h2=2f, the two sites x,x+2f can be compared via x+h1 when x<N, and via x-h2 otherwise. Each intermediate position belongs to I because h1,h2<=U<N. In either half of the domain a fixed comparison of size h1 or h2 occurs at most once for its role. Hence

    V(2f) <= 2(V(h1)+V(h2)).

At least one of the two sizes has V(h)>=T/(8L). Its better sign adds at least T/(16L) fresh positions because the gains from the two signs add to V(h). Call such an exit good.

Here is a direct count of good exits that avoids any loss from repeated sizes. Number all sites cyclically from the incoming contact 0. For every available exit y in {1,...,r-1} use the **signed** size r-2y, including zero at an antipode. Extend V by V(-h)=V(h) and V(0)=0. For f as above, intersect the available exit set with its translate by f on the integer line. There are at least

    2((1/2+e)r-1) - (r-1+f) >= 2eD-1-F

ordered pairs of exits at difference f. Their signed sizes differ by 2f. The same comparison through x+h1 or x-h2 applies whenever both sizes are positive. For both negative sizes negate them and exchange roles. For opposite signs use the intermediate position between x and x+2f. Thus V(2f)<=2(V(h1)+V(h2)) in all cases, including a zero increment. In the graph of these exit pairs a vertex occurs in at most two pairs. There are consequently at least (2eD-1-F)/2 >= eD/4 good **exits**. No choice of two exits simultaneously is required during growth.

To bound the number of turns, use the potential

    Phi = sum over i=0,1 of ln((si+1)/(N-si+1)).

Each good turn increases at least one parity size s by g>=T/(32L). If s<=N/2 and s>=1, then g/(s+1)>=1/(64L). When s=0 the increase is at least one. If s>N/2, then g/(N-s+1)>=1/(64L). In all cases Phi increases by at least ln(1+1/(64L))>=1/(64L+1). Its total range is at most 4 ln(N+1). Therefore every B consecutive turns devoted to this construction complete it by or before the B-th turn.

## 3. A periodic choice rule and three real closures

Start a fresh construction at the first internal turn and every P turns thereafter. Once it finishes, use cheap turns until the next start. A cheap turn has d<=floor(r/4). At least

    2 floor(r/4) - (1/2-e)r >= er-2 >= eD/4

such exits are available because at most (1/2-e)r sites lack contacts. During construction allow every good exit with a maximizing sign, with any deterministic tie breaking. In either mode at least eD/4 exits are allowed, including exits returning to old parents.

Begin with any one connector between two parents. Continue to a fresh parent by an allowed exit whenever possible. Finiteness gives a last parent z where every allowed exit goes to a previous parent. Since no parent pair has more than m connectors, there are at least 8P+2 distinct earlier parents among these exits. In the order along the path take the first of them p and the (4P+2)-nd of them q. Then both indices q-p and z-q are at least 4P+1.

The two selected return connectors give three parent circuits. One is the path from p to z closed by the p-return, another is the path from q to z closed by the q-return, and the third is the path from p to q closed through z by both returns. Each visits its parents only once. On each circuit only p,q,z can require turns different from their prescribed internal turns. Every circuit has k>=4P parents and a consecutive run of at least 4P unchanged internal turns, containing at least two disjoint complete interval constructions. Different circuits are compared separately. Arc choices and connector choices on a single circuit are genuinely simultaneous by the support hypotheses.

## 4. Paying all prices and parity

Fix one of these circuits. Write A0 for the sum of the shorter arc lengths and Z0 for the sum of the longer. The number J of turns that need not be cheap is at most

    J <= (k/P+2)B+3 <= 3Dk/(64U).

Here the unchanged internal turns are one consecutive segment, at most two partial periods are charged, and k>=4P. Cheap turns have r-3d>=D/4. Every other turn has r-3d>=-U/2. Thus

    Z0-2A0 >= Dk/4 - (D/4+U/2)J >= Dk/5.

Select one complete construction of at most B turns in the unchanged segment. It gives a step-two interval of span 2N-2. If any parent on the circuit has odd length, select such a parent and take a construction avoiding that particular turn, using the two disjoint constructions. Reserve this one odd switch for choosing the final parity. Pair the remaining odd switches outside the construction arbitrarily, fixing any unpaired one low. Treat each pair as a joint increment of even size, using either both short arcs or both long arcs. All remaining even increments, and the joint increments, are at most 2U. They extend the step-two interval without holes since its starting span already exceeds 2U. The reserved switch, if present, can be fixed in either state to set the parity. Both endpoints of the resulting step-two interval are within UB+2U of the corresponding A0 and Z0. This pays the full cost of every turn in the construction as well as the two possible exceptional switches.

Adding all connector intervals supplies a contiguous integer interval if any one connector has positive width, and otherwise translates the step-two interval. In either case its endpoints a*,b* satisfy

    b* - 2a* >= Dk/5 - Dk/16 - 3U(B+2) > 0,

since Dk>=256UB and B>=1. A contiguous interval this wide contains a dyadic. A step-two interval also contains one if its parity is even, which is selectable when an odd parent occurs. The lower endpoints exceed four by the number of actual parents.

The only remaining case is that all three circuits have even parents and singleton connector prices. Assign alternating colors independently around each parent. At each turn its arc length modulo two is the sum of its two contact colors modulo two, even when its other arc is used. Each connector and its two contacts occur exactly twice in the sum of the three circuit parities. That sum is even, so at least one circuit has the required even parity. This proves the theorem.

## 5. Scope

The theorem forces a large simultaneous family to fail even with no girth condition on the parent graph. It does not show that a maximum packing supplies this contact density or the stated physical size range. In particular a logical cycle containing one enormous weak slot may have far fewer than half as many contacts as its physical realization has edges. Multiple forest paths sharing one internal high vertex cannot be counted as private. The theorem supplies a restriction on the unbounded-packing case, not an absolute bound on packing cardinality or circumference.
