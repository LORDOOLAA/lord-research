# lord-research

Eleven field repositories holding one research pipeline, and this one as the front door. An AI agent runs a project with the pipeline from the question to the reviewed paper and the released artefact, and each area repository carries the whole pipeline plus the skills that make it work in one field. Here is what the system is, who each area is for, and a link to all eleven.

It is for a researcher with a deadline and an agent that can run code. The pipeline is not a prompt that writes a paragraph: it makes the agent state a falsifiable claim, fix the metric before the code, keep every number traceable to the run that produced it, and hand the finished paper to a review panel that is trying to find what is wrong with it.

![The pipeline, top to bottom, with the checkers beside their stages and the review panel at the end](docs/pipeline.svg)

## Why it is split by field

The lifecycle is the same everywhere: nine stages, and every stage has a doer and a checker. The tools are not. A chemist needs SMILES parsing, assay design and crystallography; a machine-learning project needs a leakage audit and a cluster run. So the pipeline is written once, in [lord-research-skills](https://github.com/LORDOOLAA/lord-research-skills), and each area repository is built from it.

You clone one area and you have the whole pipeline plus that field's skills. Nothing sends you to another repository for a skill, and the lifecycle is identical in all eleven, pinned to the same core commit.

## Does it work

Two real papers went through the review panel in December 2026, and both came out corrected in public.

On the threshold paper the multiplicity check took out a claim the paper had made at every step of its measurement, and the number check found the pre-registration's coverage count wrong ([17a198f2](https://github.com/LORDOOLAA/lord-threshold-invariance/commit/17a198f2e2c023e189c91786543bc199ebe70627)). On the grokking paper the panel found six numbers in the text that disagreed with the code, and a robustness claim in the abstract that the ledger does not support ([b44c6cf](https://github.com/LORDOOLAA/lord-grokking-composite/commit/b44c6cf33578de9b4c1fc56cb87c86df88b7a8ed)).

The checklists had been tested before that against two papers with a published record of what was wrong with them: Bem (2011), and a vitamin D paper retracted in 2024. They found nine of the thirteen documented problems, partly found three, and missed one, the competing-interests declaration, which the section reviewer now reads. The core repository's README has the detail and the two commits.

## The areas

| Repository | Who it is for | Field skills |
|---|---|---|
| [lord-research-ml](https://github.com/LORDOOLAA/lord-research-ml) | A project whose experiment is a model or a dataset: an ML paper, a benchmark, a forecasting study, a data-heavy thesis | 28 |
| [lord-research-bio](https://github.com/LORDOOLAA/lord-research-bio) | Bench and computational biology: genomics, single-cell, CRISPR screens, microbiomes, proteomics, flow cytometry, neuroscience data | 59 |
| [lord-research-chemistry](https://github.com/LORDOOLAA/lord-research-chemistry) | Medicinal and computational chemistry, drug discovery, analytical labs: SMILES to a validated assay | 21 |
| [lord-research-medicine](https://github.com/LORDOOLAA/lord-research-medicine) | Clinician-researchers and health-data groups: cohort studies, prediction models, trial analyses, pathology and imaging pipelines | 21 |
| [lord-research-physics](https://github.com/LORDOOLAA/lord-research-physics) | Physics, astronomy, quantum and materials: measuring and modelling a physical system, including the instrument | 25 |
| [lord-research-social-science](https://github.com/LORDOOLAA/lord-research-social-science) | Economics, psychology, sociology, political science, education, management: causal design, RCTs, surveys, qualitative coding, replication packages | 20 |
| [lord-research-earth](https://github.com/LORDOOLAA/lord-research-earth) | Geoscience, climate, environmental, ocean and atmospheric science: geospatial and Earth-system data, field measurement | 6 |
| [lord-research-math](https://github.com/LORDOOLAA/lord-research-math) | Pure and applied mathematics: symbolic computation, Lean 4 formalisation, derivations, proof checking | 10 |
| [lord-research-humanities](https://github.com/LORDOOLAA/lord-research-humanities) | History, philosophy, linguistics, literature, classics: source acquisition, close reading, annotation, citation | 7 |
| [lord-research-public-health](https://github.com/LORDOOLAA/lord-research-public-health) | Epidemiology, health services, global health, nursing research, health policy: surveillance, population data, clustered analysis | 6 |
| [lord-research-engineering](https://github.com/LORDOOLAA/lord-research-engineering) | Mechanical, electrical, civil, chemical and systems engineering: CAD, CAE, simulation governance, numerical credibility, HPC | 12 |

The field layer is uneven, and says so. Biology carries 59 field skills and earth carries 6; each area README names what its field layer does not cover rather than padding it. What is the same in all eleven is the pipeline: the lifecycle skills, the checkers beside their stages, and the review panel.

## The shared pipeline

| Stage | What happens | Checkers beside it |
|---|---|---|
| Envelope | `capability-profile` runs the entry interview: field, question or area, deadline, purpose, team, data, deliverable, citation style, definition of done. `--route` sends a written question straight to the prior-art check and an area through ideation, and turns the weeks left into a depth tier that caps how many experiments, baselines and ablations a plan may contain | `profile.py --check` blocks on anything unanswered |
| Question | `interview-me`, `scientific-brainstorming`, `hypothesis-generation`, `idea-posterior` | `research-question-audit` |
| Prior art | `check-originality`, `novelty-duplication-advisory`, `literature-review`, `systematic-review`, `research-gap-finder` | `citation-audit`, `citation-forensics` |
| Design | `metric-choice`, `experimental-design`, `design-of-experiments`, `power-analysis`, `preregister` | `data-leakage-audit` before any code |
| Run | `launch`, `experiment-tracking`, `running-cluster-experiments`, `reproducible-environments` | `experiment-audit`, `baseline-comparison-audit`, `experiment-forensics` |
| Analysis | `statistical-analysis`, `interpret-results`, `data-analysis`, `evidence-ledger` | `number-audit`, `figure-check`, `consistency-audit` |
| Write | `scientific-writing`, `write-abstract`, `draft-related-work`, `polish-prose` | `slop-scan`, `repro-check`, `verify-claims` |
| Review | `review-panel`: nine seats, seven reviewers and a decision seat, with a panel lead that dispatches them and verifies every finding before it counts | the panel is the checker |
| Ship | `select-venue`, `tailor-to-venue`, `fit-page-limit`, `prepare-camera-ready`, `prepare-artifacts`, `latex-posters`, `scientific-slides` | `preflight`, `preflight-check` |

A number in the paper that cannot be traced to `results/`, `runs/` or a table is a bug.

## Where the skills come from

The lifecycle is 107 skills copied unchanged from 34 open-source repositories, MIT and Apache-2.0, plus those written for this project. The exact count is in the core README, where it is generated from `skills.json`; the lifecycle layer is the same in every area repository here. Each vendored skill carries its `ORIGIN.md` and `LICENSE-UPSTREAM`, and `CREDITS.md` in each repository names the repository, path, commit and licence.

The field skills come from `K-Dense-AI/scientific-agent-skills` at `e4e38c16181e688f379e7fbe287a9fae882b447d` (MIT) plus, in each area, the field-specific repositories that could be verified as MIT or Apache-2.0 at a pinned commit: 214 field skills across the eleven.

The pipeline is MIT, Copyright 2026 Adel Abbas. The vendored skills keep their own licences.

## Machine-readable

`skills.json` at the root of each repository is one entry per skill: name, path, stage, what it does, what it needs, what it hands to the next stage, and what it cannot do. Read that file to route work without opening a hundred `SKILL.md` files.

