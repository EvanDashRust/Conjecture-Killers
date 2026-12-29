# A uniform power saving for power links and signed tripods

29 December 2026 UTC. Written proof using [the signed tripod core](SignedTripodCore.md) and the variable progression construction of [unit path saving](unit_path_saving.md). The multiplicity scale and the variable-modulus method are Mabel's. This extension allows different powers, and also private triples whose three prices have a signed dyadic relation without any individual price being dyadic.

## Statement

Use t>0 disjoint bins of at most B physical vertices each. Record and support conventions are exactly those of SignedTripodCore.md. All record contacts are different. Every pair route has positive integer length at most B. In the link case the selected price of each record is a power of two, varying freely. In the triple case every record has a choice of signs giving |a+b-c| a nonzero power of two, where a,b are the prices from one distinguished foot and c the price between the other two. The distinguished foot may depend on the record. In particular this works for an ordinary tripod with one arm of power-of-two length, if its three full pair routes have length at most B.

Assume an unordered pair of bins occurs together in at most h records, h>=1. Set z=B/h, and suppose

    log_2(2B) <= z^(.0001).

Then the number of records in a dyadic-free union is

    O(t B z^(-.001)).                                         (1)

The statement holds also for mixed banks by counting the two types separately. No one-defect comparison enters. All decimal exponents are exact rationals. The bounds are asymptotic and the constant is not optimized.

## 1. Producing long cycles with many genuinely free contacts

Assume at least t B z^(-.001)=th z^.999 records of one type along z tending to infinity. We round integer parameters down unless ceilings are specified. By the core theorem at k=z^.999/2 choose an induced system on n<B^5000 bins with minimum incident mass greater than k, assigning each record mass 1/h. Keep just one representative **pair per record**, fixed arbitrarily, for the present construction of cycles. The sum of these pair masses exceeds n z^.999/6 by counting degrees of the original records. Each bin pair has mass at most one and every bin's sum of incident pair masses is at most z. The represented supports remain distinct.

Set T=ceil(z^.004). Greedily form cycles until their occupied bins first number at least n z^(-.001)/100. Before that point, removing previously used bins loses at most n z^.999/100 pair mass. The remaining weighted pair graph has at least n z^.999/8 mass. Only the two named bins are needed to use a pair route. The private support misses every other bin. A record used on a previous cycle can no longer occur through its fixed representative pair.

On the remaining graph choose a minimum-order induced subsystem of s>=2 bins of mass at least

    (z^.999/16)(2s-s/log_2(2s)).

The single deletion and neighborhood estimates of Unit Path Saving apply to weighted edge sums unchanged. The case s=2 cannot qualify. The minimum weighted degree exceeds z^.999/16 and the simple neighbor graph expands by at least c/(log_2(2B))^2, for an absolute c>0. Deleting up to T+1 vertices leaves diameter O(log^3(2B))=o(T). Indeed every nonempty set of size below 2(T+1)(log_2(2B))^2/c has more than this many neighbors by the minimum degree, and larger sets up to half the remaining order lose at most half their expansion.

Grow a path of T edges through distinct bins. At each internal bin choose the exit so that at least h z^.999/100 other incident representative contacts lie strictly between the arrival and exit in that bin. There are more than h z^.999/16 contacts there, and avoiding old bins costs at most h(T+1). Close the path by a shortest connection after deleting its internal bins. Use the actual bin turns and selected pair routes. This gives a simple physical parent through at most 2T bins. It has at least a constant times T h z^.999 edges and at most 4TB. Distinct parent cycles are vertex-disjoint, including all internal record supports.

Record the intervening contacts of the internal bins of each such path. For triples exclude records with **either** of their other two bins on the same parent. This costs at most 2Th contacts per bin by the full pair multiplicity. In both cases the total number of recorded directed incidences is Omega(nh z^.998). Make each constructed parent active independently with probability 1/2. Keep a recorded incidence if that parent is active and all the other bins of its record are off active parents. Its probability of survival is at least 1/8. A retained record has exactly one active contact and one or two passive contacts. Thus it is selected at most once. Its support cannot already be used by an active parent. Both bins of that earlier representative pair would then be on active parents. Discard all inactive parent constructions and use one choice retaining the expected count or more.

Write

    D=floor(B z^.002),   U=ceil(B z^.005).

Every active parent has length in [D,U] for large z. Every passive bin has at most B<=D/128 sites, so use it as one separate label. The other labels are the actual active parents. Every pair of labels occurs in at most m=2Th retained records. This covers both active-passive and passive-passive pairs. A label has at most U retained contacts. For a triple call the active role I, the other roles J and K' in a fixed order, and the prices A=IJ, B'=IK', C=JK'. One of A+B'-C, A+C-B', B'+C-A is a signed power of two.

## 2. Simultaneous classes and end lists

Orient each active parent and split into consecutive sectors of at most floor(D/128) sites, using one origin for coordinates. A passive bin is one sector with its linear coordinates. There are O(n) sectors: every active parent uses a bin-disjoint collection of at most 2T bins and its total cost is at most twice B per occupied bin. Thus the sum of parent lengths is at most 2Bn and the ceiling cost is at most n. Work with the full retained records, not with their pair projections.

Put

    W0=ceil(z^.014),    tau=floor(h z^.990),    pi=z^(-1/4),
    t0=floor(h z^.65).

A sector has threshold tau. For every modulus 2<=W<=W0 split its incidences by the contact coordinate modulo W, the role and the vector (A,B',C) modulo W. In the link case use the one price modulo W. Each class has threshold tau/(10 W0^5). The total number of possible classes per sector is O(W0^5) by summing the fourth powers. The overlap of different class systems is allowed. Start with the record count minus all sector and class thresholds. Remove any deficient sector or class, dropping every record incident to it in full. This never decreases the potential since each such record costs one, even for a tripod. The initial threshold sum is O(nh z^.990), and initial potential is at least nh z^.997 for large z.

Sample passive labels independently with probability pi. At a surviving active class, record candidate links to the sampled J roles, or to the unique passive roles for pairs. Only **one** passive role is used for this sampling, even in the triple case. The prospective number of links is at least tau/(10W0^5), counting repeated endpoints on a passive bin. Every such weight at one label is at most m. If the mean number sampled is mu, then

    mu >= pi tau/(10W0^5) = Omega(h z^.670),
    variance <= m mu,    m/mu = O(z^(-.666)).

By Chebyshev and the two-count Markov bound we may use O(n z^(-.25)) sampled passive labels with only O(n z^(.070-.666)) active classes receiving fewer than t0 candidate links. Record t0 actual links at each remaining active class. Lists can repeat a passive label but never a record. Exclude every sampled label and every active sector with a deficient class from the interiors, deleting all their incident records in full. This costs at most U times their count, of order o(nh z^.997). The recorded lists remain reserved outside the interior system, including any other foot of a recorded triple if that foot was sampled. A final link to J will not use the K' foot, even when it is elsewhere in the interior system. Reapply the peeling rules whenever needed.

## 3. Building the variable progression

Use a chain with K=ceil(z^.120) active labels, alternating with passive labels, starting and ending active. At each step use a fresh record and a fresh label, staying in the arriving sector. Exclude every record meeting a previously visited label other than the current one. This costs at most O(m(K+W0))=o(tau/W0^5) choices at any visit, allowing also the extension below. In particular prescribed classes of the incoming record retain usable exits. The first and last active turns will be chosen with the reserved end lists.

At internal active turns use the adaptive construction of [Unit Path Saving](unit_path_saving.md#3-a-variable-step-construction-on-one-chain). The possible coordinate differences Y on the more populous side satisfy |Y|>=tau/3, max Y<=D/128. For the current parent length r write h_y=r-2y. Use C0=ceil(z^.014), F=tau, N0=ceil(h z^1.026), L0=ceil((N0-1)/F). The gcd d' of Y-min Y gives a process with modulus W=2d'<=W0, since H=max Y-min Y satisfies H/(|Y|-1)=O(z^.012). For every 1<=f<=F, the move Wf has an integer representation by at most C0 signed h_y. In the cyclic group modulo H the even translates along a shortest path in the difference graph require at most 2H/(|Y|-1) steps as in the cited proof. Correcting to d'f adds at most that many plus d'f/H=O(1) multiples of H. Doubling uses two increments per difference.

Use separate attainable sumsets clipped to [0,WN0-1] in the processes. The intermediate translations stay in range with the positive-first or negative-first order since C0 U=o(N0), and L0=O(z^.036). The variation estimate and logarithmic potential in Unit Path Saving give success within

    2W(16W C0 L0+1) ceil(log_2(N0+1))+1 = O(z^.0781)

turns of a process. Here log_2(N0+1)=O(z^.0001) by assumption, even when h is large. Across at most W0 processes one succeeds by z^.100 internal turns. Each actual choice of exit uses just one record and leads to a new label. The held process gives a real step-W progression of span W(N0-1). All later internal positions may be filled arbitrarily with fresh labels in the arriving sector.

Group the switches on every other internal active turn into packets of at most W with total increment zero modulo W, leaving fewer than W unused by the partial sums test. Flip packets jointly, fixing leftovers short. Each packet extends the progression without a gap because its increment is at most WU<W(N0-1). For both chain ends provisionally include one link from the class list at the contact of the neighboring interior record, in this successful modulus W. The price residue is fixed by the class and the added linear turn is zero modulo W. This gives a known starting residue rho modulo the odd part u of W before selecting actual entries of the two lists.

## 4. The adjustment on fresh records

In the pair case continue from the last active label to a fresh passive label and then a fresh active label, each time staying in the coordinate and price class of the arriving record. Each such two-link extension adds 2p modulo W, because all the new turns are zero modulo W and the replacement end-list price has the same residue as the old one. The value p is a unit modulo u since it is a power of two.

For triples take the incoming class at the last active contact. While extending always use that class's price vector, and at each intervening label leave in the incoming **role and coordinate residue** for this vector. The next three extensions are available:

    I -> J -> I       contributes 2A,
    I -> K' -> I      contributes 2B',
    I -> J -> K' -> I contributes A+C+B'.

Each arrow uses a different record. In particular the J-to-K' arrow does not use the unused active foot at that record. Its interior misses every bin. A new class list to J at the last label replaces the old one, at the same price residue.

The integer combinations of these three increments include all three expressions A+B'-C, A+C-B' and B'+C-A. At least one is a signed power of two, so the increments generate the whole group modulo u. Nonnegative sums suffice since it is a finite group. A shortest sum to a given residue uses at most u-1 terms by the partial sums test. Choose that many or fewer extension steps to make the starting residue 1 modulo u. This includes the vacuous correction for u=1. The bounds on excluded labels in Section 3 allow the up to three fresh records per step. No signed expression is asserted to be a realizable single price.

Regardless of which external links are eventually chosen, the step-W progression of the chain, not including turns inside the sampled end paths, starts below KD/16 and ends above 3KD/4 for large z. The successful process uses at most z^.100 active turns at individual cost at most U, a total o(KD). The other short turns cost at most (2K+3W0)D/128 in aggregate, with at most 2K+3W0 links of cost at most B=o(D). At the upper end at least K-2-z^.100-W0 grouped active turns supply prices at least 127D/128 each.

## 5. Extracting a simple end graph

Remove every used interior label and its incident records, including records touching a used label at a foot not chosen for the actual route. No internal record from the chain can survive that deletion. The loss is O(KU) from the upper bound on contacts. Repeat until the potential is nonpositive, with peeling each time it is still positive. We obtain

    Omega(nh z^.997/(KU)) = Omega(n z^(-.128))

chains with disjoint interior labels. An endpoint list is used only once at a distinct active label. A sampled path therefore occurs at most U times, counting repetitions over all the final lists, by distinctness of the J contacts. An end record was excluded from all interiors and its unique active label prevents any other chain from using that record.

Choose one entry per list independently and uniformly. The loop probability is at most m/t0. For one chain the expected number of earlier choices giving the same unordered pair is at most

    2Um/t0^2 = O(z^(-.291)).

Indeed in a fixed orientation the sum of first-list intersection counts with multiplicity is at most Ut0, counting a pair of entries once for each common label. Divide by t0^2 and multiply by m/t0 for the second list. Thus one choice retains a simple graph with at least half as many edges as chains.

Thin first to one pair of modulus W and initial residue a modulo W, losing at most W0^2. Its residue a equals 1 modulo u. At each sampled path choose one independent uniform coordinate residue modulo W and keep arcs meeting these choices, at expected loss factor W^2 or better. Some resulting simple graph has Omega(n z^(-.184)) edges and O(n z^(-.25)) vertices. Its edge-to-order ratio is much larger than W<=W0.

Use a bipartite subgraph with at least half the edges. By [Verstraëte's consecutive even length theorem](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-arithmetic-progressions-of-cycle-lengths-in-graphs/4822D9B25EB7BB162D875C107D080973) with parameter 2W, its average degree above 8W gives 2W consecutive even lengths. The last W lengths, k1 through k2, cover all even residues modulo W and k2<2k1. Each intervening sampled turn is a linear subpath of length divisible by W and at most B. Every cycle of one of these lengths k realizes all prices of residue ak modulo W in [k KD/8,k KD/2]. These windows have a common factor-two interval. Choose a power P there, then a length k congruent to P modulo W. As P exceeds W it is divisible by the two-part of W, and a is 1 modulo u. Thus ak equals P modulo W.

This is a single physical circuit. Each sampled end path is used once, every chain has its own internal labels, and each used record chooses one pair route. An unused third foot may be at a bin visited elsewhere, but no selected passage visits that foot. All open record supports avoid every bin and all other record supports. This is the forbidden dyadic and proves (1).

## Limits of the statement

The argument assumes actual pair prices at most B and the stipulated signed relation. A price-three rigid bank with no third relation can subdivide the entire construction by three. Nor can arbitrary powers much greater than B be allowed at no cost. For example on B+1 bins of B sites use one matching link of power p>B(B+1) on each bin pair, with private interiors. Every cycle using j links has length strictly between jp and (j+1)p: it must use some bin edges and uses fewer than p of them. Such a cycle cannot be dyadic. This control has bivalent sites and tests the link hypothesis only.
