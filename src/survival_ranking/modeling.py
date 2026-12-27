"""Penalized Cox proportional-hazards model using Breslow ties."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import logsumexp


class CoxPHRidge:
    """Small CPU Cox model for tabular features.

    Preprocessing is fitted on the training fold only. Larger predicted values
    indicate larger hazard (earlier progression risk). This implementation is
    intended as a transparent baseline, not a clinical prediction tool.
    """

    def __init__(self, penalty: float = 1.0, max_iter: int = 500):
        if penalty < 0:
            raise ValueError("penalty must be non-negative")
        self.penalty = float(penalty)
        self.max_iter = int(max_iter)
        self.columns_: list[str] = []
        self.median_: pd.Series | None = None
        self.mean_: pd.Series | None = None
        self.scale_: pd.Series | None = None
        self.coef_: np.ndarray | None = None
        self.optimization_: object | None = None

    def _frame(self, X) -> pd.DataFrame:
        frame = X.copy() if isinstance(X, pd.DataFrame) else pd.DataFrame(X)
        frame = frame.select_dtypes(include=[np.number]).replace([np.inf, -np.inf], np.nan)
        return frame.astype(float)

    def fit(self, X, duration, event):
        frame = self._frame(X)
        if frame.empty:
            raise ValueError("No numeric features available")
        t = np.asarray(duration, dtype=float)
        e = np.asarray(event, dtype=int)
        if len(frame) != len(t) or len(t) != len(e):
            raise ValueError("X, duration and event lengths differ")
        if not np.isfinite(t).all() or (t <= 0).any():
            raise ValueError("Durations must be finite and positive")
        if not np.isin(e, [0, 1]).all() or e.sum() == 0:
            raise ValueError("Event must be binary and contain at least one event")

        self.median_ = frame.median().fillna(0.0)
        frame = frame.fillna(self.median_)
        self.mean_ = frame.mean()
        self.scale_ = frame.std(ddof=0).replace(0, 1.0).fillna(1.0)
        z = ((frame - self.mean_) / self.scale_).to_numpy(dtype=float)
        self.columns_ = list(frame.columns)

        event_times = np.unique(t[e == 1])
        event_rows = [np.flatnonzero((t == time) & (e == 1)) for time in event_times]
        risk_rows = [np.flatnonzero(t >= time) for time in event_times]

        def objective(beta):
            eta = z @ beta
            loglik = 0.0
            gradient = np.zeros_like(beta)
            for events_at_time, at_risk in zip(event_rows, risk_rows):
                risk_eta = eta[at_risk]
                log_denom = logsumexp(risk_eta)
                weights = np.exp(risk_eta - log_denom)
                d = len(events_at_time)
                loglik += eta[events_at_time].sum() - d * log_denom
                gradient += z[events_at_time].sum(axis=0) - d * (weights @ z[at_risk])
            loss = -loglik + 0.5 * self.penalty * np.dot(beta, beta)
            grad = -gradient + self.penalty * beta
            return loss, grad

        result = minimize(
            objective, np.zeros(z.shape[1]), method="L-BFGS-B", jac=True,
            options={"maxiter": self.max_iter, "ftol": 1e-10},
        )
        if not np.isfinite(result.fun) or not np.isfinite(result.x).all():
            raise RuntimeError("Cox optimization returned non-finite parameters")
        self.coef_ = result.x
        self.optimization_ = result
        return self

    def predict_risk(self, X) -> np.ndarray:
        if self.coef_ is None or self.median_ is None:
            raise RuntimeError("Call fit before predict_risk")
        frame = self._frame(X).reindex(columns=self.columns_)
        frame = frame.fillna(self.median_)
        z = ((frame - self.mean_) / self.scale_).to_numpy(dtype=float)
        return z @ self.coef_
