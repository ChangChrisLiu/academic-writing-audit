# Recent-year oral papers and scientific argument

[Evaluation index](../index.md) · [Writing guide](../../docs/manuscript-guide.md) · [Figure guide](../../docs/figure-guide.md)

This study examines how papers connect a research question, a scientific move and a supported answer, and how their figures participate in that argument. The user selected CoRL, RSS, CVPR, ICLR, ICML and NeurIPS conferences held from **2025-11-28 through 2026-11-28**. Selection follows official presentation categories, with the exceptions below made explicit.

The official inventory contains **851 per-conference paper entries**. Complete abstracts and introductions, together with selected principal visuals and the text needed to interpret them, were read for **835 entries**. **16 entries have unresolved full-text sources and are not counted as read.** This is exhaustive inventory coverage with explicitly incomplete reading coverage, not a representative sample presented as all papers.

| Edition | Eligible entries | Completed at recorded scope | Unresolved source | Index |
| --- | ---: | ---: | ---: | --- |
| CoRL 2026 | 21 | 20 | 1 | [Papers](indexes/corl2026.md) |
| RSS 2026 | 210 | 210 | 0 | [Papers](indexes/rss2026.md) |
| CVPR 2026 | 141 | 141 | 0 | [Papers](indexes/cvpr2026.md) |
| ICLR 2026 | 224 | 209 | 15 | [Papers](indexes/iclr2026.md) |
| ICML 2026 | 168 | 168 | 0 | [Papers](indexes/icml2026.md) |
| NeurIPS 2025 | 87 | 87 | 0 | [Papers](indexes/neurips2025.md) |
| Total | 851 | 835 | 16 | [Machine-readable coverage](coverage.json) |

## What these counts mean

CoRL's 21 selected orals exclude its 72 spotlights. RSS assigns a four-minute plenary oral to every accepted paper, so its 210 entries are not a selective oral award category. CVPR's 141 oral cards agree with the count in its printed program. ICLR has 223 scheduled oral papers and one additional official `Accept (Oral)` record without a scheduled oral event, *Premise Selection for a Lean Hammer*. The exception remains flagged rather than receiving an inferred explanation.

ICML has 159 main-track and nine position papers with official oral presentations. Its 169-event listing includes a workshop block that was excluded. The retained records have Oral event types but `Accept (spotlight)` decision metadata; both are preserved, and this inventory does not promote every spotlight to an oral. NeurIPS has 77 main-track, seven Datasets and Benchmarks, and three position papers. Its 144 San Diego/Mexico City presentation events reduce to 87 papers through official related-event links. NeurIPS 2026 occurs after the selected interval and is excluded.

The count is per conference. No exact normalized title duplicates were found across the six inventories, but this is not a claim of exhaustive cross-venue work-identity adjudication. Program metadata, proceedings metadata and a retrieved author's version are separate records. [Inventory method](inventory-method.md), [source ledger](sources.json) and [identity decisions](identity-decisions/) retain the distinctions.

## What was actually read

Each completed analysis records the full Abstract/Introduction pages, their argument progression, a decisive reasoning connection, actual selected visual inspection, the caption/body relationship and limitations. Theory and position papers may rely on a table, algorithm, formal display or textual argument rather than a numbered figure. These alternatives are recorded instead of inventing a visual requirement.

Reading went beyond the opening where methods, results or a definition were needed to understand a central claim. It did not comprehensively audit every proof, appendix, experiment or supplementary video. A figure record means its image was actually viewed; caption-only reading is identified separately. Rendered files and PDF hashes support artifact consistency, but cannot by themselves establish that a reader understood the paper.

Three agents independently established the paired venue inventories. Subsequent reading was divided across three workers and a coordinator, with exclusive assignments and source checks. Most papers had one assigned reader; the study does not claim independent double reading of all 835 papers. The synthesis is editorial interpretation of the public argument, not access to the authors' private intentions.

The 606 RSS/CVPR/ICML/NeurIPS sources are official proceedings PDFs. The 229 readable CoRL/ICLR sources are author versions; accepted-final textual equivalence was not established. Titles, authors or claims sometimes differ between versions. Those differences remain visible, including rejected near-matches. Actual retrieved URLs, PDF SHA-256 hashes and local section/page coverage identify the analyzed version.

## Access limits and unresolved entries

Source retrieval used 42 recorded launches of confirmed nonpersistent Incognito browser contexts. The local reading agents used the resulting files. [Retrieval context evidence](retrieval-contexts.json) records the observed mode. Browser verification challenges and rate limits stopped access to the affected service. Independent official proceedings and identifiable author versions supplied alternative sources; challenge routes were not bypassed.

The unresolved IDs are CoRL004 and ICLR023, 026, 039, 048, 080, 105, 119, 131, 144, 147, 178, 181, 188, 197 and 208. Their complete titles and official links remain in the source ledger and venue indexes. An abstract, code repository, slide deck or similarly titled companion paper was not substituted for full-text reading. A matching work identity also does not prove accepted-final version equality.

This is a study of writing and visual argument. It is **not Google Scholar citation authentication** and does not supply canonical BibTeX. The library's separate reference workflow still requires the target version's actual Scholar Cite → BibTeX export.

## What changed in the skills

The [synthesis](synthesis.md) explains the transferable reasoning with links to per-paper records. It strengthens the existing abstract/introduction reference and extends `figure-caption-audit` to principal-figure planning, with conditional routing from manuscript writing and story audit. It does not add another overlapping skill or require agents to load the entire corpus for ordinary edits.

The abstract's usual six-sentence limit, result-centered ending and connected prose remain this library's author preferences. They were not inferred as universal properties of oral papers. The corpus also contains long abstracts, repetitive contribution inventories, arithmetic discrepancies, ambiguous budgets and claims stronger than their evidence. Oral selection defines this corpus; it validates neither every statement nor a causal recipe for acceptance.

A separate [behavioral regression record](../figure-argument/README.md) compares frozen pre-change and revised skills on fictional drafting and audit cases. The cases informed development and are not held out. Source reading, structural checks and behavioral trials answer different questions; none establishes general improvement across agents or disciplines.

## Public artifacts

The repository publishes original analyses, synthesis, source links, inventory metadata, hashes and the reading protocol. Source PDFs, extracted full text and rendered paper images remain outside the repository and release bundles. The MIT license covers this repository's original material, not the linked papers.

Run `python3 evals/oral-study/verify.py` from the repository to reconcile the public ledger, completed records, unresolved IDs and summary counts. Run `python3 scripts/validate.py` for repository links and recorded artifact hashes. These checks do not retrieve papers, rerun readings or verify scientific correctness.
