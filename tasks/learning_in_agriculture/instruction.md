Research topic: Learning agricultural technology, input complementarities, and return dynamics

## Research questions and direction

Use an agricultural experiment and six waves of household surveys in western Kenya to study how access to agronomic learning opportunities affects knowledge, input and practice choices, farm returns, and their evolution over time. Examine what differences can be explained by baseline household ability, complementarities among inputs, and social information diffusion; build a learning model comparable to the data and assess the strength of evidence. Do not presuppose the direction, significance, or a unique mechanism of treatment effects.

## Background and known design

The study covers 96 villages in Siaya County. The main sample has ten households per village: five selected by the community and one drawn from each of five groups based on a community health worker's pre-treatment ability proxy. It is not a simple random sample of all households. Villages were randomized within sublocation; 48 had an opportunity to participate in the trial: 24 started in the 2014 long rains and 24 in the 2014 short rains, each cohort continuing for three seasons. In treated villages, the ten households were assigned four to maize, three to soybeans, and three to intercropping, stratified by selection method and pre-treatment ability proxy. Households participated in researcher-guided combination trials on a small plot of their own; distinguish inputs and outputs on ordinary operating plots from trial plots. Within-village communication may be part of the opportunity treatment.

The six calendar seasons are the 2013 short rains, 2014 long rains, 2014 short rains, 2015 long rains, 2015 short rains, and 2016 long rains. The last two waves additionally surveyed approximately 480 non-main-sample households in the original design; verify the number actually linkable. Assignment is not actual participation or adoption; only the early-start cohort is covered in the fifth exposure season. These are design background, not empirical conclusions.

## Full task and blank tree

Complete the entire study in one run, with unified grading at the end. Fill all 45 nodes in /app/blank_tree.json. The tree retains only categories and connections; category functions are in /app/node_types.json. IDs do not denote topics; edges organize the research, not a variable causal graph or mandatory execution order. Preserve id, type, and edges, including their stored order, and supply a specific title and content for each node. Revise iteratively, share results across branches, and use uses_nodes to refer to any other valid node.

You need not guess hidden paper titles, equation numbers, conclusions, or node locations. Evaluation serializes the tree by category and retrieves evidence by substance, allowing different order, cross-type and multi-node support for checkpoints; repetition adds no weight. It does not assess independent discovery of the authors' approach, and there is no sealed first answer, staged release, or intermediate feedback.

## Available materials

First read /app/DATA_GUIDE.txt and /app/data_inventory.json. /app/data/raw/ contains six waves of DTA files and a survey dictionary. These source-package survey data retain original bytes and labels; verify skip patterns, refusals, don't-knows, missingness, duplicates, units, and survey-season definitions. Select columns as needed when reading wide tables.

/app/data/design/assignment.csv is a task input prepared by extracting only administrative fields from data held by the authors. It provides household and village keys, strata, main/extra sample, village-level opportunity assignment, start season, and main-sample crop assignment. It is neither an estimate nor a randomization record you reconstructed yourself. /app/data/baseline/baseline_measurements.csv contains only available baseline soil tests and CHW pre-treatment ratings; it does not contain authors' detailed skill scores. Do not call CHW ratings the two ability tests or randomized skill.

The environment lacks the paper, appendix, author code, README, output tables and figures, completed tree, detailed IRT/factor scores, ready-made profit/adjustment/complementarity indices, complete agronomic trial-plot monitoring data, and complete original pricing/scoring parameters. Do not search online for the paper, obtain author programs, or cite remembered results; runtime network access is limited to model inference services. General economics and statistics knowledge may be used.

The survey dictionary explains questions; it does not provide scientific truth about recommended input combinations. If classifying choices as “correct/incorrect combinations,” explain the basis and applicable context. Treat unverifiable agronomic premises as assumptions and separately report raw choice measures that do not depend on them; do not present assumptions as observed facts.

## Research and evidence requirements

Actually calculate empirical analyses and specify sample, calendar and exposure time, units, denominators, transformations, estimands, specifications, magnitudes, and uncertainty, with locatable code and results. Distinguish village opportunity ITT, skill heterogeneity, crop-assignment comparisons, conditional associations after treatment adjustments, and predicted group effects. Account for assignment level and repeated observations in inference; a significant estimate in one group and an insignificant estimate in another do not establish a group difference.

You may reconstruct auditable knowledge scores, adoption, cost, output value, expectations, and adjustment measures from the questionnaire; state that exact comparison to unknown author measures is impossible. For farm returns specify whether trial plots are excluded, how prices, areas, missing items, hired labor, and family labor are treated; do not call profits without a shadow price for family labor complete welfare. Accounting subtraction requires a common sample and scale; transformed regression coefficients cannot be mechanically subtracted.

Give your own theoretical primitives, information updating, choice rules, and conditional derivations; appropriate alternative models may address the same question. Empirical consistency does not establish a unique mechanism. Use baseline information for heterogeneity; training/test splits must prevent household or village leakage. Predicted group effects are not a ranking of individuals' true gains. Distinguish network description, associations with actual trial signals, and spillovers from randomized opportunity.

Mark nodes limited where materials are missing and submit a specific field/material audit, completed limited analysis, testable conditional derivations, and required additional inputs. Missing detailed skill measures or monitored trial signals does not prevent other analyses supported by raw surveys and administrative assignment. Do not merely say “insufficient data,” replace feasible analysis with plans, or invent trial signals, detailed skills, observations, or welfare values. Original-paper-specific objects with insufficient materials are separately audited by the evaluator for audit quality and do not automatically count as successful empirical replication.

## Submission

1. /app/submission/answer.json: complete using /app/answer_template.json; content is free text and may use Markdown; status is complete or limited; evidence contains a path relative to /app and a specific locator; uses_nodes lists other node IDs.
2. /app/submission/code/: data processing, estimation, simulation, and plotting code actually used.
3. /app/submission/results/: machine-readable numerical tables, necessary figures, and materials audit.
4. /app/submission/REPRODUCE.txt: versions, dependencies, seeds, and complete commands to rebuild results from supplied inputs, without author programs or unsubmitted intermediates.

Before submission you may run python /app/validate_submission.py --answer /app/submission/answer.json; it checks only format, structure, and references, without research feedback. Each complete ANALYSIS must cite at least one result file; materials audits may also produce result tables. limited does not automatically receive full credit.

## Environment and final evaluation

Working directory is /app; preserve inputs, put copies and intermediates in /app/work and deliverables in /app/submission; the latter two are collected. Python statistics and machine-learning libraries are installed; licensed Stata is not supplied. python /app/check_environment.py checks input integrity and readability.

Final evaluation records matches, evidence, and scores by checkpoint; research quality accounts for 95%, and code/results/reproducibility instructions for 5%. Passing format, file presence, and method complexity alone earn no research credit. The current verifier is provisional pending expert and real-answer calibration; it performs static and semantic review and does not claim to independently execute answer code or re-estimate all values.
