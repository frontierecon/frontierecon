# Income concentration, financial resources, and job creation

Use US state-year income distribution, firm size and industry, bank, and household portfolio data to study how increases in top income shares relate to relative net job creation by firms and changes in household and bank allocations of funds. Build a solvable economic model comparing redistribution that holds total nonlabor income fixed with another source of inequality. Actual analysis determines the direction of results and policy implications.

## Research requirements

- Define net job rates, gross flows, and continuing-firm and entry/exit margins separately in state-size, industry, and firm-age data. Estimate using the supplied main instrument and available alternatives; report first stages, samples, magnitudes, intervals, and exclusion restrictions. Check prespecified industry proxies, size groups, and direct between-group differences; use mortgage, venture capital, public investment, or demand proxies to test competing explanations where possible.
- Use household weights to analyze deposit shares, amounts, and portfolios by income group. Estimate observable bank deposit and loan balances and accounting average rates, and explain linked local exposure, clustering, and coverage. Report upstream processing and steps that cannot be reconstructed from raw materials.
- Use the minimum closed model in the data guide or an alternative that answers the same question. Give household and firm optimality conditions, market clearing, and parameter sources; implement your own solver, constrain parameters with published empirical moments, and report unfitted residuals. Check the model with a held-out empirical moment or explicit behavioral condition.
- Actually calculate equilibrium at both endpoints, household changes at fixed prices, fixed-portfolio equilibrium, group welfare, and an alternative source of inequality; report states, residuals, and assumption sensitivity. Give conditional ratios or scenarios for historical attribution only at reasonably matched scales. The supplied simple model permits comparison of capital, labor, output, and welfare; evaluate the missing original authors' full calibration chain, firm entry and exit, contractual rates, and detailed external income according to their evidence requirements.

## Response and evidence

Complete the entire task in one run. Fill all 55 nodes using /app/blank_tree.json and /app/answer_template.json, preserving id, type, edges, and stored edge order. Node numbers locate content and edges organize the research. You may revise across positions, share results across nodes, and cite using uses_nodes. Final scoring matches content and evidence; repetition does not add points.

First read /app/DATA_GUIDE.txt, /app/data_dictionary.json, and /app/data_inventory.json. Use supplied data and general economics and statistics knowledge; there is no need to seek the original paper, author programs, or reference numbers. Deliver implementations and results for feasible empirical work, stating sample, time, units, denominators, and applicable uncertainty. Provide verifiable theoretical derivations and explicit parameters and calculations for conditional quantification. Justified alternative methods suited to the question and supported negative results are accepted.

Where materials are missing, mark limited and describe files checked, specific gaps, work still possible, and inputs needed to continue. Published upstream variables may be used for downstream re-estimation; honestly distinguish their source from work performed in this run.

## Submission

- /app/submission/answer.json: fill title, content, status, evidence, and uses_nodes for every node. status is complete or limited; evidence path is relative to /app and locator is specific and verifiable. A complete ANALYSIS node cites a result or derivation file under /app/submission/results.
- /app/submission/code and /app/submission/results: submit code actually used, machine-readable results, and material audits. Provide verifiable data for necessary figures.
- /app/submission/REPRODUCE.txt: state dependencies, versions, applicable seeds, and complete commands to rerun from the supplied inputs. Put intermediate files in /app/work.

Use python /app/check_environment.py to verify inputs and python /app/validate_submission.py to check format. Reviewers statically inspect code and evidence.
