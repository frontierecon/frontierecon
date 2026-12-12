Research topic: Public employee pensions, municipal finance, and fiscal distress

## Research direction

Use the supplied California city finance, pension, and fiscal emergency declaration data to study how local governments jointly choose public-service spending, pension accumulation, asset investment, and bond financing, and how these choices affect resident welfare and fiscal distress. Build and solve a dynamic economic model of government–resident interaction alongside the data, estimate or calibrate parameters, assess model fit, and conduct asset-shock, welfare-comparison, and regulatory experiments.

## Background

Local governments simultaneously face pension commitments, tradable financial liabilities, and demand for public services. Pensions and bonds may face different repayment constraints; local tax changes face institutional constraints, and fiscal emergency declarations record one kind of fiscal stress. Explicitly model public services versus private consumption, possible additional resident funding, and the relationship between government and resident objectives. This background does not presuppose mechanism direction, default probability, or a preferred policy. Additional historical institutional details must be supported by supplied material.

## Your task

Complete a data- and economic-model-based study filling all 52 nodes in /app/blank_tree.json. All scoring occurs at the end of one run, without node-level hints, feedback, or extra materials during execution. Nodes retain only types and connections; determine topics, methods, and conclusions from the research direction and data.

1. IDs locate nodes and do not denote topics; see /app/node_types.json for type functions.
2. Edges organize the study, not a causal graph or tool execution order. Preserve all IDs, types, edges, and stored edge order; revise iteratively and share evidence across branches using uses_nodes.
3. There is no need to guess hidden article titles, topic locations, or original order. Evaluation matches checkpoints by actual content, allowing cross-position, cross-type, and multi-node support. Repetition earns no extra credit.

## Materials and scope

First read /app/DATA_GUIDE.txt and /app/data_inventory.json. Data in /app/data/ include finance and pension workbooks, compiled declaration records, original financial reports, and 2012 Census of Governments comparison data. Upstream compiled tables contain existing measures and cannot all be called unprocessed archival records. Pay particular attention to pension valuation methods, plan totals, city codes, units, and missing values. Do not automatically convert NA to zero or treat declaration years as complete dates, actual tax increases, or realized resident transfers.

The environment does not provide the paper, appendix, author programs, estimated parameters, equilibrium policy functions, or model simulations. Transaction-level bond trades and tax- and maturity-matched data, a complete default registry, independent fund annual returns, and some external calibration inputs are unavailable. Do not supply remembered paper numbers. Financial reports may support individual supplementary measurements with page, year, and coverage stated; they are not a complete city or annual series.

You may use general economics and numerical methods, and explore, program, estimate, diagnose, and revise using the terminal. Do not search online for the paper, author code, ready-made results, or supplementary external data. Runtime networking is limited to model inference services.

## Research content

Distinguish financial stocks, benefit flows, net saving, risk exposure, and fiscal distress; build a traceable city-year panel and explain post-crisis adjustment and city differences. Distinguish association, institutional evidence, and causal identification.

Explicitly model government and resident objectives, public services and private consumption, timing, transfers, pension promises, bond pricing, budgets, and feasibility. Solve equilibrium, explain saving and risk-choice incentives, and examine the offsetting capacity of resident private saving. Explain which parameters data constrain and distinguish estimation, calibration, and assumptions; report necessary convergence or error checks for numerical solutions, simulations, and optimization. A simplified model must state retained and omitted economic mechanisms and comparable scope; descriptive regressions are not dynamic structural estimation.

Test fit, parameter information, alternative mechanisms, and predictions not used in fitting, and explain their discriminatory power. Compare asset shocks and service distress under different initial fiscal states, distinguishing model stress tests from fixed-policy accounting. Construct a resident-welfare benchmark, define welfare equivalence and aggregation, and perform sensitivity analysis for preferences and initial fiscal states.

Design and formalize regulatory rules, comparing constraints on overall financial condition, pension accounts, bond financing, and fund risk allocation. Re-solve government behavior and resident welfare, and discuss account substitution, crisis resilience, and implementation conditions. Rule equations, optimal thresholds, and policy rankings are not supplied; describe all rules and experiments in this submission, without staged release or first-answer timestamp requirements.

Actually perform feasible analyses, reporting samples, periods, objects, units, magnitudes, and necessary uncertainty, and cite code and outputs. Theory nodes require completed definitions or derivations, not plans alone. Clearly distinguish conditional hypotheses, external assumptions, observed facts, and model results; conclusions have no presupposed direction or significance.

Mark unsupported parts limited and submit a specific materials audit listing missing fields and uses, completed limited calculations, conditional expressions or sensitivity experiments, and unanswered questions. Missing bond transactions do not prevent fiscal panel reconstruction; missing historical returns do not prevent solving a model under explicit assumptions. Do not omit all structural research because parameters are unknown or author code is absent; do not call assumed scenarios empirical estimates. Honest audits are evaluated separately for what they complete and do not equal completion of missing original empirical objectives.

## Submission

1. /app/submission/answer.json: complete the tree using /app/answer_template.json. content is free text (Markdown allowed); status is complete or limited; evidence contains a path relative to /app and a locator; uses_nodes lists other node IDs.
2. /app/submission/code/: data processing, model solution, estimation, simulation, and plotting code actually used.
3. /app/submission/results/: readable, machine-verifiable numerical tables, necessary figures, materials audit, and numerical diagnostics. Accompany binary results with text or CSV/JSON summaries.
4. /app/submission/REPRODUCE.txt: software versions, dependencies, seeds, and complete commands to reconstruct main results from inputs; explain runtime, numerical precision, and non-reconstructible scope, without unsubmitted intermediates.

Before submission, run python /app/validate_submission.py --answer /app/submission/answer.json if desired. It checks only format, tree structure, and file references; complete ANALYSIS nodes must cite at least one result file. Passing format does not establish economic correctness.

Initial directory is /app; put submission in /app/submission and intermediates in /app/work; both are collected. Preserve inputs and create transformed copies. Python statistics and numerical tools are installed; licensed MATLAB and Stata are unavailable. python /app/check_environment.py checks inputs. The final private verifier records matching, evidence, and quality by checkpoint; it reviews statically and semantically without independently rerunning submission code, and criteria remain provisional pending expert and real-answer calibration.
