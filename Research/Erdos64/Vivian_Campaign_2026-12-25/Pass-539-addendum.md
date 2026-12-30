# Pass 539 addendum — How many actual parity-changing exceptions a superlinear maximum would need

30 December 2026 UTC. After the initial Pass 539, Mabel independently obtained the same scale-relative half-density and log-free small-variable-step argument in [9431cef](https://github.com/EvanDashRust/Conjecture-Killers/commit/9431cef72014523575be57232425f5d8b0e81de5), with further important structural specialization in [half_linear_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/half_linear_prices.md) and [plain_parity_images.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/9431cef72014523575be57232425f5d8b0e81de5/Research/Erdos64/work/astra63/plain_parity_images.md). Our quantitative estimate (Pass 539 §6) gives an explicit polylogarithmic improvement; Mabel additionally identifies the exact possible odd-step obstruction, yields the linear maximum-price conclusion on classes excluding it (including subcubic physical bodies), and derives strong necessary local parity-image conditions. This is convergent written progress, not a new kernel certification.

We strengthen the bounded-number-of-exceptions sufficient condition to a quantitative lower bound on the number of **essential** parity changes in an actual maximizing forest. The restriction is not just that an unrestricted counterexample has a high-degree body somewhere.

## 1. Structural input and definition

Use exactly the chain and maximizing forest in Pass 539 §5, at the fixed sufficiently small expansion cutoff eta R. At nonplain steps that admit an even advance, choose one (such a reference choice is fixed only for the alignment test). The steps giving no even advance are identified in half_linear_prices.md §6:

* they must be thin rigid with disjoint marks e,g;
* the actual bare W=F-{e,g} must be bipartite, with exactly four bivalents split (2,2),(0,4) or (4,0); both bipartition sides contain high-degree vertices;
* the linkage part has even total, and odd advance requires exactly one actual unit lead and one identification on the single continuing raw body in g.

The common-mark case cannot force an odd-only menu. This is Mabel's reduction using the signed two-edge and tight capacity results. We use it as a written dependency. Such layers are bounded-order, but their repetition is not yet bounded.

For each maximal unary chain of the expanded forest, look at the plain sites in their order, fix even choices at all nonplain steps with an even advance, and choose the larger real movement at each forced odd step. (It is an odd step of difference two.) A gap between consecutive plain sites is an **essential odd gap** if the number of intervening forced odd steps is odd, counting multiplicity. The advance between the positions includes the first plain advance two, so exactly these gaps have odd total reference difference. Let q_eff count the essential odd gaps over all maximal unary chains. Multiple odd steps in the same gap may cancel; steps before the first or after the last plain site do not matter for q_eff.

## 2. Quantitative parity-charge theorem

There is an absolute unevaluated C with

    R <= C K (1+q_eff).                                       (1)

In particular, in a sequence with R/K->infinity it is not enough merely to produce unboundedly many of the exceptional skeletons: at least Omega(R/K) **essential**, non-cancelling parity gaps are required on the maximizing forest. The same estimate follows with the count of all forced odd steps, but the essential count can be smaller.

Suppose otherwise that R/[K(1+q_eff)] tends to infinity. Then R/K tends to infinity and q_eff K/R tends to zero. Use the proof of Pass 539 §5, where C0 is the absolute fixed bound on the number of unary chains from the fixed eta R cutoff. It proved Omega(R) plain steps in those chains. By the bounded logical-path bill and the estimates on small movements, this remains valid with T=sqrt(KR). Cut at advances above T, so the number of resulting runs is O(1+R/T). An essential odd gap in a new run was an essential odd gap in the original chain, since the cuts only divide chains and never join distant gaps. Cut each run additionally **between the plain sites across an essential odd gap**, dropping the intervening nonplain moves in that gap. This adds at most q_eff further cuts and removes no plain site. Every retained pair of consecutive plain sites now has even cumulative reference separation. Several odd actual moves may intervene inside a surviving gap, but they occur an even number of times, with their original odd prices; we did not change their individual parity. Every run has a fixed overall phase, and dividing its position differences by two gives integer coordinates. Insert missing lattice positions as unserved. Their number is at most the summed nonplain maximum advances, so over the whole forest the number of newly inserted holes is at most the total in Pass 539 (6), which is o(R).

Choose a threshold H with H/K->infinity but

    H(1+R/T+q_eff)=o(R).

Such a choice exists explicitly, e.g. H=ceil(sqrt(K R/(1+R/T+q_eff))), since K(1+R/T+q_eff)/R ->0. By Pass 539 (5), which is summable over all price floors and has an absolute error depending on K/H, the number b of plain caps exceeding this H is o(R) over the bounded number of original chains. Mark them unserved. At every served coordinate use its actual U or E type (unit or even power). The physical pair test on one final run, with its **even total** reference advance for each gap, is exactly that of aligned service on an integer lattice. There are only genuinely skipped lattice positions and original unserved positions; no pair-price correction by a virtual unit has been introduced.

Apply the no-type-B aligned lemma of mixed_aligned.md on each final run, with S the next power strictly above H. The number of all plain sites is bounded by an absolute constant times

    b + total inserted holes + H(1+R/T+q_eff) = o(R),

contrary to Omega(R). This proves (1) by negation of an absolute bound. The proof also includes the case q_eff=0 even if actual odd transitions are numerous and cancel in all gaps. It needs no bound on the number of pairwise cancelled exceptional layers.

## 3. Local phase diversity

A related consequence, without counting the steps themselves, concerns the reference plain positions of each original chain. Classify their parities in the chosen reference coordinates. On a chain keep the more frequent parity (choose either in a tie), discarding all plain sites of the minority parity. Even if odd-only movements occur, every pair of retained sites has even total separation, so the same aligned comparison is valid across discarded intervals. The number of inserted same-parity lattice holes is bounded by the number of discarded plain sites plus the total intervening nonplain advances: there are at most 2 units of coordinate increase per plain site and only extra actual advance from the other steps. Cut at T and use H as in Pass 539, without any need to count q_eff. Let n_minority be the sum, over the O_eta(1) original chains, of the smaller counts of the two parity classes. If n_minority=o(R) then again every term in the summed aligned bound is o(R), using (7). This is impossible. Thus an unrestricted superlinear-maximum sequence would require n_minority=Omega(R): the two actual parity phases both occupy substantial portions on at least one heavy chain. One cannot have only a small number of plain sites in one phase even if the number of odd interruptions itself is large.

Together these deductions refine the bottleneck: repeated single-identification four-port bipartite layers must occur extensively on the true heavy histories and genuinely reverse the parity of a substantial plain population. A mere finite exceptional skeleton catalogue, or a reduction bounding only distinct skeleton types, is insufficient. To prove R=O(D) by this route it would suffice to show q_eff=o(R/K) (or a uniform bound on it) in every contrary sequence, or prove the unrestricted constant-loss alignment inequality. None of these is established here. No absolute bound on D or the one-defect order follows yet.

The finite controls are the arithmetic checks of Pass 539 plus the [addendum's phase partition checks](Pass-539-addendum-controls.js) ([receipt](Pass-539-addendum-controls.txt)). They test the gap normalization with cancelled odd moves and dropped plain sites on synthetic coordinates only.
