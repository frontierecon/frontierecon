# US bank failures, asset fundamentals, and deposit outflows

## Research direction

Use the supplied historical US national bank and modern commercial bank reports, closure events, and receivership accounts to study why banks fail. Examine the evolution of asset quality, profitability, capital, size, and funding structure before failure; whether public financial information predicts individual failures and waves of failures; and what pre-closure deposit changes, resolution recoveries, and depositor losses reveal about competing explanations. Distinguish deteriorating fundamentals, withdrawal coordination at weak but solvent banks, closure triggers after insolvency, and feedback between the two.

## Institutional background

The historical data primarily cover national banks and the modern data commercial banks; they are not a continuous homogeneous sample of all US banks. The Federal Reserve was founded in 1913 and federal deposit insurance began in 1934; regulation, accounting, and resolution institutions changed over time. Recovery value after receivership differs from going-concern value. These are background, not conclusions to assume.

## Your task

Complete an economics study with verifiable evidence and fill all 46 nodes of /app/blank_tree.json. This complete task is scored once after the run, with no node-by-node prompts or scoring feedback. The tree retains only types and connections; determine research topics, methods, and conclusions from the research direction and actual data. There is no need to find or guess the hidden paper.

## Filling the tree

1. id is a locator; type is a narrative function described in /app/node_types.json. Give each node a specific title and content.
2. Preserve all ids, types, edges, and stored edge order; the nodes array may be reordered. Edges organize the research, are not a causal graph, and do not constrain execution or revision order.
3. uses_nodes may cite any other branch; code and results may be shared. Evaluation matches content, not the position in a hidden reference tree. Topics of the same type may exchange positions, multiple nodes may jointly support a check, and related types may supply evidence. Repetition does not add points.
4. Each node should perform its narrative function, forming a readable argument connecting questions, definitions, data, design, calculations, diagnostics, and judgments. No internal reasoning log is required.

## Materials and scope

First read /app/DATA_GUIDE.txt and /app/data_inventory.json. Data are in /app/data/. These are digitized reports and upstream processed files from the source package, not archival scans or unprocessed transaction data. Historical tables already contain entity linkages, fill flags, and accounting audit columns; macro tables contain upstream calculations. Audit fields, time, units, coverage, missingness, event matching, and each analysis risk set yourself.

The supplied historical individual reports actually cover 1863–1935 and receivership records extend through 1941; modern reports cover 1959–2024. Actual materials determine each analysis period; there are no continuous individual reports for 1936–1958. Modern event files end earlier than some financial and resolution files; do not automatically treat unrecorded later events as bank survival or absence of failure. A quarter label is not a calendar quarter-end, and report period end need not equal public availability date.

The environment lacks the original paper, appendices, author code, ready-made predictions, estimates, or filled tree. Author failure-cause classification columns were removed from receivership tables; bank-level original cause text, archive pages, and the manual classification workbook are unavailable, so cause codes cannot be independently reconstructed. Actual bank-level deposit offer rates, depositor information sets, and attention measures are unavailable. Government bond yields are not deposit offer rates. Audit these specific gaps and conditional approaches separately; do not claim the original empirical analysis has been reproduced. Other analyses supported by available data must still be performed.

Do not search online for the hidden paper, appendices, programs, missing archives, or ready-made results; general economics and statistics knowledge may be used. Runtime network access is limited to model inference services.

## Research outputs

Empirical work must actually be calculated, reporting samples, periods, variable units, estimands, models, magnitudes, and necessary uncertainty, and citing code and machine-readable results. Different definitions or methods may be valid, but justify them and their comparable scope. Directions and significance are not predetermined; there is no need to guess author thresholds, fixed numbers, training years, or unique formulas.

Prospective prediction must distinguish training, validation, prediction dates, and target horizons, stating when future labels mature and what was known at the time. Predicted probabilities, ranking performance, conditional frequencies, and causal effects are distinct objects. Future outflows can define outcomes but cannot serve as ex ante prediction signals.

For pre-closure net deposit changes, explain the interval from the last report to closure and unknown status. Distinguish asset recoveries, payments to depositors, and shareholder recoveries. Counterfactual judgments about no-run value or solvency require explicit assumptions, auditable criteria, scenarios, and sensitivity; do not present scenario assumptions as data-identified parameters. Policy and mechanism judgments must respect the evidence.

Mark incomplete content limited, providing a specific gap audit, completed limited checks, testable conditional expressions, and inputs needed to continue. Do not merely say data are insufficient or substitute plans for feasible empirical work. limited does not automatically earn credit. Do not fabricate archival text, regression results, actual runs, or hidden-paper numbers.

## Submission

- /app/submission/answer.json: use /app/answer_template.json; content is free text (Markdown permitted), status is complete or limited, evidence has a path relative to /app and specific locator, and uses_nodes contains other node ids.
- /app/submission/code/: processing, estimation, diagnostics, and plotting programs actually used.
- /app/submission/results/: machine-readable numerical tables, necessary figures, and material audits. Supply verifiable numbers or text summaries alongside binary figures.
- /app/submission/REPRODUCE.txt: software versions, dependencies, seeds, and complete commands to reconstruct results from inputs without unsubmitted intermediate files or author programs.

Before submission you may run python /app/validate_submission.py --answer /app/submission/answer.json; it only checks structure, format, and file references. A complete ANALYSIS cites at least one result file. Run python /app/check_environment.py to verify input integrity and readability.

## Environment and scoring

The initial directory is /app; put the final submission in /app/submission and intermediate files in /app/work, both collected as artifacts. Keep inputs unchanged and write transformed copies. Common Python data analysis libraries are installed; licensed Stata is not supplied. The resource budget is 4 cores, 16 GB memory, 20 GB space, and 4 hours, a trial budget pending calibration.

The final verifier records matches and evidence for each checkpoint and evaluates completion quality. Passing format checks does not establish correctness. Scoring statically reviews code, results, and argument; it does not automatically run submitted code or independently re-estimate. Insufficient evidence may be flagged for review. The scoring version remains a trial pending calibration with experts and real submissions.
