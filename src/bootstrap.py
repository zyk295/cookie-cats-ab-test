import numpy as np


def bootstrap_rounds(control, treatment, *, n_boot=2000, seed=42):
    """
    Estimate the mean difference in game rounds per player
    using independent bootstrap resampling.

    Difference = treatment - control.
    """

    control = np.asarray(control)
    treatment = np.asarray(treatment)

    # Initialize random number generator
    rng = np.random.default_rng(seed)

    # Store bootstrap differences
    diffs = np.empty(n_boot)

    for i in range(n_boot):

        # Resample each group independently
        c = rng.choice(
            control,
            size=len(control),
            replace=True
        )

        t = rng.choice(
            treatment,
            size=len(treatment),
            replace=True
        )

        # Calculate difference in means
        diffs[i] = t.mean() - c.mean()

    # Calculate 95% percentile confidence interval
    low, high = np.percentile(diffs, [2.5, 97.5])

    # Summarize results
    summary = {
        "n_30": len(control),
        "n_40": len(treatment),
        "mean_30": control.mean(),
        "mean_40": treatment.mean(),
        "diff": treatment.mean() - control.mean(),
        "ci_low": low,
        "ci_high": high
    }

    return summary, diffs
