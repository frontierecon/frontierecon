# Immigrant wage assimilation and labor market competition

Study how skill accumulation, equilibrium labor market prices, and cohort composition jointly affect US immigrants' wage levels and catch-up relative to native workers. Read the supplied materials together and complete the study as one submission.

Develop distinguishable mechanisms, specify production technology, skills, and equilibrium objects, construct comparable survey samples, perform descriptive and structural estimation, conduct diagnostics addressing identification threats, and undertake conditional counterfactuals and attribution. Distinguish initial gaps, subsequent growth, skill changes, price changes, composition, and individual heterogeneity; evaluate gender differences and external validity according to the evidence.

Read `/app/RESEARCH_SETUP.md`, `/app/DATA_GUIDE.txt`, and `/app/data_dictionary.json`. `/app/data` contains two fixed-width IPUMS files and accompanying starting points for geographic and historical codes. The inventory and hashes are in `/app/data_inventory.json`.

## Complete tree and evidence

`/app/blank_tree.json` retains the types and edges of 64 anonymous nodes. Fill all nodes using `/app/answer_template.json`, preserving anonymous IDs, types, and connections. Supply titles and content; related evidence may be cited across nodes.

Theoretical derivations and proofs may be written directly in the text. Data construction, parameter estimation, counterfactuals, and empirical diagnostics should have actual implementations, results, and uncertainty. Record proposed designs separately from historical implementation or completed estimates. Repeated conditional continuation branches in the source design serve as implementation checks across the task and should be listed as supplementary audits.

## Submission

Save the complete answer to `/app/submission/answer.json`. Nodes contain `title`, `content`, `status`, `evidence`, and `uses_nodes`. Use `complete` or `limited` for `status`, consistent with actual execution. Evidence gives a `path` relative to `/app` and a nonempty `locator`.

Save code to `/app/submission/code`, machine-readable results and figures to `/app/submission/results`, and instructions to reconstruct from supplied inputs to `/app/submission/REPRODUCE.txt`. Use `/app/work` for intermediate files.

Explain samples, weights, parameter normalizations, estimands, optimization and covariance, counterfactual baselines, inference conditions, and unfinished scope. Original-paper parameters, numbers, directions, and significance cannot replace your actual argument and estimates.

## Meaning of the tree and scope

Node types describe narrative functions; see `/app/node_types.json`. Edges organize the research argument and permit shared evidence across branches, iterative revision, and changes to analysis order. Preserve stored edge order; the nodes array may be reordered. Scoring matches actual content and supporting evidence, allowing topics of the same type to exchange places and multiple nodes to support a check. Evidence of related types may also support supplementary checks.

Research must use the supplied inputs and analyses completed in this run. Runtime network access is limited to model inference services. For compatible alternative models and statistical methods, explain comparable objects and derivation or identification conditions. Accompany binary results and figures with machine-readable numerical tables or text summaries; reconstruction instructions must list dependencies, random seeds, and complete commands.

## Research coverage

Analyze wage levels, catch-up slopes, and long-run conditions under permanent supply changes and continued inflows. Construct facts for male and female cohorts and state-level associations, then estimate native returns, immigrant skills, skill substitution elasticity, and relative demand trends. Aggregate skills must update with candidate structural parameters; optimization diagnostics and two-stage error propagation must produce actual outputs.

Use language observations to test construct compatibility, derive group substitution relationships, and conduct residual and genuine leave-one-state-out re-estimation prediction diagnostics. Counterfactuals separately address overall cohort gaps, growth, origin/education/conditional quality, representative skill paths, and individual heterogeneity. Compare female results and conduct informative checks of return migration, undercount/identity, co-ethnic networks, location choice, demand/skill functions, and education market boundaries. Synthesize channel explanations and external validity according to actual coverage.
