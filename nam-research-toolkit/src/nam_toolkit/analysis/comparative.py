"""
Comparative analysis tools for NAM vs animal model research.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
from .statistical import StatisticalAnalyzer


class ComparativeAnalyzer:
    """Analyzes and compares NAM adoption vs animal model usage."""

    def __init__(self):
        """Initialize comparative analyzer."""
        self.stats = StatisticalAnalyzer()

    def compare_temporal_trends(
        self,
        nam_data: pd.DataFrame,
        animal_data: pd.DataFrame,
        year_column: str = "Year"
    ) -> Dict:
        """
        Compare temporal trends between NAM and animal models.

        Args:
            nam_data: DataFrame with NAM publication data
            animal_data: DataFrame with animal model publication data
            year_column: Name of year column

        Returns:
            Dictionary with comparative trend analysis
        """
        # Count papers per year
        nam_counts = nam_data[year_column].value_counts().sort_index()
        animal_counts = animal_data[year_column].value_counts().sort_index()

        # Align indices
        years = sorted(set(nam_counts.index) | set(animal_counts.index))
        nam_counts = nam_counts.reindex(years, fill_value=0)
        animal_counts = animal_counts.reindex(years, fill_value=0)

        # Trend analysis
        nam_trend_df = pd.DataFrame({"Year": nam_counts.index, "Count": nam_counts.values})
        animal_trend_df = pd.DataFrame({"Year": animal_counts.index, "Count": animal_counts.values})

        nam_trend = self.stats.perform_trend_analysis(nam_trend_df)
        animal_trend = self.stats.perform_trend_analysis(animal_trend_df)

        # Calculate growth rates
        nam_growth = self._calculate_growth_rate(nam_counts)
        animal_growth = self._calculate_growth_rate(animal_counts)

        return {
            "nam_trend": nam_trend,
            "animal_trend": animal_trend,
            "nam_growth_rate": nam_growth,
            "animal_growth_rate": animal_growth,
            "comparative_ratio": {
                year: round(nam_counts[year] / animal_counts[year] if animal_counts[year] > 0 else 0, 4)
                for year in years
            }
        }

    def analyze_adoption_gap(
        self,
        nam_count: int,
        animal_count: int,
        total_research_count: Optional[int] = None
    ) -> Dict:
        """
        Analyze the gap between NAM adoption and animal model usage.

        Args:
            nam_count: Number of NAM papers
            animal_count: Number of animal model papers
            total_research_count: Total papers (if available)

        Returns:
            Dictionary with gap analysis
        """
        total = total_research_count or (nam_count + animal_count)

        nam_percentage = (nam_count / total) * 100 if total > 0 else 0
        animal_percentage = (animal_count / total) * 100 if total > 0 else 0

        gap_ratio = animal_count / nam_count if nam_count > 0 else float('inf')

        return {
            "nam_count": nam_count,
            "animal_count": animal_count,
            "total_count": total,
            "nam_percentage": round(nam_percentage, 2),
            "animal_percentage": round(animal_percentage, 2),
            "gap_ratio": round(gap_ratio, 2) if gap_ratio != float('inf') else "∞",
            "gap_description": self._describe_gap(gap_ratio)
        }

    def _describe_gap(self, ratio: float) -> str:
        """Describe the gap between animal and NAM usage."""
        if ratio == float('inf'):
            return "No NAM usage detected"
        elif ratio > 10:
            return "Very large gap - animal models dominate"
        elif ratio > 5:
            return "Large gap - animal models heavily favored"
        elif ratio > 2:
            return "Moderate gap - animal models preferred"
        elif ratio > 1:
            return "Small gap - animal models slightly more common"
        elif ratio == 1:
            return "Equal usage"
        else:
            return "NAM methods more common"

    def _calculate_growth_rate(self, counts: pd.Series) -> Dict:
        """Calculate growth rate statistics."""
        if len(counts) < 2:
            return {"annual_growth_rate": 0, "total_growth": 0}

        # Calculate year-over-year growth
        growth_rates = []
        for i in range(1, len(counts)):
            if counts.iloc[i-1] > 0:
                growth = ((counts.iloc[i] - counts.iloc[i-1]) / counts.iloc[i-1]) * 100
                growth_rates.append(growth)

        # Calculate compound annual growth rate (CAGR)
        first_value = counts.iloc[0] if counts.iloc[0] > 0 else 1
        last_value = counts.iloc[-1]
        years = len(counts) - 1

        cagr = ((last_value / first_value) ** (1 / years) - 1) * 100 if years > 0 else 0

        return {
            "annual_growth_rate": round(np.mean(growth_rates) if growth_rates else 0, 2),
            "cagr": round(cagr, 2),
            "total_growth": round(((last_value - first_value) / first_value) * 100 if first_value > 0 else 0, 2)
        }

    def identify_research_domains(
        self,
        metadata: pd.DataFrame,
        keyword_column: str = "Keywords",
        top_n: int = 10
    ) -> Dict:
        """
        Identify top research domains from keywords.

        Args:
            metadata: Paper metadata
            keyword_column: Name of keywords column
            top_n: Number of top domains to return

        Returns:
            Dictionary with domain analysis
        """
        # Extract and count keywords
        all_keywords = []

        for keywords in metadata[keyword_column].dropna():
            if isinstance(keywords, str):
                # Split on common delimiters
                kw_list = [kw.strip() for kw in keywords.replace(";", ",").split(",")]
                all_keywords.extend([kw.lower() for kw in kw_list if kw])

        # Count frequencies
        keyword_counts = pd.Series(all_keywords).value_counts()

        # Group by research domain (simplified)
        domains = self._categorize_keywords(keyword_counts.head(50))

        return {
            "top_keywords": keyword_counts.head(top_n).to_dict(),
            "domains": domains,
            "total_unique_keywords": len(keyword_counts)
        }

    def _categorize_keywords(self, keywords: pd.Series) -> Dict:
        """Categorize keywords into research domains."""
        domain_terms = {
            "Cancer": ["cancer", "tumor", "oncology", "carcinoma", "melanoma"],
            "Neuroscience": ["neuron", "brain", "neural", "alzheimer", "parkinson"],
            "Toxicology": ["toxicity", "toxic", "toxicology", "genotox", "cytotox"],
            "Drug Development": ["drug", "therapeutic", "pharmacology", "screening"],
            "Organoid": ["organoid", "spheroid", "3d culture", "organ-on-chip"],
            "Stem Cell": ["stem cell", "ipsc", "pluripotent", "differentiation"],
            "Tissue Engineering": ["tissue", "scaffold", "biomaterial", "bioprinting"]
        }

        domain_counts = {domain: 0 for domain in domain_terms}

        for keyword, count in keywords.items():
            for domain, terms in domain_terms.items():
                if any(term in keyword.lower() for term in terms):
                    domain_counts[domain] += count

        # Sort by count
        sorted_domains = dict(sorted(domain_counts.items(), key=lambda x: x[1], reverse=True))

        return {k: v for k, v in sorted_domains.items() if v > 0}

    def calculate_adoption_metrics(
        self,
        current_nam: int,
        current_animal: int,
        baseline_nam: int,
        baseline_animal: int
    ) -> Dict:
        """
        Calculate adoption rate metrics.

        Args:
            current_nam: Current NAM paper count
            current_animal: Current animal paper count
            baseline_nam: Baseline NAM paper count
            baseline_animal: Baseline animal paper count

        Returns:
            Dictionary with adoption metrics
        """
        # Calculate changes
        nam_change = current_nam - baseline_nam
        animal_change = current_animal - baseline_animal

        # Calculate rates
        nam_rate = (nam_change / baseline_nam * 100) if baseline_nam > 0 else 0
        animal_rate = (animal_change / baseline_animal * 100) if baseline_animal > 0 else 0

        # Market share change
        baseline_total = baseline_nam + baseline_animal
        current_total = current_nam + current_animal

        baseline_share = (baseline_nam / baseline_total * 100) if baseline_total > 0 else 0
        current_share = (current_nam / current_total * 100) if current_total > 0 else 0

        share_change = current_share - baseline_share

        return {
            "nam_absolute_change": nam_change,
            "animal_absolute_change": animal_change,
            "nam_growth_rate": round(nam_rate, 2),
            "animal_growth_rate": round(animal_rate, 2),
            "baseline_nam_share": round(baseline_share, 2),
            "current_nam_share": round(current_share, 2),
            "share_change": round(share_change, 2),
            "adoption_momentum": "accelerating" if nam_rate > animal_rate else "decelerating"
        }
