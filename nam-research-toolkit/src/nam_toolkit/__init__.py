"""
NAM Research Toolkit
====================

A comprehensive toolkit for analyzing New Approach Methodologies (NAM)
adoption in biomedical research literature.

This package provides tools for:
- Automated literature search and collection from PubMed
- PDF analysis and content extraction
- Statistical validation and power analysis
- Comparative analysis of NAM vs animal model usage
- Publication-ready visualizations and reports
"""

__version__ = "1.0.0"
__author__ = "NAM Research Team"
__license__ = "MIT"

from .core.search import PubMedSearchEngine
from .core.pdf_manager import PDFManager
from .analysis.statistical import StatisticalAnalyzer
from .analysis.comparative import ComparativeAnalyzer
from .visualization.plotter import ResearchPlotter

__all__ = [
    "PubMedSearchEngine",
    "PDFManager",
    "StatisticalAnalyzer",
    "ComparativeAnalyzer",
    "ResearchPlotter",
]
