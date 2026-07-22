"""Probability-distribution wrappers."""
from dataclasses import dataclass
from scipy import stats
@dataclass(frozen=True)
class NormalDistribution:
    mean: float = 0.0
    standard_deviation: float = 1.0
    def cdf(self, x: float) -> float: return float(stats.norm.cdf(x, self.mean, self.standard_deviation))
    def ppf(self, p: float) -> float: return float(stats.norm.ppf(p, self.mean, self.standard_deviation))
