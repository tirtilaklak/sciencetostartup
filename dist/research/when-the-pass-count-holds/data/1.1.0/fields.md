# Ledger dictionary

The composite run key is model and task. The repository column is the owner and repository prefix of the task ID. All CSV files have a header and use decimal integers, except strings and digests. Flags use 1 for true. One logical data row per line.

## results/runs.csv

All 500 runs. attempts excludes the initial state. missing counts gap −1. counts contains space-separated public pass totals starting with the baseline, with clipping and no display padding. zero is the public Zero_reg. flag. zrr also requires reaching the cap. raw_monotone and raw_rising test nondecrease and strict growth on untruncated pass counts, with absent pass fields read as zero. final_gap comes from the last log row.

The following fields are empty outside the primary cohort. paired counts adjacent pairs, stable_pairs those with matching ID sets. any_call accepts a matched normal pass then failed call without the roster, file and target restrictions. strict is any primary event. events counts all primary transitions. increasing and flat count affected pairs by direction of the clipped totals. tree_loss requires at least one primary event whose two snapshots and target also match on roster and Python test tree. fixed_path requires a constant roster and Python test tree throughout the observed run. reference_path extends fixed_path to the target. initial_loss means at least one affected test passed initially. unrecovered means at least one affected test lacked a passing call at the final observation.

## results/witnesses.csv

One row per qualifying run, step and test. before and after index adjacent archived reports. passes_before and passes_after are clipped counts. id_sha256 is SHA-256 of the full UTF-8 node ID without trailing newline. file_sha256 is the digest of the unchanged Python test source bytes. tree_match indicates that both adjacent Python test trees and rosters also matched the target. initial_pass and final_pass refer to that test. Recurring losses generate multiple rows. 322 rows reduce to 246 unique run and test combinations.

## Sensitivity and grouping

results/leave_one_out.csv omits one repository across all models. Each row gives the remaining numerator strict and denominator zero. results/summary.json contains all runs and each archive. The restricted counts raw_monotone, rising, single_step, fixed_path and reference_path are all conditional on zero. Their matching numerators are raw_losses, rising_losses, single_losses, fixed_losses and reference_losses. zrr_losses counts losses in ZRR runs. Counts over missing observations are never inferred.

The 95 adjacent pairs without stable rosters cannot establish a primary event. Even a pair with stable IDs can contain skips. A zero outcome says no qualifying witness was observed. It does not certify preservation.

## supplement/raw_counts.csv

Checker 1.1.0 adds one row for each model and task pair. Both sequences start at baseline and end at the last recorded attempt. The raw_counts column gives the logged pytest pass totals before clipping. A missing pass field contributes zero under the scoring rule. The gaps column preserves the logged gap, including −1 when unavailable. These numbers do not reconstruct which tests ran.

The cap equals the first pass count plus the first gap. Clip each total at the cap to reproduce counts. Compare raw_counts directly to compute the two raw trend flags. Clipping alone can conceal a decrease.
