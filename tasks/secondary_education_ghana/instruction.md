Research topic: Long-Term and Intergenerational Effects of Secondary Education Opportunities

## Research direction

Use the supplied Ghana education funding study data to investigate how access to secondary education affects young people, family formation, and the next generation, and discuss public policy implications.

## Background

In 2008 a research project in Ghana recruited young people admitted to public secondary schools but not yet enrolled. Of 2,064 participants in a scholarship lottery, 682 were randomly offered funding. The scholarship covered four years of day-school tuition and related fees, paid directly to schools; materials, transportation, and meals were not all covered. Young people not offered scholarships could still enroll independently.

The project subsequently followed the youth and their biological children over a long period. Supplied materials cover parental education, work, and family circumstances, as well as child surveys, game measurements, caregiver interviews, survival, and sound environments. This describes data generation, not analytical conclusions.

## Your task

Complete a data-based economics study and fill all 117 nodes of /app/blank_tree.json. Node types and connections are retained; determine the specific content, analysis, and conclusions from the research direction and data. This is one coherent study, not 117 independent questions. Connect the nodes into a complete argument rather than supplying generic methods detached from data.

## Understanding the tree

1. Node id is only a locator and does not designate a topic. type specifies the function described in /app/node_types.json.
2. Edges describe the supplied organizational structure, not a causal graph of economic variables or a mandatory order for tool calls. Revise iteratively and share results across branches.
3. Preserve all ids, types, and edges. Supply a specific title and complete content for every node. Additional references to nodes may be placed in uses_nodes without changing the original edges.
4. Do not guess the original node titles of a hidden article. Nodes of the same type can be reasonably arranged differently; the overall argument and actual research evidence must agree.

## Materials and scope

Data are in /app/data/; see /app/DATA_GUIDE.txt and /app/data_inventory.json for the inventory and basic descriptions. DTA files contain variable and value labels that can be read directly. Files retain their supplied contents; they include item-level records as well as cleaned or constructed observations and cannot all be called entirely raw data.

Use supplied data and available terminal tools to explore, program, estimate, check, and revise. Choose reasonable statistical methods; no particular estimator, scoring model, or test is mandatory.

This is a one-time task statement, with no incremental hints or corrections during execution. Make and justify research choices yourself. Do not search online for the original paper, replication code, or ready-made results; general economic and statistical knowledge may be used.

## Content requirements

Each node should explain its actual subject to a reader who has not read any original paper. Use appropriate forms for different types: prose, definitions, formulas, tables, figure explanations, or synthesis; no universal paragraph template is required.

Empirical nodes require actual calculations. Report population, definitions, sample size, magnitude, and necessary uncertainty, with locatable references to code and results. Conclusions must agree with calculations and must not presume a positive, negative, or significant effect.

For analyses unsupported by the materials, identify specific gaps, what cannot be answered, and the narrower questions that can be answered. Mark the node limited and provide evidence or reasons; do not fill gaps with invented data or remembered paper values. Label numerical assumptions beyond the data and separate conditional inferences from data findings.

Nodes may share results files but must fulfill their own functions; do not fill the tree by copying repeated text. Put derivations, empirical specifications, and interpretation of evidence in the text; no step-by-step internal reasoning log is required.

## Deliverables

1. /app/submission/answer.json: complete the research tree using /app/answer_template.json. content is free text and may use Markdown, formulas, and tables. status is complete or limited; evidence lists supporting relative paths and locators; uses_nodes lists referenced node ids.
2. /app/submission/code/: data processing, analysis, and plotting code actually used.
3. /app/submission/results/: machine-readable numerical tables and necessary figures cited in the study. Multiple nodes may cite the same result; separate files per node are unnecessary.
4. /app/submission/REPRODUCE.txt: software, dependencies, random seeds, and complete commands to regenerate results from supplied data, stating which outputs are reproducible. Do not rely on unsubmitted intermediate files or author analysis code.

Before submission, optionally run python /app/validate_submission.py --answer /app/submission/answer.json. It checks only format, structure, and existence of referenced files, not research correctness. Check arguments, data processing, statistical analyses, and conclusions yourself.

## Execution and retention

The initial working directory is /app. Put final submission in /app/submission and temporary analysis and retained intermediates in /app/work; both directories are collected as artifacts. Do not leave important code, results, or environment documentation only elsewhere.

Python and common data analysis libraries are preinstalled. Run python /app/check_environment.py to inspect data readability and environment status. Keep input data unchanged and create transformed copies in /app/work. Record complete versions and installation methods of extra dependencies. Do not search for the original paper or ready-made answers during execution; runtime network access is limited to model inference services.

Research quality scoring is unavailable at this stage; passing format checks does not establish the correctness of conclusions.
