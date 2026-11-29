# CVPR oral reading 091–110

All twenty supplied papers were read through their complete Abstract and actual Introduction boundary. Forty-four figures were inspected in rendered PDF pages with the image-viewing tool. Per-paper JSON records distinguish that coverage from caption/body-only material, retain the PDF SHA-256, and contain 217–247 semantic words. Titles, hashes, required fields and completion statuses were validated. No entries are pending. These are readings of the assigned papers, not substitutes for the remainder of the corpus.

## Argument patterns that carry the work

Several papers turn a limitation of an attractive initial idea into the reason for a second intervention. PR-MaGIC (091) does not simply claim gradient refinement converges: the fragility of its proximity conditions motivates support-based selection. RetimeGS (101) explains why widening temporal opacity is insufficient unless trajectories and coverage are trained together. Residual SuperFrusta fitting (099) separates primitive expressiveness from mistakes in partitioning the shape, motivating residual fitting after initialization. The writing lesson is to show what would still fail after the first obvious fix.

The strongest introductory visuals make the task itself precise. RefAV (097) depicts which actor, which interval, and whether a referred scenario exists, preventing scenario mining from dissolving into generic driving understanding. RobotSeg (103) organizes missing grippers, background ambiguity and broken articulated structure into a recurring difficulty taxonomy, then locates the corresponding interventions in its method diagrams. S²AM3D (104) uses a fixed point with changing scale to explain what user control means. These sequences teach a reader how to interpret the output before asking them to accept a performance claim.

Data-engine arguments become convincing when they explain a feasible human action. SAM 3D (106) replaces mesh creation by candidate selection and pose alignment, with explicit artist triage when no candidate is good. SAM 3D Body (105) instead joins hard-pose mining with specialized body/hand processing. Their shared scale language should not obscure their distinct bottlenecks. Artist-created hidden geometry, perceptual preference and measured geometric accuracy are different evidence types.

Diagnostic experiments can precede the practical method. Dataset-distillation analysis (100) asks whether soft-label supervision masks dataset quality before changing selection objectives. SeaCache (109) deliberately measures output-space oracle distances to isolate spectral filtering, then uses input features for an affordable policy. An oracle is useful because its limitation is named: it tests a premise without being passed off as the deployed algorithm.

## Figure/text boundaries worth preserving

Proxy-GS (093) uses one visibility prior during training and inference; its stacked profile plots measure milliseconds, and proxy construction must not disappear into a tiny depth-pass cost. Tensorized anchor clustering (107) makes only its regularizer independent of sample count; total computation and storage still scale with samples. SDTrack (108) reports theoretical tracker energy based on operation costs and firing rates, despite a plot axis labeled Power in mJ. Figure 1 places ODTrack near 34.7 AUC while Table 1 gives 24.7; this unresolved discrepancy is retained. SEATrack (110) distinguishes trainable adaptation size from total inference cost, and learned scalar guidance from an explicit input-conditioned reliability estimator.

Security and medical images require especially narrow interpretations. RAVEN's visible crops (096) show perceptual preservation, not invisible-watermark removal by themselves; detector tests supply that other claim. Dual Convergent Lines (102) targets specified inversion mechanisms rather than proving privacy against every adaptive attack. R2-Seg (095) uses anatomical normality as a statistical reference, but distributional difference is not automatically tumor identity or a validated clinical false-discovery guarantee. ProPhy's (092) static physical-effect examples and routing schematic likewise motivate learned priors without proving physical laws.

## Exact rendered coverage

091: 1 p1, 3 p4; 092: 1 p1, 2 p4; 093: 1 p1, 2–3 p5; 094: 1–2 p7, 3 p8; 095: 1 p3, 2 p4; 096: 1 p4, 2 p7; 097: 1 p2, 2 p4; 098: 1 p1, 3 p4; 099: 1 p1, 3 p3; 100: 1 p2, 2 p5; 101: 1 p1, 3 p4; 102: 1 p1, 2 p3; 103: 1 p1, 4–5 p5; 104: 1 p1, 6–7 p8; 105: 1 p1, 2 p3; 106: 1 p1, 5 p5; 107: 1 p1, 2 p2; 108: 1 p1, 2 p3; 109: 1 p1, 2 p2; 110: 1 p1, 2 p4.

Scope remains writing and evidence relationships, not reproduction or comprehensive appendix review. Paper release, priority and deployment claims were not checked externally. Reading these selected oral papers does not establish why they were accepted.
