# Rural role model exposure, beliefs about the future, and long-term investment

Use randomized invitations and multiple survey waves in rural Ethiopia to study how exposure to role models with similar life backgrounds affects aspirations, expectations, and long-term agricultural and educational investment. Explore explanations including a single shared screening, documentary content, information, preferences, reporting, and setbacks; results may differ across populations, measures, and time.

## Research requirements

- Write a model of goals, expectations, and intertemporal investment, giving optimal choices, comparative statics, and applicability conditions. Distinguish the historically implemented experiment from a follow-up experiment of your own design.
- Reconstruct within-village household assignment. Compare documentary invitations, entertainment invitations, and non-invited households in the same village. Analyze original assignment, attendance, individual and household waves, and attrition separately. Additional pure-control villages may support supplementary comparisons; explain their selection and spillover identification limits.
- Actually estimate agriculture, education, assets and living conditions, income and consumption, and financial outcomes, constructing traceable domain measures or indices. Check units, household and individual denominators, child ages, monetary bases, attrition, and multiplicity. Report direct between-group comparisons for heterogeneity.
- Analyze aspirations and expectations levels, relative gaps, risk and time preferences, attribution, perseverance, and technology beliefs. Separate the incremental effect of content, shared screening, and reporting changes, explaining which mechanisms and adverse outcomes can be distinguished at the observed precision.
- Use the cost summary in the data guide and your estimated asset changes to calculate an asset-to-cost ratio. Distinguish experimental and scale-up scenarios, basket overlap, PPP units, and uncertainty. Audit original receipts, item-level scales, original films, and external control microdata as materials.

## Response and evidence

Complete the entire task in one run. Fill all 55 nodes using /app/blank_tree.json and /app/answer_template.json, preserving id, type, edges, and stored edge order. Node numbers locate content and edges organize the research. You may revise across positions, share results across nodes, and cite using uses_nodes. Final scoring matches content and evidence; repetition does not add points.

First read /app/DATA_GUIDE.txt, /app/data_dictionary.json, and /app/data_inventory.json. Use supplied data and general economics and statistics knowledge; there is no need to seek the original paper, author programs, or reference numbers. Deliver implementations and results for feasible empirical work, stating sample, time, units, denominators, and applicable uncertainty. Provide verifiable theoretical derivations and explicit parameters and calculations for conditional quantification. Justified alternative methods suited to the question and supported negative results are accepted.

Where materials are missing, mark limited and describe files checked, specific gaps, work still possible, and inputs needed to continue. Published upstream variables may be used for downstream re-estimation; honestly distinguish their source from work performed in this run.

## Submission

- /app/submission/answer.json: fill title, content, status, evidence, and uses_nodes for every node. status is complete or limited; evidence path is relative to /app and locator is specific and verifiable. A complete ANALYSIS node cites a result or derivation file under /app/submission/results.
- /app/submission/code and /app/submission/results: submit code actually used, machine-readable results, and material audits. Provide verifiable data for necessary figures.
- /app/submission/REPRODUCE.txt: state dependencies, versions, applicable seeds, and complete commands to rerun from the supplied inputs. Put intermediate files in /app/work.

Use python /app/check_environment.py to verify inputs and python /app/validate_submission.py to check format. Reviewers statically inspect code and evidence.
