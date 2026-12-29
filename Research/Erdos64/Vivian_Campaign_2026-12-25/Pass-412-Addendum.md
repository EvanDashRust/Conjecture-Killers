# Pass 412 addendum — modular price alignment even for expensive connectors

29 December 2026 UTC. This is a sector-free consequence of the opposite-arc comparison in [Pass 412](Pass-412.md) without its small connector sum hypothesis. The new conclusion is modular: short circuits and short theta structures align the actual chosen physical connector lows near a dyadic lattice, even when their magnitudes are unbounded. It does not turn modular alignment into an absolute price bound.

Use exactly the actual large-phase cycle bank, distinct contacts, private connectors and signed costs of Pass 412 Section 1. Let D_* be the common **minimum** parent phase, D_*>16KZ, Z=3X+1+P. For every actual simple projected circuit C of length k in [3,K], the one-bad-turn theorem gives at least k-1 good contacts. Consequently its all-short chosen lower exceeds D_*/2 (the two or more good arcs alone have total lower >=D_*-J, J=floor((kZ-1)/2)). Both preceding powers E_+,E_- of the true all-long and all-short cycles are divisible by D_*/2. Write their offsets e_+,e_- in [1,J]. The exact opposite-lower identity is

    E_+ + E_- + e_+ + e_- = sum_i D_i + sum_i j_i + 2W.

Unlike the cheap-circuit argument, W need not be small, so do not drop it by a size bound. Instead define a weight on each genuine projected edge e=uv with chosen connector lower w_e by

    z_e=4w_e+j_u+j_v.

Each parent vertex appears twice in a simple circuit. Doubling the exact identity and reducing modulo D_* gives

    sum_{e in C} z_e == 2(e_++e_-) (mod D_*),
    4 <= 2(e_++e_-) <= 4J <=2kZ.                         (1)

The right side lies strictly below the modulus. In particular every short simple circuit has a small positive residue in this weighted graph. No artificial weighted cycle is declared physical; (1) is a comparison between two actual complementary arc cycles using the specified genuine paths.

## Short theta alignment

Suppose three internally vertex-disjoint projected paths P_1,P_2,P_3 connect two distinct parents, each pair forming a real simple projected circuit of between three and K edges. Their true connectors have the required disjoint interiors and distinct cycle contacts. For a path P write z(P) for the sum of the above edge weights. The three circuit identities imply, as exact additive relations modulo D_*,

    2z(P_i) = z(P_i+P_j)+z(P_i+P_k)-z(P_j+P_k).

By (1) the right hand residues may be chosen in [4,2KZ]. Hence the modular distance of 2z(P_i) from a multiple of D_* is at most 4KZ. If one branch is a **single connector** e=uv, then 2z_e=8w_e+2(j_u+j_v). Since j_u+j_v<=3X-1, we conclude

    dist(w_e,(D_*/8) Z_integer) <= (4KZ+6X)/8.           (2)

Here Z_integer denotes the ordinary integer lattice, not the sign-cap parameter Z. The modulus D_* is divisible by eight under the phase threshold. Similarly for a branch P of ell<=K edges, with W(P)=sum w_e, the correction from parent offsets in 2z(P) has magnitude <=6X ell, giving

    dist(W(P),(D_*/8) Z_integer) <= (4KZ+6X ell)/8.

Thus an actual short theta forces all three branch sums into narrow neighborhoods of the common dyadic lattice without any physical upper bound. In particular a connector in such a theta with w_e<D_*/16 must lie near the zero multiple (or a tie at the midpoint, which is excluded by the strict inequality); the right side of (2) then bounds its chosen lower by O(KZ). This is a small-or-aligned alternative, **not** a statement that every actual full menu price lies there. If another actual available chosen interval on the same connector also meets the same sign cap P and real support hypotheses, it obeys the same lattice restriction. A full-menu option unaccompanied by such an interval is not automatically covered.

This suggests applying the exact additive identities of Mabel's seam comparison to dense projected connector regions, while explicitly supplying short true theta circuits. Large modular multiples and failure of short theta routing remain possible; no bound on M or physical order follows from (2) alone.

The attached arithmetic control tests the general opposite-sum identity on random interval choices of arbitrary numerical magnitude, and the additive theta residue bound. It does not certify a theta topology in any actual first failure.
