# Historical experiment and field-data protocols

The experiment uses a binary fixed firm state G/B. Conditional on state, signals are independent across periods, with discretized normal conditional distributions and means 100 and 0 respectively. The firm pool contains 20 firms; the prior is determined by the number of G firms. Use the recorded prior, standard deviation, and signal value for each round. Baseline has eight DGPs and five parts. Participants report prior beliefs about the state, beliefs after observing a signal, prior expectations of a future signal, future expectations after observing a signal, and answers to an expectation-formation question without a new signal.

Matched inference and prediction rounds for the same person use the same realized signal. DGP order is randomized; part order puts priors before posteriors and expectation formation after inference, with possible orders 12345, 12534, and 34125. Each page has an eight-second minimum. One randomly selected question earns a bonus under a quadratic scoring rule; comprehension mistakes must be corrected before proceeding. The signal growth framing and order records are retained. Original comprehension errors can be used in sample-selection diagnostics.

The actual firm pool in the expectation-formation question derives from earlier inference responses. The number of G firms is an integer, so the actual pool proportion `prior3` may differ from the earlier response due to rounding. Define the benchmark using the actual pool and actual conditional means, and separately record rounding error. Baseline and Nudge have separate EF data.

## Treatment differences

Deterministic Outcome uses a differently named prediction variable whose outcome is determined by state: 100 for G and 0 for B. State and signal processes remain as in Baseline. A shared latent state still exists.

Binary Signal uses up/down signals and asks for the probability of a future up in the prediction question. Across the eight DGPs, Pr(G) is respectively 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.8, 0.2; Pr(up|G) is 0.6, 0.7, 0.8, 0.9, 0.7, 0.55, 0.7, 0.7; and Pr(up|B) is 0.4, 0.3, 0.2, 0.1, 0.45, 0.3, 0.3, 0.3. Verify raw fields, units, and signal codes question by question; construct benchmarks separately for continuous and binary treatments.

Nudge shows inference and prediction sequentially on the same page. The inference answer remains visible and can be revised before prediction submission; each question has a minimum time. EF still shows no new signal. Retain separate sample-selection views for different analyses. EF accounting excludes the midpoint using the corresponding prediction question's `signal2`; the author's EF-function-fitting specification excludes it using `signal1`. Report both views separately.

More Similar calls signals and future outcomes profit and calls the state profitability, defined as the 0/100 state of long-run average profit. The inference question asks for expected profitability conditional on the signal. DGPs are the same as Baseline.

Less Similar changes the predicted outcome to up/down determined by the state and asks the probability of future up. Semantics, outcome space, and statistical object change jointly with treatment. Timing data change the temporal position of the queried outcome relative to the observed signal; retain past/future targets according to actual parts and fields.

## Theoretical and statistical research scope

Study Bayesian normative benchmarks and internal consistency when the same posterior generates different answers. Separately define directional signal updating, absolute updating, paired differences, response classifications, rule hits, and person-level composition. Experimental inputs retain workbook and CSV formats; backend correct answers, pattern classifications, and bonus fields have been isolated. Participant responses, DGPs, comprehension questions, and process fields are retained; researchers construct their own analysis variables.

You may construct statistical targets, alternative candidate statistics, and a choice model for representational similarity. One comparable primitive adds independent, common-scale Gumbel disturbances to each candidate's log perceived precision, then selects the maximum. Declare scale, normalization, and parameter meanings; derive choice probabilities and competition from the actual model.

## Field data

SPF provides individual forecasts and real-time macroeconomic data. Study revisions from 1968Q4 through 2022Q4 by the same forecaster for the same target quarter, targeting next-quarter year-over-year GDP growth. Verify time markers and real-time vintages in the macro files.

IIO consists of repeated cross-sections of 12-month-ahead return forecasts from 1998 through 2007. `ubs.txt` and `marketret_q.dta` provide the survey and market return starting points. The historical proxy uses a 48-month return window from t−60 to t−12; recent realizations use t−12 to t. The survey does not observe individuals' old forecasts, so explain proxy construction and error.

The anonymous tree has four roots; preserve the research outputs of each branch. All task materials are supplied together; evaluate designs in light of currently visible information and historical adaptation.

## Given expectation-formation function family

You may use the one-parameter Goldstein–Einhorn family `f_gamma(p) = 100 * p**gamma / (p**gamma + (1-p)**gamma)`, where `p` is the actual firm-pool probability from 0 to 1 and `gamma>0`, with response error specified separately. If using this family, estimate its parameter and precision from the EF responses here, then hold actual inference posteriors fixed to test its predictions and limits. Explain differences in comparison objects and bounds for compatible alternative function families.
