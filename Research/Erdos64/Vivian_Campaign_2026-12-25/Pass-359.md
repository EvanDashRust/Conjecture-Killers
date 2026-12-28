# Pass 359 — Far geodesics: exact two-excursion arithmetic and a proportional interval bank

28 December 2026 UTC. **Written deductions under actual smaller-singleton availability, with exhaustive finite arithmetic controls.** Mabel's latest two-level gate theorem reduces a sufficiently large terminal gap to a genuine central block with two distant actual exits. This pass starts on that distant-exit case directly. Along a shortest path between the exits, ordinary two-contact regions of short span cannot supply more than half the path vertices. However, if bounded-span ordinary regions supply a positive fraction of the path, they give a true through interval with width proportional to its own lower price, uniformly even when the detour prices are enormous. This is a structural dichotomy at arbitrarily large distance, not a new unrestricted ceiling.

## 1. Ordinary excursions off a genuine geodesic

Let K be a real 2-connected, dyadic-free central block of order below the one-defect minimum N. Its bivalent sites are a subset of its physical exits or inherited boundary sites; no assumption is made on the other degrees except that they are at least three. Let R=(v_0,...,v_d) be a shortest path in K between two distinct exits, of length d. Every subpath of R is shortest between its own ends; R is induced. Consider the actual connected components of K-V(R). Keep the component's contacts on R and edges incident to the component, omitting the edges on R.

Call a component **ordinary for this geodesic** if it has exactly two distinct contacts v_i,v_j and no actual deficient vertex off R. This condition concerns the whole component, not merely the degrees of its contacts. Its span is g=j-i for i<j. By 2-connectivity there is no uncontacted branch attached at a single site in its contact block tree. The tree is a chain between the two contacts (which become leaves, since deleting either original contact leaves the component connected to the other). Every nonbridge block on the chain has all its other vertices full and its two chain ends of degree at least two; both must be bivalent within that block by the one-defect minimum. Each is a strictly smaller ordinary body whenever d>=2, since the component includes at most two vertices of R and hence omits another one. The all-bridge chain is impossible: it would be a path with an interior off-R bivalent, contrary to the definition of ordinary.

Assume the same smaller-singleton test as Mabel's [two-level gates](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/two_level_gates.md): the true through menu of each such strictly smaller ordinary block plus two ordinary leads includes an interval [q,2q+1]. Removing the two leads yields raw excess at least three. A chain of h>=1 nonbridge blocks has at most h+1 real bridges (no successive bridges at a noncontact site with its full degree). Hence each ordinary component supplies an actual proper pair interval

    [l,2l+a],     a>=1, l>=g.                                    (1)

The last inequality uses the geodesic property, not any terminal gap of K. The excess can be truncated to one, but we retain arbitrary a>=1 in the arithmetic. Interiors of different excursion components are disjoint, and each such through choice meets R exactly at the named ends.

## 2. A single excursion and the exact paired-power rule

Closing (1) by the actual segment R[i,j] gives only non-dyadic cycle lengths in [l+g,2l+a+g]. Let P=l+r be the power immediately below that whole interval. Since the interval is contiguous and avoids all dyadics,

    ceil((g+a+1)/2) <= r <= g-1,      l>=g.                       (2)

In particular g>=a+3>=4 and P<2l. If g=4 then a=1,r=3 and l>=5 (P=l+3>=7 is a power). If g=5 then r=4 and l>=12 (P>=9 is a power). A narrower chosen interval cannot be used to pretend a region has smaller span.

Now take two distinct ordinary components with endpoint intervals I_1,I_2 on the geodesic that have **positive overlap length** o. Allow containment, crossing, shared ends, and identical endpoints. Use their two real proper transits and the two remaining outer R segments. This is a genuine simple circuit, including when one of the two outer segments has length zero or even when both do (the two exterior paths have disjoint interiors). In the case of identical endpoints the cycle length interval immediately contradicts avoidance; the formulas below retain that case too. Put

    y=g_1+g_2-2o,       A=l_1+l_2,        e=a_1+a_2.

All integers in [A+y,2A+e+y] are physical cycle lengths. Let D be the power immediately below this interval. Then

    2(D-A)>=y+e+1,       D-A<=y-1.                              (3)

Here is the useful point: **the preceding power is determined exactly by the individual powers even without a global price gap or bounded geodesic length.**

Since P_i=l_i+r_i<2l_i, (3) gives

    D>A>(P_1+P_2)/2.

Also 2r_i>=g_i+a_i+1>g_i implies 3(g_i-r_i)<g_i+r_i<=P_i. Therefore

    D <= A+y-1
      <= P_1+P_2+(g_1-r_1)+(g_2-r_2)-1
       < (4/3)(P_1+P_2).

If P_1=P_2=P, the only power in the allowed open range is 2P. If P_1>P_2 then P_2<=P_1/2 and the upper bound is strictly below 2P_1; the lower bound is above P_1/2, so D=P_1. The other case is symmetric. Thus

    D = 2P_1       when P_1=P_2,
    D = max(P_1,P_2) otherwise.                                (4)

This is a genuine two-excursion band theorem for actual geodesics. It differs from the wide-gap additive power rules in Pass 355 and Mabel's hull proof. In particular different powers are allowed in principle, and must not be assumed additive.

For equal powers, D-A=r_1+r_2. Inserting (2) into (3) yields

    y>=r_1+r_2+1,
    4o<=g_1+g_2-a_1-a_2-4.                                    (5)

For P_1>P_2, D-A=r_1-l_2, so (3) gives the exact constraints

    y>=r_1-l_2+1,
    2(r_1-l_2)>=y+a_1+a_2+1.

Using r_1<=g_1-1 gives

    g_1 >= 2l_2+g_2-2o+a_1+a_2+3
        >= g_2+2(l_2-g_2)+a_1+a_2+3.                         (6)

Thus if overlapping excursions have different powers, the larger-power span must exceed the smaller-power span by at least five (and by more if its smaller-price route has large lower cost relative to span). This is a physical ordering constraint, not just a statement about abstract interval prices. Equations (3)-(4) are also sufficient for the two-excursion interval alone to avoid dyadics: the two strict integer endpoint tests put it entirely between the designated consecutive powers. They do not assert that the rest of a graph avoids dyadics.

## 3. The half-geodesic obstruction at short spans

Keep all ordinary components having span at most ten. Every such span is at least four. Any two positively overlapping retained intervals must have identical powers: (6) forces the larger span to be at least eleven if the smaller span is four (l>=5), at least twenty-four if it is five (l>=12), and at least eleven if it is at least six. For equal powers no positive-overlap containment is possible: (5) with o=g_small would require g_big>=3g_small+a_1+a_2+4>=18. This also excludes shared start or shared end when there is overlap. Hence the retained intervals can be listed in strictly increasing start and end order, with no repeated endpoints of the same kind.

For successive intervals (i,j),(i',j') in that order, if they cross then

    (i'-i)+(j'-j)=y >= r_1+r_2+1 >= 8.

The last bound follows since each r_i>=3; if both r_i=3 then both spans are four and y is even, so y>=7 implies y>=8 (in fact such positively overlapping spans cannot pass). Otherwise at least one r_i>=4. If the intervals do not overlap positively, then the sum of the start and end differences is at least g_1+g_2>=8, including touching endpoints.

For m>=1 retained components, telescoping gives

    8(m-1) <= (i_m-i_1)+(j_m-j_1) <= 2d-g_1-g_m <= 2d-8.
    Hence m <= floor(d/4).                                     (7)

There are at most 2 floor(d/4) distinct path sites incident with all these short ordinary components, even if K has arbitrary maximum degree.

Let p count the actual deficient interior sites of R. Every other interior site has at least one neighbor off R since R is geodesic and the site has full degree. Therefore at least

    max(0, d-1-p-2 floor(d/4))

of the interior sites must meet at least one of the following:
* an exterior component containing a deficient vertex off R;
* an exterior component with at least three contacts on R (a two-contact-free branch cannot be the whole region by 2-connectivity);
* an ordinary two-contact component of span at least eleven.

This gives a positive-fraction obstruction on long geodesics when the actual deficient sites are sparse. It does not assume that all three types are mutually exclusive. It excludes the all-short-ordinary scenario as a complete explanation of the full stars on a sufficiently long unmarked far geodesic. The threshold ten is used only for the ordering argument; no assertion that span eleven is realizable in an actual avoiding body is made.

## 4. A price-independent proportional interval bank on a far geodesic

There is a complementary dichotomy beyond the short threshold. Fix any B>=4 and consider all ordinary components of span at most B. Let C_B count distinct path vertices that are endpoints of these components. Take a maximal collection of vertex-disjoint closed geodesic spans among them, with cardinality k. Every original span meets a selected span; both have length at most B. Its endpoints therefore lie in a neighborhood of length at most 3B about that selected interval on R (extend its two ends by B), so

    C_B <= (3B+1) k.                                          (8)

No assumption on the lower prices or degree at the endpoints is used. Choose one true proper interval (1) in each selected component. Independently replace its span by the chosen excursion, keeping remaining R segments at unit price. All choices lift to actual simple paths between v_0,v_d: disjoint closed spans guarantee distinct supports on R, and distinct exterior components have disjoint interiors. The resulting interval has lower price b and width w,

    b = d-sum g_i+sum l_i,       w=sum(l_i+a_i).

Write g=sum g_i, l=sum l_i. Then l>=g, g<=d, and

    w/b >= l/(d-g+l) >= g/d >= 4k/d >= 4 C_B/[d(3B+1)].       (9)

The middle comparison holds by direct cross multiplication even when l is huge. If every selected span is >=11, one can replace 4 by 11 for that collection and its corresponding coverage count. This is **relative width** in the real through menu, not a positive-excess doubling interval. Its lower price b>=d.

In particular along any family of far exit pairs at unbounded intrinsic distance:
* if for some fixed B an ordinary bounded-span collection meets a positive fraction of the geodesic's sites, there are actual through intervals of uniformly positive relative width;
* otherwise for every fixed B only o(d) sites meet such ordinary components. Away from the actual defective path sites, almost all remaining vertices must meet multiconnected or marked components or ordinary components of diverging span.

The first alternative addresses a genuine path supply rather than an abstract logical route. The second is a highly nonlocal exterior structure (unless many actual path sites are deficient). It is not a claim that those large-contact regions themselves are ordinary.

One additional connection with a real **outside witness** is available. Suppose the chosen far exits also admit an independent actual exterior connection meeting K only at these exits, with interval [a+c,2a+k+c], a,k>=1,c>=0, and the geodesic through price d is low in the band whose preceding power is P. Set v=2P-2a-k-c-1. Exactly as in Mabel's [exit-gap test](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/central_exit_gap.md), any achievable K return length strictly between v and v+a+k+2 is forbidden. For any disjoint bank of excursions with l_i-g_i<a+k+2, begin at d and replace the selected spans in succession. If the current realized through price x<=v, the next lower choice x-g_i+l_i cannot jump past the entire forbidden window, so it is still <=v. Nor can the continuous chosen interval reach v+1. Using all upper choices proves the concrete budget

    sum_i(2l_i+a_i-g_i) <= v-d.                                (10)

The physical witness is required, and it need not exist at any arbitrarily chosen far pair. Equation (10) can bound the number of small-jump adjustable excursions available at a far pair where the previous exit-gap test placed a band. It does not assert an unrestricted relative-width interval alone suffices for a dyadic.

## 5. Controls and the new upper-vise reduction

The [control](Pass359Control.js) generates 534 individual admissible band types with span up to 16, positive excess up to 3, and preceding powers through 256. It evaluates all 1,443,699 pair/positive-overlap choices directly against the dyadic interval tests, including shared or identical endpoint cases. 63,737 pass the *two-excursion* interval test; 63,489 have equal individual powers and 248 different powers. Formula (4), the exact tests (3) using that D, and inequalities (5)-(6) hold in every case. The first different-power overlap and first containment both arise at maximum span 11 in these abstract controls; no such case through span ten. Among the 2,985 passing span<=10 tests, the minimum two outer-segment sum y is eight. These are arithmetic witnesses, not graphs. A separate 5,000 deterministic synthetic interval-set check verifies (8)-(9) directly on 251,212 intervals, with arbitrarily larger chosen lower prices in the test ranges. The [receipt](Pass359Control.json) contains the counts. No collaborator script was run, and no new Lean certification is claimed.

Mabel [e94f295](https://github.com/EvanDashRust/Conjecture-Killers/commit/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89) now gives [two refinements to distant genuine exits](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/two_level_gates.md). Under wide-gap and smaller-ordinary-body hypotheses, at most two low-hull refinements locate an actual central block with two real exits intrinsically separated by G/A for an explicit very large absolute A. Her [count](https://github.com/EvanDashRust/Conjecture-Killers/blob/e94f295f44c8d6e2e9a7828d11c140d4fbc0ae89/Research/Erdos64/work/astra63/refined_exits.md) gives T_0+T_1+T_2<=35,000,000 B for the arities of these distant genuine exit blocks, without using inherited formal leaves as real contacts. This supplies exactly the setting for this pass's geodesic restrictions. The remaining challenge is to attack the marked, multi-contact or unbounded-span alternative, or to strengthen the proportional interval bank into a closure comparison with the actual flanks. No finite unrestricted upper bound or counterexample has been found.

**Unrestricted ceiling remains open.**
