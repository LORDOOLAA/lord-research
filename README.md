# lord-research

One research project, start to finish, as agent skills: the question, the literature, the design, the code, the statistics, the figures, the writing, the review, the poster and the released artefact. It is split by field, because a chemist and a machine-learning researcher need different tools for the same nine stages: every area repository below carries the whole pipeline plus the field skills that make it work in that field.

![The pipeline, top to bottom, with the checkers beside their stages and the review panel at the end](docs/pipeline.svg)

## The areas

| Repository | Who it is for | Field skills |
|---|---|---|
| [lord-research-ml](https://github.com/LORDOOLAA/lord-research-ml) | A project whose experiment is a model or a dataset: an ML paper, a benchmark, a forecasting study, a data-heavy thesis | 28 |
| [lord-research-bio](https://github.com/LORDOOLAA/lord-research-bio) | Bench and computational biology: genomics, single-cell, CRISPR screens, microbiomes, proteomics, flow cytometry, neuroscience data | 59 |
| [lord-research-chemistry](https://github.com/LORDOOLAA/lord-research-chemistry) | Medicinal and computational chemistry, drug discovery, analytical labs: SMILES to a validated assay | 21 |
| [lord-research-medicine](https://github.com/LORDOOLAA/lord-research-medicine) | Clinician-researchers and health-data groups: cohort studies, prediction models, trial analyses, pathology and imaging pipelines | 21 |
| [lord-research-physics](https://github.com/LORDOOLAA/lord-research-physics) | Physics, astronomy, quantum, materials and engineering simulation, including lab hardware design | 25 |
| [lord-research-social-science](https://github.com/LORDOOLAA/lord-research-social-science) | Economics, psychology, sociology, political science, education and management: causal design, RCTs, surveys, qualitative coding, replication packages | 20 |
| [lord-research-earth](https://github.com/LORDOOLAA/lord-research-earth) | Geoscience, climate, environmental, ocean and atmospheric science: geospatial data, Earth-system data, field measurement | 6 |
| [lord-research-math](https://github.com/LORDOOLAA/lord-research-math) | Pure and applied mathematics: symbolic computation, Lean 4 formalisation, derivation and proof checking | 8 |
| [lord-research-humanities](https://github.com/LORDOOLAA/lord-research-humanities) | History, philosophy, linguistics, literature, classics: source acquisition, close reading, annotation, citation | 7 |
| [lord-research-public-health](https://github.com/LORDOOLAA/lord-research-public-health) | Epidemiology, health services, global health, nursing research and health policy: surveillance, population data, clustered analysis | 6 |
| [lord-research-engineering](https://github.com/LORDOOLAA/lord-research-engineering) | Mechanical, electrical, civil, chemical and systems engineering: simulation governance, CAD, numerical credibility, HPC | 12 |

The pipeline itself is developed in [lord-research-skills](https://github.com/LORDOOLAA/lord-research-skills), which is where the lifecycle skills and the review panel live and improve; the area repositories are built from it.

Each area repository is complete on its own. You clone the one that matches your field and you have the whole pipeline plus that field's skills; nothing sends you to another repository for a skill.

## The shared pipeline

Every area repository carries the same lifecycle, copied in full, so the pipeline improves in one place and the areas follow.

| Stage | What happens | Checkers beside it |
|---|---|---|
| Envelope | `capability-profile` runs the entry interview: field, question or area, deadline, purpose, team, data, deliverable, definition of done. `--route` sends a written question straight to the prior-art check and an area through ideation, and turns the weeks left into a depth tier that caps how many experiments, baselines and ablations a plan may contain | `profile.py --check` blocks on anything unanswered |
| Question | `interview-me`, `scientific-brainstorming`, `hypothesis-generation`, `idea-posterior` | `research-question-audit` |
| Prior art | `check-originality`, `novelty-duplication-advisory`, `literature-review`, `systematic-review`, `research-gap-finder` | `citation-audit`, `citation-forensics` |
| Design | `metric-choice`, `experimental-design`, `design-of-experiments`, `power-analysis`, `preregister` | `data-leakage-audit` before any code |
| Run | `launch`, `experiment-tracking`, `running-cluster-experiments`, `reproducible-environments` | `experiment-audit`, `baseline-comparison-audit`, `experiment-forensics` |
| Analysis | `statistical-analysis`, `interpret-results`, `data-analysis`, `evidence-ledger` | `number-audit`, `figure-check`, `consistency-audit` |
| Write | `scientific-writing`, `write-abstract`, `draft-related-work`, `polish-prose` | `slop-scan`, `repro-check`, `verify-claims` |
| Review | `review-panel`: eight reviewers and a decision seat | the panel is the checker |
| Ship | `select-venue`, `tailor-to-venue`, `fit-page-limit`, `prepare-camera-ready`, `prepare-artifacts`, `latex-posters`, `scientific-slides` | `preflight`, `preflight-check` |

Every stage has a doer and a checker, and a number in the paper that cannot be traced to `results/`, `runs/` or a table is a bug.

## Where the skills come from

The lifecycle skills are 107 vendored open-source skills from 34 repositories (MIT and Apache-2.0, byte-for-byte, each with `ORIGIN.md` and `LICENSE-UPSTREAM`) plus 21 written for this project and marked as ours. The field skills come from `K-Dense-AI/scientific-agent-skills` at `e4e38c16181e688f379e7fbe287a9fae882b447d` (MIT) plus, in each area, the best field-specific skill repositories that could be verified as MIT or Apache-2.0 at a pinned commit. Where a field has little usable open-source tooling, the repository says so in its README instead of padding the field layer. Every repository has its own `CREDITS.md`, `upstream.lock` and `skills.json`.

The pipeline itself is MIT, Copyright 2026 Adel Abbas. The vendored skills keep their own licences.

## Machine-readable

`skills.json` at the root of each area repository is one entry per skill: name, path, stage, what it does, what it needs, what it hands to the next stage, and what it cannot do. Read that file to route work without opening a hundred `SKILL.md` files.
