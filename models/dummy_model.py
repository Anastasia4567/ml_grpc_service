import math
from typing import List


class DummyModel:

    def __init__(self, weights: List[float], bias: float):
        self.weights = weights
        self.bias = bias

    @property
    def n_features(self) -> int:
        return len(self.weights)

    def _logit(self, features: List[float]) -> float:
        z = sum(w * x for w, x in zip(self.weights, features)) + self.bias
        return z

    def predict_proba(self, X: List[List[float]]):

        probs = []
        for features in X:
            if len(features) != self.n_features:
                raise ValueError(
                    f"Expected {self.n_features} features, got {len(features)}"
                )
            z = self._logit(features)
            p1 = 1.0 / (1.0 + math.exp(-z))
            p0 = 1.0 - p1
            probs.append([p0, p1])
        return probs
