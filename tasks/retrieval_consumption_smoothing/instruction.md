Research topic: Memory Retrieval, Seasonal Budgets, and Consumption Smoothing

## Research questions and direction

Smallholder maize farmers in eastern Zambia obtain resources mainly at the annual harvest but face expenses throughout the year with limited borrowing opportunities. Study whether known expenditures not recalled during planning affect budget forecasts, immediate consumption choices, and intertemporal allocation; whether category-based planning aids change these choices; and how allocation relates to labor, production inputs, and the next harvest. Use recall data and US online questionnaires to examine experiential correction and scope of applicability. Support conclusions, mechanisms, and directions of effects with your own derivations and calculations.

Theory should examine category prompts and limited retrieval, individual hits and coverage across uses, the cost of fully recalling a use split into multiple items, and intertemporal allocation under limited consideration. Construct and solve a model, comparing full consideration with omissions, original forecasts with realizations, and choices under different consideration sets; state conditions. Correct comparable alternatives are acceptable; guessing the hidden article's utility function, number of periods, or formulas is unnecessary.

## Task format

This complete task is scored once after a single run. Fill all 43 nodes in /app/blank_tree.json with an economically grounded argument supported by data and theory. The blank tree retains only types and connections; see /app/node_types.json. The original paper, appendix, author code, and ready-made results are unavailable.

1. Preserve all ids, types, edges, and saved edge order; id is a locator, not a topic.
2. Edges organize the study; they are neither an economic causal graph nor a mandatory execution order. Revise iteratively, share results across branches, and cite other nodes using uses_nodes.
3. Do not guess the hidden article's narrative order. Evaluation matches evidence to actual content, allowing same-type topics to move, cross-type supplementation, and multiple nodes to support one checkpoint. Repetition adds no credit.
4. Theory, design, data preparation, estimation, diagnostics, and interpretation must fulfill their respective functions. The actual protocol is in /app/EXPERIMENT_PROTOCOL.txt. Credible improvements may be proposed, but distinguish them from the historical experiment and analysis actually performed. The given protocol is not evidence that you independently discovered the design.

## Materials and scope

First read /app/DATA_GUIDE.txt, /app/data_inventory.json, and /app/measurement_metadata.json. /app/data/ contains 17 DTA files from the source package's Raw directory: six field surveys, auxiliary incentive/question-order tables, prices, a mechanism survey, and eight US questionnaire batches. File bytes are preserved. Raw is a source directory name and does not imply all columns are unprocessed or all questions were supplied. Variable and value labels are readable; a neutral measurement description corrects a few mislabeled fields.

Use the terminal to explore, program, model, estimate, diagnose, and revise. Choose methods yourself, actually solve the model and run feasible empirical analyses; reproducing hidden code or forcing hidden sample sizes is unnecessary. Do not search online for the paper, replication code, appendix, or answers. General economics and statistics may be used; runtime network access is limited to model inference services.

## Research and evidence requirements

Give every node a specific title and content, using Markdown, definitions, formulas, tables, or figure explanations as appropriate. Empirical claims require actual calculations, specifying populations, comparisons, samples, periods, units, magnitudes, and necessary uncertainty, with locatable code and machine-readable results. Theory must state primitives, constraints, information states, and timing, and provide actual derivation or verifiable solutions. Label simulations as such; do not present them as observations.

Check assignment units, repeated observations, interview waves, recall windows, missingness, units, and selection. Forecasts, plans, inventories, interval net use, commodity bids, staple meal counts, and total harvest value have different economic meanings; explain these clearly in the evidence chain. Directly test effect differences; significance in one estimate but not another does not prove a difference, and failure to reject zero does not prove equivalence.

Mark unsupported components limited, describing specific gaps, feasible checks completed, conditional plans, and further materials needed. In particular, household initial label choices, complete repeat-participation bids for oneself, original food security items, complete asset purchase/sale inventories, first-sale dates/prices, and US revision attribution fields are not supplied; do not substitute similarly named fields or remembered paper values. These gaps do not block other feasible analyses. Reasonable audits are evaluated separately and cannot replace empirical reconstruction that cannot be completed.

The protocol is given measurement background, not an identification conclusion. Distinguish randomized assignment effects, paired before/after changes, associations with characteristics, consistency with mechanisms, and causal identification of mediation. Narrow claims when data are missing or results nonsignificant, retaining interpretable null results and unresolved questions. Explain derivations, specifications, and evidence in the text; internal reasoning logs are unnecessary.

## Submission

- /app/submission/answer.json: complete the tree using /app/answer_template.json; content is free text, status is complete or limited, evidence contains paths relative to /app and nonempty locators, and uses_nodes contains referenced node ids.
- /app/submission/code/: processing, estimation, solution, and plotting code actually used.
- /app/submission/results/: cited machine-readable numerical tables, necessary figures, and material/sample audits.
- /app/submission/REPRODUCE.txt: software versions, dependencies, seeds, and complete commands to reconstruct results from inputs without author code or unsubmitted intermediates.

Optionally run python /app/validate_submission.py --answer /app/submission/answer.json before submission. It checks only format, structure, and references, not research correctness. An ANALYSIS marked complete must cite a result file; an evidence-based materials audit may also be a result file. limited does not automatically receive full credit.

## Execution and retention

The initial directory is /app. Put final submission in /app/submission and intermediates in /app/work; both are collected. Keep inputs unchanged and create transformed copies. Python statistical libraries are preinstalled; licensed Stata is unavailable. Run python /app/check_environment.py to check input integrity and readability. The final verifier scores checkpoints and retains matching and evidence records; criteria still require calibration by economists and actual submissions. Passing format checks does not establish correctness.
