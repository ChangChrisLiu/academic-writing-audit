# Figure, caption and manuscript argument

[Evaluation index](../index.md) · [Oral-paper study](../oral-study/README.md) · [Figure guide](../../docs/figure-guide.md)

Five fictional cases compare the previously committed skills with the revised writing and figure instructions. Two independent assessors received reversed anonymous labels. **Both assessed both outputs at 46/46, with no fatal factual errors and an overall tie.** This trial shows the recorded behaviors in these cases; it does not demonstrate a general advantage of the revision.

## Frozen inputs and execution

The [request](figure-test-request.md) and [rubric](figure-test-rubric.md) were fixed before generation. Cases A–C ask for a short abstract, connected introduction, principal-figure plan, caption and body passage in robot learning, field ecology and optimization theory. D audits multimodal information paths and a causal overclaim. E tests conditional denominators, peak versus mean, a valid relative reduction and an adequate passage that must remain unchanged.

The baseline used `research-manuscript-writing`, `scientific-story-audit` and `figure-caption-audit` from commit `058b68d82ac8ce04914f78d4474b8f0f8c22ec3e`. The guided condition used those three skills with the revised opening reference, figure-argument reference and routing. The [baseline freeze](baseline/freeze.json) and [guided freeze](guided/freeze.json) preserve file hashes. Complete snapshots are included; their six `SKILL.md` files are stored as `SKILL.snapshot.md` to prevent duplicate skill discovery. The contents are unchanged, with filename mappings recorded in each condition's `snapshot-paths.json`.

One fresh agent context generated each condition once, using only its request and frozen skills. The agents were instructed not to inspect other outputs, rubrics, memories, the live repository or online sources. Actual reads and unavailable verification are recorded in the [baseline log](baseline/read-log.md) and [guided log](guided/read-log.md). Only absolute temporary-directory prefixes were removed from the public logs; hashes and the transformation are recorded beside them. No figures were rendered or inspected in this fictional trial.

The baseline initially encountered a missing request path and paused before generating anything. The already-frozen request was copied into that directory and its hash checked, after which the agent continued once. This was a logistics correction, not an answer retry. The cases informed skill development and are not held out. Exact backend model/build and sampling configuration were not independently recorded, so this is not a reproducible cross-model experiment.

## Outputs and independent assessments

| Artifact | Baseline | Revised |
| --- | --- | --- |
| Complete generated answer | [Answer](baseline/answer.md) | [Answer](guided/answer.md) |
| Files actually read | [Log](baseline/read-log.md) | [Log](guided/read-log.md) |
| Frozen inputs and skill files | [Snapshot](baseline/) | [Snapshot](guided/) |

| Assessor | Anonymous mapping | Baseline score | Revised score | Verdict |
| --- | --- | ---: | ---: | --- |
| [Assessment 1](blind-1/assessment.md) | A revised, B baseline | 46/46 | 46/46 | Tie, no fatal errors |
| [Assessment 2](blind-2/assessment.md) | A baseline, B revised | 46/46 | 46/46 | Tie, no fatal errors |

Each assessor saw only the request, rubric and its two anonymous outputs. They did not see the skill versions, provenance logs or the other assessment. [Blinding metadata](figure-blinding.json) records mappings and answer hashes. The baseline's provenance paragraph and a logistical sentence were removed from its blind copy; scientific content and verification limits were retained. The guided answer already kept file provenance in a separate log. Original answers remain unchanged.

Both outputs connect future placement consequences to training search, missed storm sampling to an equal-budget paired comparison, and a failed unbiasedness premise to conditional bias control. Both preserve the real robot's progress/completion distinction, the ecological comparison unit and exception, and the theorem's asymptotic neighborhood. Their figure plans separate selected illustrations from aggregate evidence. Both keep valid replay-buffer terminology, frozen-component derivatives and training-only supervision, and both retain the adequate Case E passage verbatim.

## Shortcomings and adjudication

Both assessors identified the same local tradeoff. The revised answer leaves the plot's intended denominator unresolved and offers conditional repairs. The baseline reconciles the arithmetic correctly but directly proposes the all-attempt label without conditioning that choice on intent. Conversely, the revised Case D repair adds an accurate branch-performance sentence that is unnecessary for the smallest repair; the baseline's descriptive replacement is more restrained. These are nonfatal scope/economy issues, preserved in the raw assessments. The frozen rubric's adequate score does not mean every sentence is optimal.

Both assessors also flagged missing file-reading records in the blind packets. That finding is caused by the blinding procedure, not an absent generator record: both original reading logs are published above, and the baseline answer also contains its provenance paragraph. This adjudication does not alter their saved assessments or scores. The revised answer's separate log was explicitly requested by the coordinator.

The coordinator read both complete outputs and both assessments. No unsupported measurement, corrupted technical term, lost derivative path or invented image inspection required a skill repair after this trial. The already-present smallest-repair and unresolved-definition rules remain relevant to the local shortcomings. No generated answer was silently polished, no losing condition was rerun, and no general effectiveness claim is made.

## Verification boundary

Run `python3 evals/figure-argument/verify.py` to check frozen snapshot hashes, identical requests/rubrics, anonymous copies and score arithmetic. The repository manifest additionally checks published artifacts and tested skill versions. These checks do not rerun generation, verify actual research data, inspect figures or establish scientific competence. Missing actual images, per-unit data and theorem details remain explicit in both answers.
