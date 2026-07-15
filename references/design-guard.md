# MR Design Guard

This skill does not treat "run MR" as the first step. It checks design risk before execution.

## Required checks

### 1. Sample overlap risk

- Same biobank or heavily shared cohorts should trigger an overlap warning.
- Suspected overlap should push the workflow toward an overlap-aware lane such as MRlap, or at minimum a clearly labeled limitation note.

### 2. Ancestry compatibility

- Exposure and outcome ancestry should be recorded explicitly.
- Cross-ancestry combinations can be legitimate, but they must be intentional and discussed as a source of heterogeneity or instrument transfer risk.

### 3. Outcome scale

- Binary outcomes should be handled and reported on the log-odds scale before exponentiation.
- Continuous outcomes should preserve their scale and unit assumptions.

### 4. Direction sanity

- Check that the exposure and outcome have not been accidentally reversed.
- For disease-first requests, do not assume the disease must always be the outcome.

### 5. Regime fit

- Standard two-sample MR is not the right default for every task.
- The workflow should explicitly choose among standard MR, overlap-aware MR, cis/drug-target MR, MVMR, or report-only support.

## Output contract

The design guard should produce a compact decision record with:

- route chosen
- regime chosen
- major warnings
- unresolved assumptions
- whether execution is ready or blocked
