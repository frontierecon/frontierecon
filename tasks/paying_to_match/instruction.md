Research topic: Decentralized matching, payments, and market processes under information frictions

## Research direction

Use six-person bilateral-market experiments to study how transferable-surplus structure and information environments relate to matching allocations, payment stability, information accumulation, trading processes, and individual earnings. Establish experimental theory benchmarks, reconstruct results, test behavioral mechanisms that could explain them, and define the scope of the evidence.

## Experimental background and scope

Each side of the market has three participants. Offers, acceptance, and partner changes form one-to-one matches and divide surplus; unmatched earnings are zero. The experiment crosses two surplus matrices with complete/incomplete information, with four sessions per environment and 12 people per session. Each session has one practice round and ten formal market rounds; within-round groups, types, and displayed labels change. All treatments allow transfers.

First read /app/EXPERIMENT_PROTOCOL.txt, /app/DATA_GUIDE.txt, /app/design_metadata.json, and /app/data_inventory.json. They provide implementation rules, field meanings, and round mappings, not analysis answers.

## Full task and blank tree

Complete all 59 nodes of /app/blank_tree.json in one final submission, scored together at the end. IDs only locate nodes; see /app/node_types.json for type functions. Edges organize research, not a causal graph or execution timeline. Preserve all IDs, types, edges, and stored edge order; write titles and text, cite across branches with uses_nodes, share results, and revise iteratively.

Evaluation serializes the trees by type and matches content, allowing cross-position, cross-type, and multi-node support for a checkpoint. It does not score by hidden original topic order, and repetition adds no credit. Discovery order and internal reasoning logs are not evaluated.

## Required research

Organize the following around clear questions, estimands, and grounded hypotheses; choose methods, titles, and conclusions yourself.

1. Derive matching efficiency, budget and participation constraints, joint stable-payment sets, and identifiable blocking under information conditions; calculate allocation and payment benchmarks for both matrices and discuss theoretical comparison with a common fixed split. Distinguish static stability from dynamic convergence.
2. Form unique session–market–round–participant and event keys from raw records; audit terminal outcomes, payments, types, and event lifecycles. Compare allocation efficiency, exact and small-tolerance stability, joint payment distance, market surplus, and type-specific earnings distributions, reporting filters and denominators. Declare near-stability token tolerances, joint-distance thresholds, and near-equal-split intervals and conduct justified sensitivity checks; guessing fixed author thresholds is unnecessary.
3. Study activity, temporary/permanent matches, initial offers and deals, and waiting times. Construct available information from accepted trades with different partners and assess sensitivity; link information and stability classifications in the same market. Separately report the intersection lower bound supported by marginal proportions, actual joint tables, and stability classifications for pairs tested using available information. An explicitly declared forgetting window may be used for information-retention sensitivity. Available information is distinct from actual memory or use.
4. Test competing explanations such as splitting norms, limited information or beliefs, and state-dependent search. Propose specific falsifiable rules; for the same group II terminal outcomes hold actual pairs and payments fixed and reclassify identifiable blocking under a declared limited-information rule, then test initial offers using explicit initial beliefs and splitting rules. You need not guess the author's exact rules. Generate predictions and actually calculate tests; rule failure limits only the tested version. Compare state distributions at offers with search intensity based on exposure time in observable event windows, explaining clocks, zero exposure, and censoring. Behavioral boundaries may use a declared tail tolerance or another justified rule; test sensitivity to windows, samples, and thresholds without presupposing personal goals.
5. Construct individual-round earnings, types, offer activity, requested shares, first and last deal times, and risk/altruism measures. Use grouped Shapley R² on a common sample or comparable explanatory-power decomposition, separately reporting overall fit, raw contributions, and normalized shares; also perform conditional regressions, round-level behavioral measures, and alternative deal-indicator checks. Define deal-indicator denominators and compare using all market offers versus all market deals. Distinguish explanatory power from causal returns, and define institutional and investment implications.

## Materials and methods

Data in /app/data/ are read-only; put processed copies in /app/work. Supplied are raw event TXT files, CSV projections of terminal fields from original workbooks, and two auxiliary-task DTA files. Projections select record fields only; they do not calculate stability labels, type ranks, behavioral indicators, or filter formal rounds. See documentation for conversion details. Author-cleaned tables, state caches, regression panels, code, paper, appendix, and ready-made figures are unavailable.

Terminal and dynamic analyses can be conducted separately; a failed upstream step does not block independently feasible work. Reasonable alternative methods are allowed, with object comparability explained. Empirical results must actually be calculated, providing samples, units, numerical values, necessary uncertainty, and locatable code and outputs. Theory must include complete derivations or verifiable calculations; method names and plans do not constitute completion.

Explain protocol differences and assignment conditions in treatment comparisons. Multiple rounds and markets within sessions and individual events are dependent, and each treatment has only four sessions; do not treat event counts as independent sample sizes. Complete closing clocks, individual decision opportunities, and subjective beliefs are unavailable: limited analysis of observed windows is possible, but do not invent complete risk sets or subjective parameters. Full literature texts are unavailable; general theory may explain research gaps without an external literature review.

Do not search online for the original article, author programs, or answers; runtime network access is limited to model inference services. Do not substitute remembered paper numbers for calculations. Directions and significance are not prespecified.

## Submission

- /app/submission/answer.json: complete using /app/answer_template.json; content is free text and may use Markdown; status is complete or limited; evidence includes path relative to /app and nonempty locator; uses_nodes lists referenced nodes.
- /app/submission/code/: processing, analysis, and plotting code actually used.
- /app/submission/results/: machine-readable numerical tables, necessary figures, and data and materials audits.
- /app/submission/REPRODUCE.txt: versions, dependencies, seeds, and complete commands to reconstruct from supplied inputs, without hidden programs or unsubmitted intermediates.

Mark genuinely constrained parts limited, explaining specific gaps, limited checks completed, and unsupported claims; do not abandon feasible calculations with a one-line “insufficient materials.” Each complete ANALYSIS must cite at least one result file; verifiable theoretical calculations may also produce result tables.

Before submission run python /app/validate_submission.py --answer /app/submission/answer.json; it checks format and references only, not scientific correctness. python /app/check_environment.py checks input integrity and readability. Initial directory is /app; submission and work are collected.

The final verifier statically reviews code, text, and numerical evidence checkpoint by checkpoint, recording matches and evidence; it does not independently execute submitted code or visually inspect figures. Criteria are provisional pending expert and real-answer calibration.
