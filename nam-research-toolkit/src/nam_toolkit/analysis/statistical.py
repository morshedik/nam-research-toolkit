"""
Statistical analysis tools for NAM research.
"""

import numpy as np
import pandas as pd
from scipy import stats
from typing import Dict, Tuple, Optional
import warnings


class StatisticalAnalyzer:
    """Performs statistical analysis and power calculations for research data."""

    def __init__(self):
        """Initialize statistical analyzer."""
        self.results = {}

    def calculate_power_analysis(
        self,
        sample_size: int,
        effect_size: float = 0.5,
        alpha: float = 0.05,
        test_type: str = "two-tailed"
    ) -> Dict:
        """
        Calculate statistical power for given sample size.

        Args:
            sample_size: Number of samples
            effect_size: Cohen's d effect size
            alpha: Significance level
            test_type: "two-tailed" or "one-tailed"

        Returns:
            Dictionary with power analysis results
        """
        from statsmodels.stats.power import TTestIndPower

        analysis = TTestIndPower()

        # Calculate power
        power = analysis.solve_power(
            effect_size=effect_size,
            nobs1=sample_size,
            alpha=alpha,
            ratio=1.0,
            alternative="two-sided" if test_type == "two-tailed" else "larger"
        )

        # Calculate minimum detectable effect
        mde = analysis.solve_power(
            power=0.80,
            nobs1=sample_size,
            alpha=alpha,
            ratio=1.0,
            alternative="two-sided" if test_type == "two-tailed" else "larger"
        )

        return {
            "sample_size": sample_size,
            "effect_size": effect_size,
            "alpha": alpha,
            "power": round(power, 4),
            "minimum_detectable_effect": round(mde, 4),
            "adequate_power": power >= 0.80
        }

    def perform_trend_analysis(
        self,
        data: pd.DataFrame,
        time_column: str = "Year",
        value_column: str = "Count"
    ) -> Dict:
        """
        Perform trend analysis over time.

        Args:
            data: DataFrame with time series data
            time_column: Name of time column
            value_column: Name of value column

        Returns:
            Dictionary with trend analysis results
        """
        # Prepare data
        x = pd.to_numeric(data[time_column], errors="coerce")
        y = pd.to_numeric(data[value_column], errors="coerce")

        # Remove NaN values
        mask = ~(np.isnan(x) | np.isnan(y))
        x = x[mask].values
        y = y[mask].values

        # Linear regression
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)

        # Mann-Kendall trend test
        mk_result = self._mann_kendall_test(y)

        return {
            "slope": round(slope, 4),
            "intercept": round(intercept, 4),
            "r_squared": round(r_value ** 2, 4),
            "p_value": round(p_value, 4),
            "significant": p_value < 0.05,
            "trend_direction": "increasing" if slope > 0 else "decreasing",
            "mann_kendall": mk_result
        }

    def _mann_kendall_test(self, data: np.ndarray) -> Dict:
        """
        Perform Mann-Kendall trend test.

        Args:
            data: Time series data

        Returns:
            Dictionary with test results
        """
        n = len(data)
        s = 0

        for i in range(n - 1):
            for j in range(i + 1, n):
                s += np.sign(data[j] - data[i])

        # Variance
        var_s = n * (n - 1) * (2 * n + 5) / 18

        # Z-score
        if s > 0:
            z = (s - 1) / np.sqrt(var_s)
        elif s < 0:
            z = (s + 1) / np.sqrt(var_s)
        else:
            z = 0

        # P-value
        p_value = 2 * (1 - stats.norm.cdf(abs(z)))

        return {
            "tau": round(s / (n * (n - 1) / 2), 4),
            "z_score": round(z, 4),
            "p_value": round(p_value, 4),
            "trend": "increasing" if z > 0 else "decreasing" if z < 0 else "no trend"
        }

    def compare_groups(
        self,
        group1: pd.Series,
        group2: pd.Series,
        test_type: str = "t-test"
    ) -> Dict:
        """
        Compare two groups statistically.

        Args:
            group1: First group data
            group2: Second group data
            test_type: "t-test", "mann-whitney", or "chi-square"

        Returns:
            Dictionary with comparison results
        """
        if test_type == "t-test":
            statistic, p_value = stats.ttest_ind(group1, group2, nan_policy="omit")
            test_name = "Independent t-test"

        elif test_type == "mann-whitney":
            statistic, p_value = stats.mannwhitneyu(
                group1.dropna(),
                group2.dropna(),
                alternative="two-sided"
            )
            test_name = "Mann-Whitney U test"

        else:
            raise ValueError(f"Unknown test type: {test_type}")

        # Effect size (Cohen's d)
        mean1, mean2 = group1.mean(), group2.mean()
        std1, std2 = group1.std(), group2.std()
        pooled_std = np.sqrt((std1 ** 2 + std2 ** 2) / 2)
        cohens_d = (mean1 - mean2) / pooled_std if pooled_std > 0 else 0

        return {
            "test": test_name,
            "statistic": round(statistic, 4),
            "p_value": round(p_value, 4),
            "significant": p_value < 0.05,
            "cohens_d": round(cohens_d, 4),
            "group1_mean": round(mean1, 4),
            "group2_mean": round(mean2, 4),
            "group1_std": round(std1, 4),
            "group2_std": round(std2, 4)
        }

    def calculate_descriptive_stats(self, data: pd.Series) -> Dict:
        """
        Calculate descriptive statistics.

        Args:
            data: Data series

        Returns:
            Dictionary with descriptive statistics
        """
        return {
            "count": int(data.count()),
            "mean": round(data.mean(), 4),
            "median": round(data.median(), 4),
            "std": round(data.std(), 4),
            "min": round(data.min(), 4),
            "max": round(data.max(), 4),
            "q25": round(data.quantile(0.25), 4),
            "q75": round(data.quantile(0.75), 4),
            "iqr": round(data.quantile(0.75) - data.quantile(0.25), 4)
        }

    def validate_sample_size(
        self,
        current_size: int,
        target_power: float = 0.80,
        effect_size: float = 0.5,
        alpha: float = 0.05
    ) -> Dict:
        """
        Validate if sample size is adequate.

        Args:
            current_size: Current sample size
            target_power: Desired statistical power
            effect_size: Expected effect size
            alpha: Significance level

        Returns:
            Dictionary with validation results
        """
        from statsmodels.stats.power import TTestIndPower

        analysis = TTestIndPower()

        # Calculate required sample size
        required_size = analysis.solve_power(
            effect_size=effect_size,
            power=target_power,
            alpha=alpha,
            ratio=1.0,
            alternative="two-sided"
        )

        # Calculate current power
        current_power = analysis.solve_power(
            effect_size=effect_size,
            nobs1=current_size,
            alpha=alpha,
            ratio=1.0,
            alternative="two-sided"
        )

        return {
            "current_sample_size": current_size,
            "required_sample_size": int(np.ceil(required_size)),
            "current_power": round(current_power, 4),
            "target_power": target_power,
            "adequate": current_power >= target_power,
            "additional_samples_needed": max(0, int(np.ceil(required_size)) - current_size)
        }
