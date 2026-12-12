Research topic: Women's Promotion, Organizational Learning, and Allocation Efficiency in Garment Factories

Study the process by which Bangladeshi garment factories assign experienced workers to trial positions as line supervisors. Combine a supervisor appointment and dynamic learning model, candidate surveys and assessments, production records, job follow-up, and factory surveys to analyze candidate composition, production performance during trials, subsequent appointments, and firm allocation. Distinguish technical skills, willingness to train, organizational environment, decision-maker beliefs, and learning; allow multiple explanations to coexist without presuming empirical direction.

## Complete task

Begin with /app/blank_tree.json and /app/answer_template.json and fill all 60 nodes. Preserve anonymous ids, types, edges, and saved edge order. IDs have no preset meaning and connections organize arguments. Revise, share results across branches, and refer to other nodes using uses_nodes. The complete task is scored once; review finds evidence by content and allows multiple nodes to jointly support a requirement. Repetition adds no credit.

## Materials and research requirements

First read /app/DATA_GUIDE.txt, /app/data_dictionary.json, and /app/data_inventory.json. Directions include:

- Build a reproducible appointment and information-updating model, using completed derivations to distinguish current performance, marginal candidate quality, and dynamic trial value.
- Prepare pilot, main trial, and extension samples, skills, judgments, training, and positions. Explain each measure's subject, object, time, missingness, and units. Check candidate and factory sample coverage using actual data.
- Separate original randomized line assignment from actual placement. Construct line-day efficiency from standard output minutes and labor minutes, checking upstream minutes and missingness against raw components. Prepare defects and absence separately by indicator. Estimate trial-period differences by original assignment; analyze post-retention performance and within-line changes by selection status. State assignment and inference levels, calendar, and covered sample.
- Use long-term factory observations to study changes in supervisor stocks, calculate conditional conversions using visible trainee promotion or retention proxies and factory-group supervisor counts, and assess evidence of further organizational responses. Check sources, denominators, and limits of extrapolation.
- Independently estimate individual performance changes and precision, compare allocations holding total positions fixed, and distinguish efficiency percentage points, relative efficiency, and conditional profits. Give explicit parameter scenarios or material audits for unavailable inputs.

Use supplied materials as the basis. Justified alternative models, samples, and estimators are allowed; effect direction and significance are not predetermined. Deliver actual calculations and locatable results for feasible empirical work, with estimands, denominators, units, and appropriate uncertainty. Theory requires verifiable derivations. Mark missing-material work limited, recording files checked, specific gaps, and analyses still feasible. Conditional conversions require parameters and reproducible formulas. There is no need to search for the paper or author code or guess reference numbers.

## Submission

Save /app/submission/answer.json. Fill each node's title, content, status, evidence, and uses_nodes; status is complete or limited. Evidence uses a path relative to /app and a specific locator. An ANALYSIS marked complete should cite a result file under /app/submission/results/; theoretical analysis may cite a derivation or numerical verification file.

Save code actually run, machine-readable results, and complete reproduction commands under /app/submission/code/, /app/submission/results/, and /app/submission/REPRODUCE.txt respectively. Record dependency versions and applicable random seeds. Place intermediates in /app/work/. Use python /app/check_environment.py to check inputs and python /app/validate_submission.py to check submission format. Scoring statically reviews evidence and implementation.
