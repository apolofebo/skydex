"""Sensitivity to the Gaia outer period and a deliberately offset orbital phase."""

import numpy as np
import pandas as pd
from replay import delay, G


def refit(training, epoch, cycle=0.0):
    t = np.r_[training.btjd.values, epoch]
    basis = np.column_stack([np.ones(len(t)), (t - 2600) / 1000, delay(t, cycle)])
    coef = np.linalg.lstsq(basis[:-1], training.offset_sec, rcond=None)[0]
    rms = np.mean((training.offset_sec - basis[:-1] @ coef) ** 2) ** 0.5
    return coef[-1], rms, basis[-1] @ coef


def main():
    tr = pd.read_csv("training.csv")
    observed = pd.read_csv("holdout.csv").iloc[0].corrected_s
    period = G.period
    epoch = 4380.613541495574
    records = []
    try:
        for k in [0, -1, 1, -2, 2]:
            G.period = period + k * G.period_error
            amp, rms, predicted = refit(tr, epoch)
            records.append(
                dict(
                    period_sigma=k,
                    period=G.period,
                    amplitude=amp,
                    training_rms_s=rms,
                    withheld_residual_s=observed - predicted,
                )
            )
    finally:
        G.period = period
    result = pd.DataFrame(records)
    print(result.to_string(index=False))
    result.to_csv("period_test.csv", index=False)
    phase = np.arange(1000) / 1000
    tests = np.array([refit(tr, epoch, d) for d in phase])
    close_train = tests[:, 1] <= tests[0, 1] + 1e-8
    close_pred = abs(tests[:, 2] - observed) <= abs(tests[0, 2] - observed) + 1e-8
    print(
        "At least as close in training, holdout, both among 1000 offsets",
        close_train.sum(),
        close_pred.sum(),
        (close_train & close_pred).sum(),
    )


if __name__ == "__main__":
    main()
