# Pass 926 — Leviathan: removing an entire repeated-arm bank forces a genuine cycle-rank obstruction

This attacks the new physical complement of Passes 924–925. The bank itself is now a short genuine exterior graph for every port, not merely an abstract family of alternative lengths. The C4/C8 conditions imply a much stronger footprint bound than Pass923: at a completely separated crossing test in this complement, every ordinary vertex has **at most one** true terminal incidence. Thus the repeated-arm escape cannot recur merely as another big set of tree leaves. A low-damage, long, bounded-ratio crossing here needs a superpolynomial actual ordinary cycle rank.

## 1. Actual port labels and the two-color boundary

Use the cleaned repeated arms of Pass924 in the true degree-reduced minimum H, with m>=3 arms and physical ports p_i,c_i all distinct, different from s,y and all v_i,b_i. Remove the arm interiors v_i,b_i from H. Let L be the set of all p_i,c_i,s,y; the two colors are A={s, all p_i}, B={y, all c_i}. Use any connected component Z of the induced graph after also deleting L; keep every actual incidence to L and omit label-label edges from the test. Retain the order guard that the test is strict below N, automatic since all arm interiors were removed. All its open vertices other than a possible original defect keep their whole true H degree: the removed v_i,b_i have no contacts outside the known s,y,p_i,c_i, and all other omitted vertices outside this component are true labels or nonadjacent other components. Hence z<=1. If a component meets only one color, this is not the claimed test.

For any distinct pair p_i,p_j there is a genuine exterior path of length six between them through y, p_i-v_i-b_i-y-b_j-v_j-p_j. Similarly distinct c_i,c_j have the length-six route through s. An ordinary site w in Z cannot see two distinct p ports: the two incident edges and the exterior six-edge path would create a simple C8. The same holds for c ports. It cannot see p_i and s, or c_i and y, since the old length-two route would give C4. Thus **no ordinary site sees two labels of either individual color**.

If the actual minimum transverse proper price D across A,B in Z is at least three, w also cannot see both colors, since that would give transverse price two. It follows that every w has at most one actual exterior-label incidence, irrespective of high degrees or the enormous number of labels. This structural statement is finite and unconditional for the specified configuration.

Every actual p_i,c_j pair of opposite colors has an actual exterior connector of length at most five, using its own private three-edge arm route in case i=j, or going through s in case i≠j (length 2+3=5). Between s and c_j or p_i and y the route has length three; between s,y use one arm of length three. All those routes miss Z, and have no unallowed repeated vertices. Some label pairs might additionally have old direct edges, which only make the exterior cheaper and are not required here. The bound on the cost applies to EVERY actual cross pair, not just a single chosen pair.

## 2. Exact ordinary cycle-rank bound for the matching

Let P be the largest actual transverse proper price in the connected open test, and beta its ordinary cycle rank. Let tau be the actual boundary incidence matching number. Take any spanning tree of Z. A leaf of the tree not incident with a non-tree ordinary edge has ordinary degree one in Z; with at most one label incidence it must be low. At most 2beta sites are non-tree edge endpoints. Thus when |Z|>1 the spanning tree has at most z+2beta leaves.

The tree path between any two contact feet has length at most 2P-4, by the same first-hit argument as Pass923: if their chosen exterior labels have opposite colors use the proper path along the tree; otherwise an actual approach from a label of opposite color stops at first hit of that tree path, yielding two true cross paths whose tail lengths are each at most P-2. The argument allows the two chosen same-color labels to coincide. The minimal subtree spanning all contact feet has leaves among these feet and diameter at most 2P-4. As in Pass923 each of its leaves can charge a distinct full-tree leaf using a branch off that subtree. A union of root-to-leaf paths in the subtree then has at most one plus the diameter times the leaf count sites. In the singleton Z case tau<=1 directly. Hence in all cases
```
               tau <= 1 + (2P-4)(z+2beta).
```
There are no repeated-core-label exceptions in this inequality: the actual exterior six-edge paths excluded the required multi-incidences completely. In a tree component with z<=1, the tree leaf count itself is impossible for |Z|>1. Thus a nontrivial separated crossing component is not a tree.

## 3. Consequence of the guarded signed comparison

Apply Pass920 to this crossing test with its real exterior connector cost h<=5, whenever D>=4. Under its strict-order signed input, for fixed alpha,eta>0,
```
gamma*(D-2) <= eta P + C(alpha,eta)(1+z+tau^alpha)+7.
```
In any family of these components with D→infinity, P<=R D for a fixed R, and z<=1, choose eta=gamma/(8R). Then tau exceeds every fixed polynomial in D, and using the previous finite inequality so does beta. This is a superpolynomial lower bill on the actual number of independent ordinary cycles of this particular complement, not only on labels, contact vertices, or total physical order. More formally for every fixed t>0, beta/D^t→infinity, by selecting alpha<1/(t+1). There is no assumption that an outer graph of large cycle rank already has a forbidden dyadic, nor that the whole original receiver had bounded ratio.

For the repeated-arm bank the route to the new residual obstruction is now precise:
* contacts mixed at a site give a transverse path of price two;
* a crossing at large minimum price and bounded detour ratio must occupy a genuinely huge rank of **ordinary** cycles behind these short real terminal connections;
* an enormous detour ratio may still evade the guarded comparison itself.

This is a stronger ordinary cycle-rank obstruction than the direct-hub low-rank alternative of Pass923, and uses the spare-terminal geometry proved by Pass924 rather than a direct hub-cover assumption. It does not show that the complement necessarily contains a long separated bounded-ratio crossing component; that must be established by the forced smaller-order witnesses or other physical geometry. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass926.js) and [receipt](check_pass926.txt) check the actual short exterior paths, the finite C4/C8/short-cross incidence restrictions and ordinary tree/rank bound on small physical control components. The guarded asymptotic signed input remains identified.
