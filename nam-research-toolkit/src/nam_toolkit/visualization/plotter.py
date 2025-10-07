"""
Visualization tools for NAM research data.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Optional, Dict, List, Tuple

# Set style
sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 300
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["font.size"] = 10


class ResearchPlotter:
    """Creates publication-quality visualizations for research data."""

    def __init__(self, output_dir: Optional[Path] = None):
        """
        Initialize plotter.

        Args:
            output_dir: Directory to save plots
        """
        self.output_dir = Path(output_dir) if output_dir else Path.cwd()
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def plot_temporal_trend(
        self,
        data: pd.DataFrame,
        x_column: str = "Year",
        y_column: str = "Count",
        title: str = "Publication Trend Over Time",
        filename: str = "temporal_trend.png"
    ) -> Path:
        """
        Create temporal trend plot.

        Args:
            data: DataFrame with time series data
            x_column: X-axis column name
            y_column: Y-axis column name
            title: Plot title
            filename: Output filename

        Returns:
            Path to saved plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        # Plot line
        ax.plot(data[x_column], data[y_column], marker='o', linewidth=2, markersize=8)

        # Add trend line
        z = np.polyfit(data[x_column], data[y_column], 1)
        p = np.poly1d(z)
        ax.plot(data[x_column], p(data[x_column]), "--", alpha=0.5, color="red", label="Trend")

        ax.set_xlabel(x_column, fontsize=12, fontweight="bold")
        ax.set_ylabel(y_column, fontsize=12, fontweight="bold")
        ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches="tight")
        plt.close()

        return output_path

    def plot_comparative_trends(
        self,
        nam_data: pd.DataFrame,
        animal_data: pd.DataFrame,
        year_column: str = "Year",
        title: str = "NAM vs Animal Model Usage Trends",
        filename: str = "comparative_trends.png"
    ) -> Path:
        """
        Create comparative trend plot.

        Args:
            nam_data: NAM publication data
            animal_data: Animal model publication data
            year_column: Year column name
            title: Plot title
            filename: Output filename

        Returns:
            Path to saved plot
        """
        fig, ax = plt.subplots(figsize=(12, 7))

        # Count by year
        nam_counts = nam_data[year_column].value_counts().sort_index()
        animal_counts = animal_data[year_column].value_counts().sort_index()

        years = sorted(set(nam_counts.index) | set(animal_counts.index))
        nam_counts = nam_counts.reindex(years, fill_value=0)
        animal_counts = animal_counts.reindex(years, fill_value=0)

        # Plot lines
        ax.plot(years, nam_counts.values, marker='o', linewidth=2.5,
                markersize=10, label="NAM Methods", color="#2E86AB")
        ax.plot(years, animal_counts.values, marker='s', linewidth=2.5,
                markersize=10, label="Animal Models", color="#A23B72")

        ax.set_xlabel("Year", fontsize=13, fontweight="bold")
        ax.set_ylabel("Number of Publications", fontsize=13, fontweight="bold")
        ax.set_title(title, fontsize=15, fontweight="bold", pad=20)
        ax.legend(fontsize=11, frameon=True, shadow=True)
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches="tight")
        plt.close()

        return output_path

    def plot_distribution(
        self,
        data: pd.Series,
        title: str = "Data Distribution",
        xlabel: str = "Value",
        filename: str = "distribution.png",
        plot_type: str = "histogram"
    ) -> Path:
        """
        Create distribution plot.

        Args:
            data: Data series
            title: Plot title
            xlabel: X-axis label
            filename: Output filename
            plot_type: "histogram", "kde", or "both"

        Returns:
            Path to saved plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        if plot_type in ["histogram", "both"]:
            ax.hist(data.dropna(), bins=30, alpha=0.7, color="#2E86AB", edgecolor="black")

        if plot_type in ["kde", "both"]:
            data.dropna().plot(kind="kde", ax=ax, linewidth=2.5, color="#A23B72")

        ax.set_xlabel(xlabel, fontsize=12, fontweight="bold")
        ax.set_ylabel("Frequency", fontsize=12, fontweight="bold")
        ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches="tight")
        plt.close()

        return output_path

    def plot_bar_chart(
        self,
        data: Dict[str, int],
        title: str = "Comparison",
        xlabel: str = "Category",
        ylabel: str = "Count",
        filename: str = "bar_chart.png",
        horizontal: bool = False
    ) -> Path:
        """
        Create bar chart.

        Args:
            data: Dictionary of category: value pairs
            title: Plot title
            xlabel: X-axis label
            ylabel: Y-axis label
            filename: Output filename
            horizontal: Whether to create horizontal bars

        Returns:
            Path to saved plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        categories = list(data.keys())
        values = list(data.values())

        if horizontal:
            ax.barh(categories, values, color="#2E86AB", edgecolor="black", linewidth=1.2)
            ax.set_xlabel(ylabel, fontsize=12, fontweight="bold")
            ax.set_ylabel(xlabel, fontsize=12, fontweight="bold")
        else:
            ax.bar(categories, values, color="#2E86AB", edgecolor="black", linewidth=1.2)
            ax.set_xlabel(xlabel, fontsize=12, fontweight="bold")
            ax.set_ylabel(ylabel, fontsize=12, fontweight="bold")
            plt.xticks(rotation=45, ha="right")

        ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
        ax.grid(True, alpha=0.3, axis="y" if not horizontal else "x")

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches="tight")
        plt.close()

        return output_path

    def plot_heatmap(
        self,
        data: pd.DataFrame,
        title: str = "Correlation Heatmap",
        filename: str = "heatmap.png",
        annot: bool = True,
        cmap: str = "coolwarm"
    ) -> Path:
        """
        Create heatmap.

        Args:
            data: DataFrame to visualize
            title: Plot title
            filename: Output filename
            annot: Whether to annotate cells
            cmap: Color map

        Returns:
            Path to saved plot
        """
        fig, ax = plt.subplots(figsize=(10, 8))

        sns.heatmap(data, annot=annot, cmap=cmap, center=0, ax=ax,
                    linewidths=0.5, cbar_kws={"shrink": 0.8})

        ax.set_title(title, fontsize=14, fontweight="bold", pad=20)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches="tight")
        plt.close()

        return output_path

    def create_publication_figure(
        self,
        nam_data: pd.DataFrame,
        animal_data: pd.DataFrame,
        year_column: str = "Year",
        output_name: str = "figure_1_main"
    ) -> Path:
        """
        Create multi-panel publication figure.

        Args:
            nam_data: NAM publication data
            animal_data: Animal model data
            year_column: Year column name
            output_name: Output filename prefix

        Returns:
            Path to saved figure
        """
        fig = plt.figure(figsize=(16, 10))
        gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

        # Panel A: Comparative trends
        ax1 = fig.add_subplot(gs[0, :])
        nam_counts = nam_data[year_column].value_counts().sort_index()
        animal_counts = animal_data[year_column].value_counts().sort_index()

        years = sorted(set(nam_counts.index) | set(animal_counts.index))
        nam_counts = nam_counts.reindex(years, fill_value=0)
        animal_counts = animal_counts.reindex(years, fill_value=0)

        ax1.plot(years, nam_counts.values, marker='o', linewidth=2.5,
                 markersize=10, label="NAM Methods", color="#2E86AB")
        ax1.plot(years, animal_counts.values, marker='s', linewidth=2.5,
                 markersize=10, label="Animal Models", color="#A23B72")

        ax1.set_xlabel("Year", fontsize=12, fontweight="bold")
        ax1.set_ylabel("Number of Publications", fontsize=12, fontweight="bold")
        ax1.set_title("A. Temporal Trends in Research Methods", fontsize=13, fontweight="bold", loc="left")
        ax1.legend(fontsize=11)
        ax1.grid(True, alpha=0.3)

        # Panel B: Yearly distribution
        ax2 = fig.add_subplot(gs[1, 0])
        nam_data[year_column].value_counts().sort_index().plot(kind="bar", ax=ax2, color="#2E86AB")
        ax2.set_xlabel("Year", fontsize=12, fontweight="bold")
        ax2.set_ylabel("Count", fontsize=12, fontweight="bold")
        ax2.set_title("B. NAM Publications by Year", fontsize=13, fontweight="bold", loc="left")
        ax2.grid(True, alpha=0.3, axis="y")

        # Panel C: Growth rate comparison
        ax3 = fig.add_subplot(gs[1, 1])
        ratio = [animal_counts[y] / nam_counts[y] if nam_counts[y] > 0 else 0 for y in years]
        ax3.plot(years, ratio, marker='D', linewidth=2.5, markersize=8, color="#F18F01")
        ax3.axhline(y=1, color='r', linestyle='--', alpha=0.5, label="Equal usage")
        ax3.set_xlabel("Year", fontsize=12, fontweight="bold")
        ax3.set_ylabel("Ratio (Animal/NAM)", fontsize=12, fontweight="bold")
        ax3.set_title("C. Implementation Gap", fontsize=13, fontweight="bold", loc="left")
        ax3.legend(fontsize=10)
        ax3.grid(True, alpha=0.3)

        output_path = self.output_dir / f"{output_name}.png"
        plt.savefig(output_path, bbox_inches="tight", dpi=300)
        plt.close()

        return output_path
