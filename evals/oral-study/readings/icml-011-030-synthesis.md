# ICML 2026 oral reading: papers 011–030

All 20 assigned papers received complete Abstract and Introduction reading, plus actual visual inspection of the figures listed below and reading of their captions and relevant body text. The JSON records identify further text coverage and unviewed figures. This is a focused argument study, not a full proof, appendix, or replication audit. All source PDFs were locally available; no network acquisition was performed in this batch.

| ID | Complete Abstract/Introduction pages | Visually inspected figures (PDF page) |
|---|---|---|
| 011 | 1–2 | 1 (2), 2 (6) |
| 012 | 1–2 | 1 (3), 2 (4) |
| 013 | 1–3 | 1 (2), 2 (3) |
| 014 | 1–2 | 1 (2), 2–3 (8) |
| 015 | 1–2 | 1–2 (3), 3 (4) |
| 016 | 1–2 | 1 (1), 3 (4) |
| 017 | 1–2 | 1 (2), 3 (5) |
| 018 | 1–2 | 1 (1), 5 (8) |
| 019 | 1–3 | 1 (1), 3 (4) |
| 020 | 1–2 | 1 (1), 2 (2) |
| 021 | 1–2 | 1 (1), 7 (7) |
| 022 | 1–2 | 1 (1), 3 (4) |
| 023 | 1–2 | 1 (1), 4 (5) |
| 024 | 1–2 | 1 (1), 2 (3) |
| 025 | 1–3 | 1 (2), 2–3 (4) |
| 026 | 1–2 | 1 (3), 2 (7) |
| 027 | 1–2 | 3 (5), 4 (6) |
| 028 | 1–2 | 2 (3), 4 (8) |
| 029 | 1–2 | 1 (3), 3–4 (6) |
| 030 | 1–2 | 1 (3), 3 (8) |

## Reasoning patterns worth transferring

Several papers make an elusive claim testable before presenting a method. Visual re-examination (011) becomes a prediction about behavior after an answer-changing image substitution. Perception quality (013) becomes the sufficiency of extracted evidence for a text-only answerer. Benchmarking beyond easy verification (014) becomes survival against local critiques under a specified protocol. CausalGame (016) separates a successful design from an adequate mechanism explanation. These are different operational choices, each with limits; the transferable move is to define what observation would distinguish the claimed capability from an easier substitute.

Architecture papers are clearest when the crucial connection precedes the component list. ConFlux (022) explains why arbitrary variable order invalidates the locality premise of patching, so sorting has a reason to exist. CoEvol-NO (020) identifies the tension between resetting and isolating latent state before proposing persistent state/mesh exchange. CAT-Q (015) separates distribution mismatch from discrete optimization. BHPI (030) first specifies overlapping, factor-dependent structure and uncertainty, then motivates the representation, prior, and inference family individually. An introduction can contain several subordinate problems without losing its central question if their dependencies stay explicit.

Theory and geometric papers require a different reading path. Asymmetric perturbation (012) uses a preservation property to justify regularization. Mountain Car (018) introduces a reference controller to make policy quality inspectable. Compositional representations (021) asks what successful transfer would require under stated assumptions; this is not a universal training recipe. Spectral-sphere training (023) links an observed stability symptom to a constrained update geometry. Conditional claims should retain their premises when compressed into an abstract or a figure caption.

Data contributions also have a dependency order. CVE-Factory (024) establishes executable artifact requirements and reconstruction quality before arguing for benchmark and training scale. daVinci-Dev (025) distinguishes contextual breadth from actual execution feedback before combining their corpora. Reporting a large token or task count is less informative than explaining which missing kind of supervision the count represents.

## What the figures contribute

No single Figure 1 format dominates the reasoning. The batch includes a counterexample, behavioral probe, outcome gallery, graph, landscape, measured activation traces, workflow, and metaphor. ConFlux's river illustration or CausalGame's medical analogy can orient readers, but their empirical claims depend on later evidence. Diffract's principal heterogeneity maps (027) ask whether change is localized; its rewind curves then ask whether that observation is useful. DISCO's causal graph (028) establishes an assumed object, while its controlled intervention setup tests consequences. DiScoFormer's attention maps (029) connect a constructive kernel argument to trained behavior, without proving universal transfer.

The useful second visual often makes a missing inference inspectable: predicted geometry in an actual encoder (021), action fields against a reference policy (018), or latent membership probabilities alongside structural counts (030). Tables sometimes carry the decisive quantitative result. A conceptual schematic need not imitate a result chart, and an observational plot should not inherit causal force from its placement after a theory section.

## Qualifications and presentation lessons

Visual inspection exposed qualifications that extraction alone would miss. CLEAR's rendered architecture specifications differ from its implementation text (019). daVinci-Dev's result bars use a truncated baseline, and its contextual-data claim needs the retrospective file-selection qualification (025). GCEE's efficiency contour shows a gradient rather than an equally obvious plateau (026). DiScoFormer has inconsistent layer numbering between a plot and caption (029). These observations argue for checking the rendered argument, not for rejecting every design choice.

Keep quality measures separate: proxy sufficiency versus grounding, critique resilience versus truth, fitted posterior structure versus biological mechanism, attention savings versus end-to-end cost, and best-recipe comparison versus component attribution. The corpus supports conditional writing lessons, not a claim that these patterns cause oral acceptance. Existing preferences for connected prose and a concise six-sentence abstract remain drafting defaults, not rules inferred from the sample.
