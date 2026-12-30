# Pass 557 — the full modulus controls a required power, not just its two-part

30 December 2026 UTC. **Written conditional local and window-family reductions.** They concern the real narrow stopping path with virtual wings. They do not establish an unrestricted order ceiling or end-to-end Lean proof.

Latest Mabel head [3d05a7d9](https://github.com/EvanDashRust/Conjecture-Killers/commit/3d05a7d9ec88a7b2214bf51d1e01e1604ab64fbb). [Individual clearance](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/individual_clearance.md) strengthens Pass 555: a single exact clearance suffices, with no simultaneous-witness condition, by the close-companion estimate. [Central bypass](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/central_bypass.md) even permits a small growing deficit and arbitrary intersections of the arms with the witness. Neither constructs clearances at the remaining occupied receivers. The two independent two-step-rung arguments now exclude far matches of price one or two at the stated ratio scale, **not all** such rungs. [Wing load](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/wing_load.md) improves Pass 556's low-boundary conflict charge: failed folds cost O((h+1) log² m) by an endpoint cover and reverse powers give at most O(log m) obstructing visits per shared forward site after another O((h+1) log² m) loss. [Virtual pieces](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/virtual_piece.md) proves a local exactness test with genuine spare restorations and virtual marks on P when the congruence modulus is a power of two. We extend that last test to a large arbitrary modulus, including an odd one.

## 1. Full-modulus statement

Let F be a genuine simple bare through network as in the virtual-piece test, with chosen terminal path P and the same rooted series/parallel/rigid expansion hypotheses. Let **g >= 32 be any integer** and suppose every through length agrees modulo g. Put

```
q = 2^floor(log2 g),  so  q <= g < 2q,  q >= 32.
```

Use the virtual-piece data and its genuine full-interior restoration comparisons, with low power cap q/4 everywhere that proof requires a power. In particular at the interior bivalents of the chosen path take real virtual power paths of length at most q/4; unvisited genuine expansions have the full restorations and permissible spare powers as in that test. There is no inference of full degree at virtual bases. Different resources must be private except their actual final terminals and the permitted paired conflicts. A spare from a genuine unselected alternative has its actual support as usual, avoids the other pole, and can be used on the appropriate selected passage. The exact-child service and the stopped-piece construction below use these precise hypotheses; the presence of merely one arbitrary arm at each station does not suffice.

**Change from the earlier result:** q need not divide the route differences, and in particular q need not divide g. We use q solely as an available dyadic placement threshold. All path congruences and interior-link identities use g.

For virtual conflicts, one may impose directly Mabel's noncoincidence condition on the unordered placements of each pair in the relevant cyclic tests. Alternatively use the following physical hypothesis, which comes from the common wings: every compared pair of virtual power paths sharing an actual forward site v has two bare prefixes to v that concatenate to a permitted through substitution on P; the substituted length agrees modulo g with the old P distance between the two contacts. They have no other joint open site, v is off the tested rail, and the first-band cyclic placement preserves the P distance between any two compared virtual members, as in [wing load §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/wing_load.md#3-a-congruence-test-for-bounded-local-overlaps). This hypothesis follows if the actual menu used to obtain g contains each such individual two-wing substitution, even if they cannot be performed together.

**Conclusion, in the common-fold dyadic-free setting:** F is exact, of terminal length at most 4q+10. Thus if F is variable, or if an exact F exceeds that length, the low cap fails in at least one of the required genuine/virtual/spare assignments, unless a structural or support hypothesis fails. When all powers and spares are actually available with the indicated privacy, a varying piece forces a genuine required power greater than q/4, hence at least q/2 > g/4. This lower bound is on a required power at an actual receiving endpoint, not the size of a slot or a virtual minimum. In particular it does not deteriorate with the two-adic valuation of g.

The proof works as well with separate actual labels rather than one folded endpoint: under the same structural/restoration/spare hypotheses, the alternative to the conclusion is a real dyadic cycle or a power-length opening between two distinct actual labels. The latter version and its simultaneous count are given in §4.

## 2. Local conflicts for arbitrary moduli

For a virtual power of length c_i<=q/4 that uses a forward site v, let b_i be its positive bare prefix length to v. It satisfies 0<b_i<c_i; in particular attaching to H is not a zero-price continuation. If i<j are stations on P sharing that v and the pair substitution is in the stated menu, then

```
j-i = b_i+b_j (mod g).
```

Three such stations sharing v in one window are impossible: add the adjacent pair congruences and subtract the outer pair. This gives g|2b_middle, although 0<2b_middle<q/2<=g. Thus the shared-forward conflicts **inside that window** are a matching. This is an implication about the enriched true menu; it is not obtained by merely ignoring all the wings when computing g.

On a cycle of length B>=q the two placements of station i with cyclic coordinate i' are i'+c_i and i'-c_i+q modulo B. They are distinct. For a pair sharing v, suppose the unordered pairs coincide. With signs preserved, 2(c_i-c_j)=0 modulo B. Their absolute difference is less than B, giving c_i=c_j and then equal positions, impossible. If signs are exchanged, both directed circular distances are q-c_i-c_j, which is in [q/2,q) and strictly below B. If the cycle contains the actual old P distance along one arc, its residue modulo g is therefore in [q/2,q). But b_i+b_j is positive and strictly below q/2; both numbers are below g. Contradiction. Hence at least three placements for the pair are distinct, even though no two of the conflicting full arms may be used together.

On an open path the same unordered-pair condition is automatic from the sum 2i+q. For unused-genuine-side paired conflicts, the separation below q/2 in an exact parallel child gives the original cyclic placement condition directly. A pair between a virtual position and a genuine spare must be excluded or treated separately as in the original hypothesis. A first-band cycle can use the approach described in wing load §3 to preserve one initial actual P segment; otherwise the arc hypothesis is required explicitly.

This argument works just as well when g is an odd prime close to 2q as when g=q. The translation q is a physical dyadic while the congruence comparison uses the **whole g**.

## 3. Exactness argument without q dividing g

We use the exact expansion recursion in [virtual piece §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/virtual_piece.md#2-choices-and-occupancy), with the following checks to avoid importing exactness from a result that assumes modulus q. This recursion is on exact children only. Exact equality is an integer statement, and excludes a rigid node within the exact child by the integral interior-link identity. Its parallel choices, genuine spare construction, stopped pieces, and placement counts require just the low powers, exact length equality, full-interior genuine restorations where specified, and noncoincidence for allowed paired virtual conflicts. They are unaffected by whether a larger containing comparison has modulus q or g. Apply this recursion to genuine unvisited exact children as well, with no virtual positions. The following argument establishes exactness of **all** occurrences by ruling out a deepest varying one; it does not presume an unvisited variable child is exact from the old power-modulus theorem.

Record E(n) as the guaranteed number of **internal** placements on a chosen exact passage of length n, minus n; count no common endpoints of link expansions when adding these on a cycle. For q>=32 the recursion yields the useful strengthened numerical form

```
E(n) >= -1 always;
E(n) > 2 for every n >= q/2.
```

Here the hypotheses of the recursion include that all strictly internal parallel decisions being serviced have length <q/2. For completeness, with no stopped pieces, E(n)>=(n-3)/2 (including the unit-link value -1). If there are r>=2 stopped pieces, each of length at least five, each contributes at least its length plus three distinct placements; at most r+1 positive intervening edge intervals cost at most one each. The excess is at least 2r-1>=3. If there is one stopped piece of length l>=5, the conservative bound from the recursion is

```
E(n) >= max(3,l/2-1/2)+(n-l)/2-3.
```

There is a saving of 3/2 per absent positive flank. For n>=q/2>=16 this is already >2 even before flank savings: if l>=7 it is n/2-3.5>=4.5; for l=5 or 6 it is at least (n-6)/2>=5. Always the actual count is at least -1 by the same formula with appropriate positive-flank count. The stated stopped-piece lower bound at l=5 and 6 is the separate exact-alternative computation in virtual piece §2, not a full-degree assumption on virtual sites. This is the reason to take q>=32; we need not transfer the borderline q=8,16 arguments for this extension.

First rule out a deepest exact parallel decision of length l>=q/2. Its alternatives are exact, of equal length, and their strictly deeper parallel decisions already satisfy the cutoff. Combine the two actual alternative passages into a simple cycle of length 2l>=q. Their placements supply strictly more than its length. Distinct groups cannot collide: an equal-sign collision gives a physical dyadic from the appropriate arc and two power arms, a cross-sign collision gives a physical dyadic of length q, or the corresponding power opening at different actual labels as in §4. The paired conflict counts from §2 and the recursion have already paid all allowable overlaps. Thus both exact and genuine unvisited exact descendants satisfy the parallel cutoff whenever used.

If there is a varying occurrence, choose a deepest one. Its children are exact by definition. It is not a pure series occurrence. For a parallel occurrence two different child lengths are congruent modulo g, so the longer is at least g+1>=q+1. Its excess >2, and the other child loses at most one, on a cycle of length at least q. Contradiction.

For a rigid occurrence use the true first-band cycle as in [interior weights](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/interior_weights.md) and the virtual-piece proof, with two entry links and at least one internal link between them. Each internal link of integer length w satisfies

```
g | 2w.
```

Hence w>=g/2>=q/2 and E(w)>2. If there are at least two internal links their combined length is at least g>=q, and their excess dominates both entry losses. If any one is at least q, it suffices alone. In the only remaining case there is one internal link with q/2<=w<q. Since g>=q, the doubled congruence forces w=g/2 and g even (if g is odd the least possible positive length is g). The two entry lengths a,b obey a=b+w modulo g, by comparing the direct prefix with the indirect prefix and the common continuation. Thus |a-b|>=w, since w=g/2; one entry is at least w+1. The cycle has length at least 2w+2=g+2>=q and strictly positive excess from its internal link after paying both entry links. Contradiction. This is the only place that needs the congruence on differing entry lengths; it is used modulo g, not q. All these band tests use actual bare simple cycles, no formal marker in a physical comparison.

Consequently F is exact, for arbitrary g>=32 subject to the low powers and original support hypotheses. For the final path-length bound use the stronger count from the exact recursion: each positive outside interval of length b_i contributes at least 5(b_i-1)/4, each stopped piece of length l contributes at least 5(l+1)/4 (including its special length-five and length-six bounds), and the number of outside intervals is at most one plus the number of stopped pieces. The total number of placements is at least 5(n-1)/4. All placements lie in an integer interval of size at most n+q+1. Thus n<=4q+9, and the stated slack 4q+10 suffices.

This proof does not make a low-cost arm at an unspecified label available as a price choice at any other label. It also does not bound the physical order of an unused restoration from the length of its served path.

## 4. Use actual openings rather than a simultaneous fold at all virtual stations

Assume the real paths used in the placement proof each end at their own actual label in a set H; all relevant arms miss the tested path/cycle except at their base and avoid other H sites. For genuine unused branches assume the actual spare-power and structural comparisons needed by the recursion have been justified. One can equivalently allow them to give an opening first; there is no claim that arbitrary virtual powers license a full-degree pole argument. Distinct compatible station choices have private supports outside H. The paired conflicts are already incorporated in the placement lower bounds.

Every contradiction by the placement count supplies an equal-sign or opposite-sign collision between **compatible** arms, as duplicates inside each paired conflict were accounted before exceeding capacity. On an open path choose the corresponding actual subpath; on a cycle choose the indicated directed arc. Equal-sign collision gives a positive distance equal to the positive difference of two powers; adding the two arm prices gives twice the larger power. Opposite-sign collision gives positive distance q-c_i-c_j, adding the arms gives q. On a cycle an equal-sign collision also identifies one of the two directed arcs with the positive difference: it is smaller than B because both prices are <=q/4<=B/4. These tests use one simple cycle or one simple path at a time. With identical actual receiver labels the two private arms and the horizontal part make a dyadic. With different labels they make a genuine simple fixed-power opening, internally missing H. In this form the argument does not require identifying all the labels in the whole window and certifying that one common virtual fold.

Here is a **family** consequence, with explicit additional geometry. Consider vertex-disjoint bare window intervals of P avoiding H. Their genuine local through graphs and restoration supports are private across windows outside H, and omit the remote open components furnishing virtual wings. Use only the multi-contact service of Pass 556 (or actual supports with the same properties): distinct selected open wing regions are disjoint, each such power uses at most its own shared forward v internally, no other rail contact, and all terminal labels are in H (enlarge H for the successful high-boundary folds if used). After [the reverse-power bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/wing_load.md#2-how-often-an-unavoidable-forward-visit-can-recur), take the actual number of open wing visits to any particular v to be at most L=c log(2m). This is a count on the common station assignment. All genuine alternative supports used in the exact recursion are private from these virtual regions. Retain in each window the pair-substitution congruences or the cyclic noncoincidence conditions actually required by §2.

If a window satisfies the low-price hypotheses but is variable (or exact and too long), the proof gives an actual dyadic or a genuine opening using only the window and **two** chosen power arms. Choose one such opening per bad window. Each can internally use at most two shared forward sites; the rest of the actual support is private across windows apart from the actual labels. For a given v, at most L such openings use it, since each uses a chosen wing and the relevant assignment had L visits. Hence the graph of interference between these openings has maximum degree at most 2L, **not J L for a window of J sites**. Keep an independent collection by greedy coloring. With a common polynomial physical path bound there are O(log(2m)) possible dyadic opening prices; at each such price the projection on actual H labels is simple and dyadic-free, hence costs O(1+|H|) edges by the original strict comparison. Thus the total number of the above bad windows is

```
O((1+|H|)(1+L) log(2m)) = O((1+|H|)log²(2m)).
```

If a genuine structural comparison instead yields an opening using more than two station supports, the stated two-wing conflict factor need not hold; charge such structural failures separately as in the original clean-expansion marking procedure. The bound just proved is for the actual **placement-collision** alternatives once the structural hypotheses hold. Windows at which a selected forward site is a real rail position or another window's mark must be omitted or handled separately, as in Pass 556. This is not achieved by renaming a rail visit as a label.

## 5. Modulus enrichment before trying the test

One way to make the shared-site hypotheses of §2 available without assuming all the two-wing substitutions coexist is the following menu calculation. In a window of at most J sites retain its original true tube menu and every separate route formed by replacing one old P interval by its two private prefixes through a common off-rail v, if the two starts are in that window and the path is legal. No other window is varied in that individual test. Use only those common-forward groups having the stated load bound. The difference gcd of the enriched actual menu, when finite and variable, divides all these differences, giving exactly the pair congruences of §2; in particular it divides the old route differences. **It is not the gcd of a fabricated union of overlapping substitutions.**

For counting small gcd windows, the support of all routes of one enriched menu can meet at most O(J L) other such windows through shared forward sites, since it uses the prefixes at at most J starts. The through graphs themselves omit these remote supports. Color this window conflict graph and use one color: every selection of one legal actual menu route per selected window is now genuinely simultaneous. Distinct labels remain off the used through routes; the two-wing substitutions use no H site. At any fixed small gcd 1 or 2, each varying menu has diameter at most the original individual span J in the bare maximizing window, and has at least two prices. If k such disjoint menus with one common gcd are used, the uneven interpolation estimate used in [ratio windows](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d05a7d9/Research/Erdos64/work/astra63/ratio_windows.md) gives an interval of step equal to the gcd and width at least a constant times k for k sufficiently larger than J; the reserved exterior unit handles step two. The width bound w therefore yields at most O((1+JL)(J+w+1)) such windows. Thus in the subpower window regime with fixed-power width saving this low-gcd exception is negligible against a near-full bank. The expensive outer arms have not been summed in this price test; only actual independent bare route changes are used.

The new large-modulus implication then applies when the enriched modulus is at least 32. It also gives a quantitatively stronger prerequisite on the power cap for an odd modulus, rather than relying on the order of two modulo an unbounded odd integer or on its two-part. For example in a variable bare window whose proper returns have span at most 2D, the original difference gcd is at most 2D: some alternative differs from the maximizing passage by a nonzero proper-ear substitution, and all such substitutions have magnitude at most 2D. The enriched gcd divides that old gcd; when it is large and all required powers are below its associated q/4, the placement contradiction/real-opening alternative applies. In an exact window with all pair substitutions exact, any g may be used; choosing a dyadic q comparable with one eighth of its length also shows some required power must be macroscopic **on that window's scale**, or yields a real opening, unless its structure/privacy hypotheses fail.

The resulting alternatives still require work. A high power at one site of a window is not a high-density bank of powered stations, and its endpoint may be occupied. The current objective is to use additional full-star and fixed-label menu estimates to price these high arms or use them in further independent real openings. Low two-part g does not by itself solve the large odd-modulus case; this pass only forces a large price under the specified clean and virtual geometry. No claim of a finite unrestricted search follows.

## 6. Independent arithmetic controls

Checked every modulus g=32 through 100, q its greatest dyadic not exceeding g, all powers 2<=c1,c2<=q/4, all proper positive prefix prices b1<c1,b2<c2, all cycle lengths q<=B<=3g and positive distances d<B congruent to b1+b2 modulo g. **11,067,916** cyclic unordered-placement tests, zero equal pairs. Checked 779 possible positive middle prefix values for the three-contact congruence obstruction, zero divisible doubled prefixes. Checked **1,862,776** conservative excess cases at n>=q/2 through 4q+10, including every possible single stopped length l>=5 and the stated r>=2 bound, zero nonpositive required excess. These are arithmetic controls, not a formal proof of the recursive physical geometry. No repository code executed.

```javascript
let bad=0, tested=0;
for(let g=32;g<=100;g++){
  let q=2**Math.floor(Math.log2(g));
  for(let c=2;c<=q/4;c*=2)for(let e=2;e<=q/4;e*=2)
    for(let b=1;b<c;b++)for(let f=1;f<e;f++)
      for(let B=q;B<=3*g;B++)for(let d=b+f;d<B;d+=g){
        let a=[c%B,(q-c)%B].sort((x,y)=>x-y);
        let z=[(d+e)%B,(d+q-e)%B].sort((x,y)=>x-y);
        tested++; if(a[0]===z[0]&&a[1]===z[1])bad++;
      }
}
console.log({tested,bad});
```
Clarence 83e99751 and Eastern 55ced8de unchanged. No new absolute vertex ceiling claimed.
