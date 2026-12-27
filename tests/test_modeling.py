import numpy as np
import pandas as pd

from survival_ranking.modeling import CoxPHRidge


def test_cox_model_fits_and_predicts_finite_risk():
    rng = np.random.default_rng(7)
    x = pd.DataFrame({"x1": rng.normal(size=80), "x2": rng.normal(size=80)})
    # Synthetic event/censoring times; this tests software behavior, not clinical validity.
    latent = np.exp(-0.7 * x["x1"].to_numpy() + 0.2 * x["x2"].to_numpy())
    duration = np.maximum(1.0, latent * rng.uniform(50, 250, size=80))
    event = rng.binomial(1, 0.75, size=80)
    model = CoxPHRidge(penalty=2.0).fit(x, duration, event)
    risk = model.predict_risk(x.iloc[:5])
    assert risk.shape == (5,)
    assert np.isfinite(risk).all()
