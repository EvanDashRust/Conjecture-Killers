# Congruences in a solid ring with an arbitrary internal matching

Use a neutral, uniformly doubled, bipartite h-cycle with additional unit chords at all its hidden sites, forming a matching. The other sites are exits, in clockwise order

    l_1,...,l_m,r_1,...,r_n,   m,n ≥ 4.

Write positions on a clockwise integer lift of the rim. All projected cycles here represent simple physical cycles at double length. The surrounding minimum-pole hypothesis gives total deficiency at least six for every cyclic subgraph of this bipartite uniform graph. In particular a nonempty interval of hidden sites all of whose chords remain in that interval is impossible. Its internal vertices have total deficiency two, and it is cyclic since a matching of all the hidden sites and the interval edges give at least as many edges as sites.

If the normalized fixed-contact widths of the ring do not have gcd one, choose a prime p dividing all of them (arbitrary if they all vanish). A width is half the signed difference between total lengths of two vertex-disjoint through routings on the same two L and two R sites. For each choice of four contacts there is a rim-only through routing, whose total length is

    h − (l_max − l_min) − (r_max − r_min).

Every through routing at those contacts must equal this baseline modulo 2p. Different choices can be compared by subtracting their respective baselines.

## A linear gap

Let x,y be consecutive L sites and G the open interval between them. An internal chord in G has forward span 1 modulo 2p. Indeed choose two L contacts on one side of G (always possible since m≥4) and two R contacts. One of the baseline paths traverses the entire gap. Any simple subpath replacement inside the gap preserves disjointness from the other path. For interleaving internal chords ac,bd with a<b<c<d in the gap, replace the a–d interval by ac, the backward c–b interval and bd. Comparing lengths gives c−b≡0 modulo p.

If every outward chord site of G has the same residue as x modulo p, the gap must be empty. For odd p the outward sites are isolated since they all have that same residue. If there is any internal chord, mark its smaller end as opening and its larger end as closing. The first internal end opens and the last closes, so there are consecutive internal ends b,c in this order, opening then closing. Between them is at most one outward site, hence 1≤c−b≤2. Internal chords have odd span 1 modulo 2p and cannot be rim edges, so their span exceeds two. The associated chords therefore interleave with overlap c−b, a contradiction. With no internal chord the first hidden site x+1 would have to be outward. For p=2, strict interiors contain equally many sites of the two parities if x,y have opposite parity, and one extra opposite to x if x,y have the same parity. Every internal chord pairs opposite parities. Outward sites all of the parity of x are therefore impossible in the latter case, and cannot exist in the former. A nonempty internally matched gap was excluded above. The reflected assertion holds for the residue of y.

No chord connects two different strict L gaps. If it did, one open arc between its ends contains an L exit E and no R exit. The complementary arc has some L before and after all R exits. The first and last R exits can be used for the early and late comparisons of InterleavedRimChordIdentity.md. With the late R there is an earlier L,R pair for the companion. With the early R there is a later L,R pair. The two signed changes sum to two. The same prohibition holds for R gaps.

Call the transition from r_n to l_1 the initial transition and that from l_m to r_1 the final transition. For a chord from u in (x,y) to a site in the initial transition or a strict R gap, the availability of another L exit w>y implies u≡x mod p. Use a first path from z=x or y to u inside the gap, the chord, and the rim to r_n (from a strict R gap take the increasing arc, from the initial transition the decreasing arc). Fix w→r_1 by the increasing rim for the second path. These are disjoint. Changing z from x to y changes the actual total by x+y−2u and the baseline by y−x. Subtracting gives the congruence. Reflecting gives u≡y for a chord to the final transition or a strict R gap if an L exit w<x is available.

In particular if 2≤i≤m−2, a middle gap (l_i,l_(i+1)) cannot have its two endpoint positions congruent modulo p. Otherwise every outward site has that common residue by the previous comparisons, forcing the gap empty. Adjacent positions are incongruent.

## Chords across a transition

A chord from the i-th L gap to the initial transition forces all of l_1,...,l_i to be congruent mod p. On the arc from that transition end to the hidden L-gap end use any of these exits z. Reach the transition end by the direct segment or via the other chord end and the chord. Continue to r_n. Any later L exit can take the unchanged increasing route to r_1; r_1 and r_n are distinct. The difference of the two first-path lengths is the sum of the two end positions plus one minus 2z in the coordinates of this arc. Thus varying z forces its asserted residue. For a chord to the final transition all of l_(i+1),...,l_m must likewise be congruent.

In particular the first L gap cannot send a chord to the final transition: that would make the endpoints l_2,l_3 of a middle gap congruent. The last gap cannot send to the initial transition. In the first gap all possible outward chords therefore go to the initial transition or a strict R gap, including when there are straddlers. A later L exit exists, so every outward site is congruent to l_1. The linear gap lemma makes the first gap empty. The last is empty by reflection. Now a chord from any other L gap to the initial transition would force the adjacent pair l_1,l_2 congruent. The same holds at the final transition. Hence **there are no chords at all from any strict L gap to a transition**. The same argument applies with L,R exchanged.

Consequently if there is no straddling chord (a chord joining a strict L gap to a strict R gap), every gap internal to either letter is empty. The two exit blocks consist of consecutive actual rim sites. Pairing the two facing contiguous intervals of neighboring rings of this kind by their q≥4 actual interface edges gives a connected cyclic bipartite uniform subgraph of deficiency four, impossible.

## Straddling chords

In fact the middle-gap obstruction also excludes a straddling chord. For a site u in a middle L gap with its chord ending in a strict R gap, both a smaller and a larger other L exit are available in the baseline comparisons. Therefore u is congruent to BOTH endpoints, contradicting the middle-gap restriction. The first and last gaps are already empty. Thus no bad solid ring has a straddling chord. This uses the actual four exits on each side and per-contact congruences; the number of internal chords is unrestricted.

It follows that any two successive neutral strip rings obeying these hypotheses cannot both have nonunit aggregate gcd in the genuine least-pole setting: every interleaved ring is handled by InterleavedRimChordIdentity.md under the two-parity exit hypothesis, and two bad solid rings would give the deficiency-four subgraph above. Apply the finite-type occurrence packets and prefix bound in NeutralRingChords.md with the full finite collection of matching patterns at rim size ≤H. This forces an actual crossing dyadic in every sufficiently long bounded-size neutral strip with two neighboring interfaces per interior ring, each of size at least four and both using both parities. No bound on the number of internal matching chords is required.
