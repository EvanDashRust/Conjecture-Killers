# Pass 318 addendum — Every carrier supplies a power-price ear

28 December 2026 UTC. This is a direct simplification and strengthening of [Pass 318](Pass-318.md), §3. It uses only the actual one-defect order comparison and works at an arbitrary-degree minimum. It eliminates the need for the more detailed two-/three-contact proof in that section and adds a new exact price property. The uniform count of odd cores remains unproved.

Let H be an actual minimum-order dyadic-free graph of minimum degree at least two and at most one bivalent q. Let C be a longest physical simple cycle of length c. Call a chord or a whole component U of H−V(C) a carrier as in Pass 318. Exclude only the component containing q, if any.

**Power-ear lemma.** Every remaining carrier has a private ear with physical price a power of two, and it is strictly shortening relative to the shorter C arc between its actual tips.

For a chord use the unit edge, price 1; its endpoint distance is at least two by simplicity. For an exterior component U, if a single inner site is incident to two distinct C sites, the corresponding two-edge path is a real private ear, price 2. Otherwise every inner site has at most one edge to C. Fuse all outer endpoints of the edges leaving U to one fresh apex z. Keep U and the actual incidences. The resulting graph is simple: each inner site has at most one incidence to z. Every site of U has its original full degree at least three, since q is absent. The apex has degree at least two because H is 2-connected (the component has at least two distinct neighbors on C). Hence the graph on U plus z has minimum degree at least two and at most one bivalent vertex. It is strictly smaller than H, so by actual order minimality it contains a dyadic. Since U itself is dyadic-free, the dyadic must use z. Open at z, restoring the two actual incidence labels. If these labels agreed, we would have an actual physical dyadic in H by restoring that one site, contradiction. Thus the opened path is a simple private ear between two distinct C tips, with the full dyadic edge count preserved (including both original cut edges). This gives a power price at least four.

By longest-cycle maximality the ear's price h is at most the shorter C distance d between its tips: replacing the shorter C arc would otherwise give a longer cycle. If h=d and h≥2, the union of that arc and the ear is a simple cycle of length 2h, also a power of two, contradiction. Thus h<d. This proves the lemma for all numbers of distinct contacts and incidences simultaneously, without a terminal-menu, virtual-triangle or separator argument. It gives not only an active ear but one of a controlled **power-price alphabet**.

## Degree-independent direct upper consequence

Write s for the number of distinct odd cores, ell=1+floor(log₂ c), D_c=s²ell² as in Pass 318. Its exact contact-image argument gives at most D_c+1 co-neighbor tips over all carriers touching any one fixed tip.

An independent audit sharpens the contact cover: choose a maximal collection of power-price active ears with disjoint tips, with at most one ear per carrier. Their interiors are automatically pairwise disjoint because different components are disjoint. If k are chosen, every unused eligible carrier must meet one of the chosen 2k tips, otherwise its power ear could be added. A chosen carrier meets its own chosen tips. The bank need not have disjoint *full contact sets*. All contact tips of all eligible carriers therefore lie in the union of at most 2k co-neighborhoods of size D_c+1. Add the possible exceptional q-containing component (at most D_c+1 tips) and q itself if on C.

Group the bank by power price. There are at most ell prices, and each equal-price group has at most

    F_0(s)=2s[1+(2s²+2s−1)²]

members by [Pass 317, §2](Pass-317.md). The unrestricted variable-price bank bound K(s) of Pass 318 also applies. Thus k≤min(K(s),ell F_0(s)), and the sharper scalar inequality is

    c ≤ 1+(2 min(K(s),ell F_0(s))+1)(1+s²ell²).          (A)

This improves the contact-square factor of Pass 318, and it is elementary to invert (A) directly for a fixed s. For a coarse explicit closed form, ell≤8c^(1/12): check j=0,...,24 for (j+1)^12≤8^12·2^j and then ((j+2)/(j+1))^12≤(26/25)^12<2. In particular (A) implies

    c ≤ 1+2(2F_0(s)+1)s²ell³
      ≤ 1+1024(2F_0(s)+1)s² c^(1/4),
    c³ ≤ [1+1024(2F_0(s)+1)s²]^4.

The corresponding polynomial-order bound c=O(s^(28/3)) is independent of the magnitude of the odd cores, degree, vertex connectivity beyond the actual minimum's 2-connectivity, and ear prices. More importantly, the all-carrier power-price statement is unconditional at the actual minimum: it does not require an odd-core count bound. The unrestricted DFS branching formula of Pass 318 applies with this smaller conditional c cap. No claim of a uniform s, a dyadic scale hit, or unrestricted order ceiling follows yet.

## Verification boundary

The argument is a direct smaller-order graph comparison: every external piece preserves its actual full stars, the fused apex is simple, the possible new defect is unique, and the two physical ancestor labels are restored exactly. It is the longest-cycle counterpart of the DFS apex comparison in Pass 314. The strictness follows by doubling a real power-price ear, not from an arithmetic surrogate. The logarithmic inequalities have been independently checked by exact integers in [Pass318AddendumControl.js](Pass318AddendumControl.js). This is a written proof, not a Lean replay. The crucial next objective is to exploit the set of genuine power-price ears to force one dyadic, rather than merely its odd-spectrum implications.
