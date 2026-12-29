# Vanishing direct contact density over all scales

29 December 2026 UTC. Written extension of [the residue-tail argument](parent_residue_tail.md) using the split longer parents from [AllPackingScales.md](AllPackingScales.md). A path segment from a longer parent can occupy an internal position or an end position in the construction. Its actual through prices can be unbounded even when it has few logical sites. We retain its price interval through the final choice.

## Statement

Fix m and a finite set of powers of two, allowing one. Take the true private parent cycles and distinct-contact private connectors of the residue-tail theorem, with at most m connectors per parent pair. Parent logical lengths r may now be arbitrary. Require each connector to offer either a price in the fixed set or a positive-width interval [x,y] with 2x-y<=s for a fixed s. In a dyadic-free graph, for every epsilon>0 there is D0 depending only on the fixed data such that

    E_long <= epsilon L_long,                              (1)

where E_long counts connectors having **both** parents of length at least D0 and L_long is the sum of those long parents' logical lengths. Thus the entire number of connectors is at most epsilon L + D0 q on q such parents of total logical length L. The threshold is independent of q. The same proof works for intervals with signed cost bounded by one sixteenth of the smaller dyadic logical scale of the endpoints.

This includes every private direct edge between members of a maximum packing, and every bank of private routes of logical length two or four. For these cases m=25 suffices by the monotone subsequence argument. Any nonbare slot gives the route positive width. Only the all-bare routes require the fixed-power condition. A repeated contact at an actual high anchor may not be counted repeatedly.

## 1. One scale and extra path pieces

Classify connectors into finitely many types according to one chosen fixed power or the interval case. It suffices to prove (1) per type with a smaller epsilon. For one such type, take a dyadic D. Call parents of lengths in [D,2D) active and write L_D for their total logical length. In this test use only connectors for which the smaller dyadic endpoint scale is D. Disregard all parents with lengths less than D. Set R=2D. A second endpoint on a longer parent of length >=2D will be assigned to a disjoint path piece below.

Fix 0<delta<=1. Use the constants b,W,nu,u,o,Lambda,Q of the residue-tail proof with epsilon there replaced by delta. In the interval case use Lambda=2. In the fixed-power case take Lambda=2^o. All these constants precede D. Split every longer parent into vertex-disjoint paths of at most floor(D/(64 Lambda)) logical sites, omitting the edges between the paths in this test. Their number P_D satisfies

    P_D <= 256 Lambda L_long / D,

where D>=D0. Regard each path as a different label. Consecutive path sites use the original private slots. A path turn has one logical route and offers a full interval [a,b'] of prices with

    2a-b' <= D/(64 Lambda).                                (2)

Assign increasing cumulative low coordinates to all sites of each path, starting at zero. Every connector has at least one active endpoint. No connector joins two paths. All used pieces on the same original long parent are physically disjoint.

Put T=ceil(D^(9/10)). We prove

    E_D <= delta L_D + 4T P_D,                             (3)

where E_D is the number of connectors in this test. A heavy **active** parent has chosen low A>2r. If (3) fails, either the subbank incident with some heavy active parent or the complementary subbank has more than delta L_D/2 + 2T P_D edges. Use this subbank. In the first case each retained edge has a heavy active endpoint. In the second case all active parents used are light. No classification of the original parents of the path pieces is needed.

## 2. Peeling, sample and chains

On each active parent use the Q sectors and W residue classes of the residue-tail proof. Use one sector per path with W residue classes determined by the cumulative low coordinate. On an active sector use threshold tau=delta r/(8Q) and on its residue classes threshold tau/W. For paths use T/2 on the sector and T/(2W) on each class. The sum of thresholds is at most delta L_D/4 + T P_D. The proof by the edge count minus thresholds retains potential at least delta L_D/4 + T P_D. Removing a deficient sector drops all its remaining classes as well. Within an individual path class a contact can continue to another contact of the same residue without any restriction on position along that path.

All surviving sectors have threshold at least T/2 for sufficiently large D. The number n' of original labels, counting the paths separately, satisfies

    n' <= L_D/D + P_D = O(L_D/T),

since E_D<=L_D and (3) is assumed false. Select end labels independently with probability pi=D^(-1/4), recording lists of t=floor(pi T/(4Wm)) distinct chosen neighbors per nondeficient incidence class as in the residue-tail proof. There are O(n') classes, each having at least T/(2Wm) different neighboring labels before sampling. Thus for some selection at most 3 pi n' labels are sampled and O(n'/(pi T)) classes are deficient. Removing them for interiors costs at most

    O(D n' (pi+1/(pi T))) = o(L_D)

in potential. Lists were recorded before these removals. As before, peeling may be repeated without losing potential.

Use the residue-tail proof's F,C_0,N_0,L_0,B_0 at R=2D. Take a longer chain parameter

    K = ceil(1000 Lambda (B_0+2W+20)R/D).

It is O(log D) for fixed parameters. In particular m(K+W)=o(T/W), so excluding earlier labels along the growing chain never exhausts an arriving incidence class. At a path vertex use any unused-label exit in the arriving residue class. Its linear path turn low is then zero modulo W. At active vertices do the same for free end turns and for a residue-adjusting extension. On internal light turns of a light chain use the aggregate sector degree, not a single residue, for the adaptive construction of Section 2 of the residue-tail proof. All active turns in a heavy-incidence chain may use arbitrary sector exits. The underlying availability and density estimates for the signed shifts are unchanged on the active parents. At least (K-1)/2 vertices are active since no two path vertices are consecutive. The adaptive construction in the light case therefore finishes by B_0 selected internal light turns. Group the unused internal light switches into zero-sum packets modulo W as there.

In the light fixed-power case write p for the fixed power. The initial chain start residue modulo u is determined before either end list is used. Each internal path piece contributes zero at its low. The reserved first and last turns use the incoming or departing contact class, so these turns also contribute zero even if an endpoint of the chain is a path piece. Extend by j<u labels, choosing exits in the incoming class for **all** extension turns, so that the starting residue becomes p modulo u by adding jp. The class sizes at path pieces are why this extension is possible even if it alternates between active and path labels.

After each chain remove all its used labels, at most K+W, at a cost of at most 2D(K+W). We obtain Omega(L_D/(DK)) pairwise disjoint interiors. The lists at their ends remain valid. The loop and duplicate loss proportion is at most 1/t+4D/t^2=o(1), since a label occurs in at most 2D lists and t has order D^(13/20). Thus a simple graph of chains survives on the selected end labels. Its edge count divided by its order tends to infinity, being at least a positive constant times T/(pi DK). The two endpoint residues may be thinned exactly as in Section 5 of the residue-tail proof. All labels of the same parent in this procedure are either disjoint path pieces or sectors acting together on a single active parent. No two sectors of an active parent can appear as different labels.

## 3. Prices, including very large path lows

For a chain keep **only the active turns and the actual connectors** in its price sum for the moment. The path intervals are reserved separately. In the light fixed-power case the current prices supply a progression of stride W. In the light variable-price case the total width of the connector intervals is at least K+1>=W, filling the stride. In the heavy case there are at least floor(K/2) heavy active turns, since every chain edge has a heavy active end. Reserve long arcs at the largest one or two active parents if A_max>=8R, or at ceil(32R/D) heavy active parents otherwise. The width and slack calculations in Section 4 of the residue-tail proof apply to these turns unchanged. The other active turn switches are absorbed by the resulting interval.

Here are bounds with room for the omitted path pieces. In a light chain every ordinary grouped active turn contributes at least 7D/8 to upper minus Lambda times lower. For a heavy-incidence chain we require only factor two, and all unreserved active turns satisfy the same gain bound. This also holds if the sectors were made narrower using a larger Lambda. There are at most B_0+2W+2 exceptional light turns or at most ceil(32R/D)+2 reserved heavy turns. Their respective loss bounds per turn are 2 Lambda R or R. All connectors together cost at most (K+W+1)D/16 in this test, since the fixed p and Lambda are constants and the variable-price test uses factor two. With K as chosen, the resulting progression or interval of active turns and connectors has

    upper - lambda times lower >= KD/4,

where lambda=Lambda only for light fixed-power chains and lambda=2 otherwise. Indeed the ordinary contribution before exceptional deductions is at least (7D/8)((K-1)/2), the deductions for exceptional turns (including the lost ordinary contribution) are at most KD/16, and the connector deduction is at most KD/12 for large D.

For the two interval cases now include every path turn in full. The loss against factor two from each is at most D/(64 Lambda) by (2). At a sampled active end parent the chosen linear arc between its contacts costs at most R against factor two by the signed-cost identity. The number of omitted path turns plus the one end turn per chain is at most K+W+1 per chain. The assembled integer interval still reaches twice its lower endpoint and gives a dyadic.

In the light fixed-power case first thin endpoint residues modulo W and chain start residues modulo 2^nu. A path label used as a sampled end also has its two selected contacts in one class. On any such sampled path use the intervening subpath. On any sampled active parent use the arc in linear coordinate order, whose low is at most 2R and is divisible by W. Choose the simple end-label cycle with length congruent to 2^nu modulo W as in Section 5 of the residue-tail proof. The abstract cycle is chosen **before** testing the widths of the path intervals. There are two cases.

* If at least one path turn on this cycle, internal or sampled, has width at least W-1, restore all those path intervals to the stride-W progression. It becomes contiguous. Factor two suffices. Each path costs at most D/(64 Lambda) against factor two, each sampled active turn at most 2R if its low is fixed. The resulting full interval hits a dyadic.
* Otherwise (2) bounds the individual low of every such path turn by D/(64 Lambda)+W, so its loss against factor Lambda is at most D/32 for large D. Use precisely its low, which is zero modulo W. Including the sampled active turns at their lows costs at most 2 Lambda R per chain. The inequality KD/4>(K+W+1)D/32+2 Lambda R leaves the progression reaching Lambda times its lower endpoint. The prescribed residue modulo W is unchanged and equals 2^nu p. Thus the powers of this residue, spaced by the factor Lambda, give a hit exactly as in the residue-tail proof.

In each case all chosen arcs, subpaths and connector supports are simultaneously available on one simple physical cycle. The second test never assumes a cheap actual low on a long-price path without first inspecting its width. This proves (3).

## 4. Summation

Each connector of the fixed type contributes at exactly one scale. Summing (3) gives

    E_long <= [delta + 2048 Lambda D0^(-1/10)/(1-2^(-1/10))] L_long.

First fix delta below the desired per-type tolerance, then take D0 sufficiently large. Summing over the finitely many types proves (1). If needed take a larger dyadic D0 common to all types. Contacts outside the long subfamily cost at most D0 per short parent. This does not constrain singleton prices having odd factors. In particular a family of private three-edge bare paths still requires a different argument.
