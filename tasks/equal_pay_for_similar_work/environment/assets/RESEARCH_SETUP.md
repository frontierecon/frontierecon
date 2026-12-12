# Institutional information and theoretical baseline

## Institutions and observation scope

The study concerns Chile's Law 20.348, announced in June 2009 and effective in November. Similar work across genders must receive equal pay; reasonable differences in skill, qualifications, suitability, responsibility, and productivity can justify different wages. April 2010 guidance clarified that the rule does not require equal pay for all employees of the same gender. Even an arbitrary pay difference between one man and one woman doing similar work at a firm may violate the rule.

Firms with at least 10 permanent contract workers need formal wage discrimination complaint procedures and must respond within 30 days. Firms with 10–49 permanent workers can face employee-month fines for violations; this penalty is weaker for firms with fewer than 10 permanent workers. The threshold counts permanent workers, while protection covers employees of different contract types at the firm. Firms with at least 200 permanent workers face additional job transparency requirements. Comparisons in this task must identify enforcement intensity; actual compliance cannot be inferred automatically from firm size.

Administrative records come from formal-sector unemployment insurance. January 2005 through December 2013 is a possible study period; raw files also contain earlier and later records. Observations are employee, employer, and earnings month. Taxable monthly earnings, gender, birth year-month, education, and contract, among others, are observed; occupation, hours, and complete complaint enforcement records are missing. Education and marital status may reflect 2020 registration or the last visible update; consider timing.

The task preparers compiled this institutional summary from the provided paper and data manual as given background. It does not imply that the respondent independently obtained the full law or enforcement statistics.

## Static baseline

Two homogeneous firms face a continuum of worker types (g,v). Group g is A or B, with A mass β≥1 and B mass 1. v lies in [0,1] and can be interpreted as firms' net willingness to pay, potentially reflecting both physical productivity and preferences. Each group conditional distribution Fg is absolutely continuous, with density bounded strictly above zero and below a finite upper bound; Eg denotes the group mean of v. The two distributions may differ.

Firm hiring returns are additive, with each worker contributing v−w. Wages are nonnegative and there are no hiring capacity constraints. Workers match to at most one firm, receive zero when unemployed, and prefer higher wages. Employment densities and wage schedules are measurable, and workers of the same type receive the same wage. Integrals for firm returns from group A must be multiplied by β. Group average wages are defined over all workers in the group, with unemployed workers contributing zero.

Stability uses the core concept. There is no feasible alternative employment and offer that strictly increases a deviating firm's profit while giving newly joining workers wages strictly above current wages. A firm may retain or dismiss employees, hire the unemployed, or poach from its competitor. Retained workers' wages cannot fall; poached workers must receive a strict raise.

Within a similar-work set, the equal-pay constraint prohibits an employer from simultaneously employing positive measures of both groups at different cross-group wages. It applies in both cross-group directions. If only one group is employed, heterogeneous within-group wages are allowed. Derive feasible wage schedules under this constraint, then check whether candidate allocations can be blocked. Reasonable alternatives may be used, with stability and comparability explained.

Study the competitive benchmark, existence and general allocations, profits and average wages of both groups, wage differences and ratios, and the relationship between simultaneous-offer noncooperative models and core results. No propositions or proofs are supplied here.

## Dynamic search and bargaining baseline

Time is discrete and infinite, and the policy arrives unexpectedly between periods −1 and 0. Before policy, mass β of A workers and mass 1 of B workers enter each period, with v distributions as above. There are n firms. After policy, nU≥1 firms are unconstrained and the remaining nC=n−nU are constrained. Existing contracts cannot be renegotiated without cost.

After policy, before hiring new entrants each period, constrained firms that still employ both groups choose in an exogenous order whether to employ A, employ B, or mix at a common wage w. Segregation is irreversible. Choosing one group dissolves matches with incumbent workers of the other group. The common wage cannot be below the wages promised to retained workers; workers whose willingness to pay is below the new wage or whose existing wage exceeds the new common wage are separated. Separated workers exit and are replaced by new workers of the same type with probability ρ∈[0,1]. Ordinary employed workers independently exit each period with probability d∈(0,1); unmatched entrants exit. All participants discount by δ∈[0,1).

Workers observe firms' choices before selecting search sets and ordering. Firms employing only the other group cannot bargain; mixed firms whose common wage exceeds v cannot match. A mixed firm's common wage provides an outside option whose present value must account for survival, future adjustments, and time to dismissal.

At negotiable firms, assume fractional bargaining over distributable surplus. Let V be expected total value if never endogenously dismissed, and U_next the outside option of bargaining with later firms. The worker obtains ∆U_next+(1−∆)V in this negotiation. ∆∈(0,1) denotes firm bargaining power. A mixed firm offers only its selected common wage; negotiations fail if its expected present value is below the later option. Derive optimal order and recursion from these rules.

Search intensity r_i^g is a positive weight. Within the negotiable set of same-group specialist and unconstrained firms, the first firm's search share is proportional to r_i^g. Workers may not engage in historical joint boycotts unrelated to payoffs, and a measure-zero worker's deviation does not affect firms' future decisions. Pure-strategy subgame-perfect equilibria may be studied.

Analyze how adjustment timing, incumbents and entrants, numbers of specialist firms for both groups, search skew, group total value, and initial composition affect outcomes. Extensions may include hiring capacity at unconstrained firms and breakdown risk in alternating offers. For empirical predictions, separately verify counts, total values, numbers of specialist firms, and unobserved search conditions.

## Task preparation boundary

Three conditional implementation branches in the original DAT have been adapted into pipeline and specification implementation checks for the complete task. They check this submission's own design; author designs, constructed rosters, and estimation snapshots are not supplied during execution. Contributions of shared pipelines and the same estimates are assessed by distinct functions.
