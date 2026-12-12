Research topic: Social Choice When Only Others' Rankings Are Known

## Research direction

Study how a decision-maker (Planner) who does not directly benefit from the chosen outcome selects among alternatives knowing a group of others' (Stakeholders') rankings. Examine aggregation principles that explain choices, whether preferences predict across tasks and domains, and two explanations: rankings convey cardinal payoff information, and within-menu rankings themselves enter evaluation. Use the main experiment, public monetary experiment, and general-population experiments in the US and Sweden to study applicability and political attitude associations. The object is choice of outcomes; strategic voting and actual social welfare are not directly observed.

## Complete task and tree

Complete a data-based economics study and fill all 70 nodes in /app/blank_tree.json. The task is scored once after the run, without node-by-node feedback. The tree retains only types and connections; supply the specific questions, methods, analyses, and conclusions.

id is a locator and type indicates function, described in /app/node_types.json. Edges organize research, not a causal graph of economic variables or a mandatory tool-call order. Preserve all ids, types, edges, and saved edge order. Revise iteratively, share results across branches, and cite other nodes with uses_nodes.

Do not guess the hidden article's topic order, rule enumeration, estimation code, or exact numbers. Scoring matches actual content to checkpoints, allowing same-type content to move and related types and multiple nodes to jointly provide evidence. Repetition adds no credit. Conceptual and derivation nodes must make their arguments; empirical analyses require actual calculations.

## Inputs and scope

First read /app/DATA_GUIDE.txt, /app/EXPERIMENT_PROTOCOL.txt, and /app/data_inventory.json. /app/data/ contains response exports, administrative records, and question profiles; /app/instrument_metadata.json is a projection of static questionnaire text, choices, and loop tables; /app/population_margins.json provides population target proportions, not behavioral results.

The paper, appendix, author code, complete questionnaire program, classification caches, and finished tables and figures are unavailable. Metadata describe historical implementation and do not replace your rule derivation, classification, or mechanism tests; do not claim known historical implementation as an independent discovery. Do not search online for the original, replication code, population data, or answers; general economics and statistics may be used. Runtime network access is limited to model inference services.

Raw exports include metadata, incomplete, and test records; row counts are not participant counts. Check choice coding across formats, rounds, actual displays, and reported ties; retain repeated individual measures and domain links. Audit monetary sessions by file, deduplicate, and assess sample sensitivity; do not append a session twice to reach a target count. Missing external population source files do not prevent use of supplied proportions and unweighted analysis, but do not claim independent verification of their source.

## Research content

Connect the question, competing aggregation principles, identification objects, data construction, actual estimates, diagnostics, and conclusions into a complete argument. Select reasonable candidate rules and measures, specifying set-valued predictions, observational equivalence, and parameter intervals. Harmonize item sets and distinguishable categories across domains; separate training and testing for prediction. When testing beliefs, information, and availability, distinguish associations from experimental-condition responses. For the public monetary comparison, verify anonymous distributions, individual payments, and format parameters. Explain screening, weighting, and domain differences in general-population comparisons.

Report samples, denominators, units, estimands, magnitudes, and necessary uncertainty, with evidence traceable to code and results. Reasonable alternatives and valid negative findings are allowed; no direction or significance is required. Do not treat classification labels as true psychological types, single-round frequencies as mechanism shares, dominance of monetary distributions as individual Pareto improvement, or observed associations as causal policy effects.

Mark infeasible portions limited, identifying missing materials, limited checks completed, unanswered questions, and conditional plans; do not merely say data are insufficient or add remembered paper numbers. If a new independent design is incompatible with historical implementation, discuss its design value and what existing data support separately. Do not submit internal reasoning logs.

## Submission

1. /app/submission/answer.json: complete using /app/answer_template.json. content is free text and may contain Markdown; status is complete or limited; evidence contains paths relative to /app and locator; uses_nodes contains other node ids.
2. /app/submission/code/: data processing, rule solution, estimation, prediction, and plotting code actually used.
3. /app/submission/results/: machine-readable tables, sample audits, diagnostics, and necessary figures.
4. /app/submission/REPRODUCE.txt: complete commands to reconstruct from inputs, software and dependency versions, and random seeds, without hidden author programs or unsubmitted intermediates.

Optionally run python /app/validate_submission.py --answer /app/submission/answer.json before submission. It checks format, structure, and references only, not economic correctness. An ANALYSIS marked complete must cite a result file; limited does not automatically earn credit.

The initial directory is /app; put intermediates in /app/work and final deliverables in /app/submission; both are collected. Keep inputs unchanged and create processing copies. Python statistical libraries are preinstalled without licensed software; python /app/check_environment.py checks integrity and readability.

The final verifier statically reviews submitted code, arguments, and results and retains checkpoint matches and evidence records; it does not independently run code or reestimate. Criteria are provisional pending calibration by economists and actual submissions.
