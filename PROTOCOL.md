# Equal-budget identifiability from rounded password-study aggregates

Fixed after full reading of Kuo, Romanosky and Cranor, SOUPS2006 (762 extracted lines including appendices), before local numerical outcome analysis. The original human study and attack software are not reproduced. No participant data, real credentials, attack dictionaries, online targets or new human experiments are used.

## Source inputs and interpretation gates

Section6 reports146control and144mnemonic respondents, and combined basic-plus-permuted dictionary success11% and4%, respectively. Table4 reports dictionaries of approximately1.2million and400,000entries. These are published dictionary-entry counts, not verified counts of distinct guesses after rules, hashes evaluated, wall-clock effort or matched guessing budgets. Consequently any nested-prefix budget analysis below is an explicitly hypothetical evaluation model; it does not retroactively establish the original experiment's actual guess schedule.

Use nearest-whole-percent rounding intervals [r−.5,r+.5) to enumerate all compatible integer success counts. This is a declared reconstruction assumption; authors did not publish their rounding convention. Do not silently replace printed percentages with inferred exact counts. Expose all feasible counts and recomputed proportions. No inferential test on the reconstructed counts is primary; convenience recruitment, differing dictionaries and unobserved per-participant records preclude a causal interpretation.

## Primary bounded question

Under a hypothetical fixed, nested, non-repeating guess ordering per condition, take each published combined success rate as coverage at a declared nominal budget (400000 mnemonic;1200000 control). At an equal400000budget, monotonicity alone bounds control coverage between0and its endpoint count; mnemonic coverage is its endpoint. At equal1200000budget, mnemonic coverage ranges from its endpoint to all144; control is its endpoint. Primary statistic is mnemonic-minus-control coverage at both common budgets, taking the union across rounding-compatible endpoint counts. These are sharp finite-cohort feasibility bounds under the declared model, not confidence intervals or empirical attack measurements. They compare different respondent groups and do not establish a password-generation treatment effect.

Also report every integer common budget in the small authored validation grid1..12 for two groups each1..8participants, arbitrary observed endpoint counts, nominal endpoints4and12. The analytical interval must match exhaustive unknown coverage enumeration. Report unidentifiability rather than choose a preferred method. No assumed concavity, uniform guessing, random passwords or linear interpolation. The source’s65%search-findable phrases are not observed crack success, and must not be substituted as an empirical upper bound without assumptions about transformations/coverage.

## Application extension

An evaluation-design workbench: distinguish dictionary entries, attempted distinct guesses and wall-clock time; inspect sharp bounds at equal budgets; compare the additional measurement needed to narrow them. A local-only authored trial ledger with synthetic candidate IDs and target IDs can demonstrate prefix coverage, duplicate-attempt counts and the effect of measuring the same distinct-guess budget. No password input or password-strength score. The ledger is an authored demonstration, not a replication dataset or evidence of how people select credentials.

Freeze this protocol before code/output. Save first outputs and code hashes; fresh run must reproduce byte-identical results. An independent checker enumerates finite target sets for small cohorts, rather than sharing the analytical bound function. Original PDF not redistributed. No outreach.
