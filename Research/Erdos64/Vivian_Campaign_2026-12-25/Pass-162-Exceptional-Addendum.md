# Pass 162 addendum — rooted-width-four exceptional composition proof

This independently closes the 238-pattern general carving-width-four frontier from Pass 161 using full path-family signatures rather than assuming the first physical representative of a rooted type exhausts its graph class. The direct 217-state carving grammar in Pass 162 already proves the bounded theorem; this is a second, structurally guided proof.

For an ordinary target-free rooted width-four shore with at most four cut stubs, allow arbitrary surplus incidence and internally isolated roots. Extend the complete 6,742-state general width-four bank to record all matching-specific total length masks (including the three possible matchings of four stubs), not merely single-pair masks. The same 1,626 configurations yield 211 full port types, including 184 with four distinct cut roots. All length masks are truncated through 31.

In a width-four carving tree the only traffic-six join has two child-child edges and two external stubs on each child. If either child has a repeated physical boundary endpoint, choose central bag labels for the connecting edges so that either the repeat covers two edge labels or one connecting label is already a parent root. The central bag has at most five distinct vertices and the seam replacement steps have at most five, so ordinary rooted width four is preserved. If both children have four distinct roots, the complete full-profile variant scan has 765 left and 1,359 right variants, 1,039,635 pairs, and 238 two-edge target-free compatible assemblies.

For each such assembly compute the exact full parent mask vector by joining path-family matchings. Independent alternating-path tracing and literal length-list convolution match every one of the 238 vectors. They give 188 labelled parent profiles. For 60 assignments an ordinary four-distinct-root profile is a subset substitute under some permutation; the explicit witness convention does not merge distinct roots. The other 178 collapse to 58 canonical exceptional port profiles.

Now take the ordinary 211 full types as an overapproximation and close the exceptional types under every permissible join with any ordinary or earlier exceptional type. Use the exact abstract matching grammar from Pass 162, checking duplicate cut edges and physical target-cycle lengths before composing the parent. Every surviving parent can be substituted by an ordinary profile, retained as an existing exception, or admitted as a new exception. This is finite:

- 58 initial exceptional profiles; 62 expanded and retained after four new ones.
- 1,121,304 distinct labelled joins with at least one exceptional child.
- 1,121,242 have target cycles; 62 survive, all with **four** parent cut stubs. Of these, 58 match already known exceptions and four add a new one.
- No target-free complete (empty-cut) profile; no target-free parent with one, two or three cut stubs in this exceptional closure.

Independent lex-permutation/alternating-trace replay checks the complete final exceptional bank against all ordinary and exceptional partners, reproduces exactly 1,121,304 joins, 1,121,242 cycle rejects and 62 exceptional successors, with no missing profile. It also independently checks the 60 initial subset witnesses.

Consequently a target-free width-four carving parse can always be represented by an ordinary profile or one of these 62 four-stub exceptional profiles. Ordinary low-traffic joins preserve rooted width four; ordinary high joins are explicitly covered above. Exception joins either create a target or stay exceptional at cut size four. Substitution is compositional because the full path-family masks are included and the root equivalence restriction preserves simplicity. At the final root an empty-cut representation would have to be ordinary, contrary to the complete general width-four graph theorem, or be exceptional, contrary to the exact exceptional closure. This proves the same general carving-width-four case without making any assumption about uniqueness of physical graphs realizing the single-pair type.

A representative-only diagnostic on the preceding 238 skeleton failures gives 48 actual width-four elimination witnesses, 31 exact negatives and 159 searches stopped at a 2,000-state cap. These are **not** a complete physical classification and are not used in the proof. The exact full-profile abstraction supersedes that diagnostic.

Replay: regenerate the complete general width-four bank using `node GeneralTreewidthProfiles.js 5 32 > general4.json`, then run `node GeneralCarvingFourExceptionalAudit.js general4.json`. The output includes exact transition lists and subset witnesses. The general unrestricted conjecture remains open.
