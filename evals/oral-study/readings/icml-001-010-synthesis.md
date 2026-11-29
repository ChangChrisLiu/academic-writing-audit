# ICML oral reading synthesis: papers 001–010

This batch contains ten completed Abstract/Introduction readings and visual inspection of 46 main figures. The accompanying per-paper JSON files identify PDF hashes, pages, figure purposes, and limits. This is close reading of the requested argument and principal visuals, not full proof verification or exhaustive appendix review. Oral selection is the sampling criterion, not evidence that a writing choice caused acceptance.

## Exact coverage

Page numbers below refer to the supplied PDFs. Every listed figure was viewed as a rendered page and read with its caption and relevant body text.

| ID | Abstract/Introduction pages | Visually inspected figures | Main figures read only through caption/text |
|---|---|---|---|
| 001 τ²-Bench | 1–2 | 1, 2, 3, 4 | 5, 6 |
| 002 3ViewSense | 1–2 | 1, 3, 4, 5 | 2 |
| 003 Fair causal bandits | 1–3 | 1, 2 | None |
| 004 Diffusion consistency | 1–2 | 1, 2, 3, 4, 5 | None |
| 005 DICOLA | 1–2 | 1, 2, 3, 4 | None |
| 006 Annotation behavioral cloning | 1–3 | 1, 2, 3, 4, 5, 6 | None |
| 007 Activation Oracles | 1–2 | 1, 2, 3, 4, 5, 6 | None |
| 008 Agent0-VL | 1–2 | 1, 2, 3, 4 | None |
| 009 AI Engram | 1–2 | 1, 2, 3, 4, 7, 8 | 5, 6, 9 |
| 010 Any-Order GPT | 1–2 | 1, 2, 3, 4, 5 | None |

## Argument patterns worth transferring

The strongest connections make the proposed work follow from a specific unresolved dependency. In τ²-Bench, giving the user tools creates a coordination problem while also constraining simulation. In 3ViewSense, an intervention supplying orthographic views motivates learning an intermediate representation. These are different arguments: one changes the evaluation environment, while the other uses a diagnosis to target training. A writing skill should ask what observation or dependency makes the next step necessary, rather than require the same gap-to-method wording everywhere.

The theory papers organize around what must remain true. Fair causal bandits require information about rewards in other contexts, which explains additional exploration. DICOLA must preserve separation relations when dividing and merging graphs. Diffusion consistency makes covariance variation tractable, then follows its observable consequences from denoising to sampling. Their explanatory burden is assumptions, dependencies, and consequences. A causal graph, theorem comparison, or mathematical roadmap can therefore serve the reader better than an architecture diagram.

Several empirical papers earn their scope by distinguishing questions that aggregate success could obscure. Annotation behavioral cloning separates predicting an annotator’s next action from completing a process. Activation Oracles separates the supervision used to train an interface from the auditing tasks used to test generalization. Agent0-VL separates repair within a trajectory from learning across iterations. Any-Order GPT holds architecture fixed to examine order, then holds formulation fixed to examine architecture. The transferable move is to expose the relevant control or boundary before listing improvements.

AI Engram illustrates a further pattern: an analogy becomes useful when translated into intervention criteria. Its conceptual appeal does not itself establish unique historical memory traces. More generally, an abstract can compress the question, decisive move, evidence, and consequence while preserving qualifications that change the claim. These readings do not justify imposing a universal abstract sentence count; the existing six-sentence default can remain a drafting aid rather than an inferred oral-paper rule.

## How the figures advance those arguments

The principal figures have different jobs: an environment contrast, a motivating failure and hint, a causal graph, a consistency phenomenon, a decomposition strategy, a task gallery, an activation-query interface, feedback loops, operational memory criteria, and a comparison confound. Their usefulness depends on answering the paper’s first substantive reader question. There is no shared requirement for a model pipeline on page one.

Later visuals work best when their structure preserves the comparison introduced in prose. DICOLA reuses graph identities through decomposition and reconstruction. Activation Oracles makes training and evaluation categories visible. Any-Order GPT uses matched comparisons to continue the same controlled argument. Annotation behavioral cloning separates evaluation conditions instead of expecting one loss curve to explain behavior. These are conditional design principles: preserve entities across transformations, align controlled comparisons, and distinguish illustration from measurement.

Visual polish does not remove interpretive limits. Diffusion theory extends only qualitatively to deep networks in the inspected evidence. DICOLA’s real-data graph lacks known truth. Agent0-VL’s external-feedback claim concerns the evolution stage, after supervised initialization. AI Engram’s selected edits demonstrate behavior without establishing unique traces. Any-Order GPT’s quality comparison depends on annealing and a perplexity evaluator. Captions and prose should retain these boundaries beside the relevant evidence, not bury them in a generic limitations paragraph.

## Suggested writing-skill implications

Ask for the central reader question, the decisive connection, and the evidence that resolves it before prescribing paragraph order. Let contributions correspond to answered questions or established results. For each proposed principal figure, require its reader question and relationship to nearby text, then choose the visual form. Record which claims are observed, mathematically established under assumptions, diagnostic, or illustrative. Keep scope qualifications attached to the claims they change. These practices transfer across this batch without treating its ten papers as a universal template.
