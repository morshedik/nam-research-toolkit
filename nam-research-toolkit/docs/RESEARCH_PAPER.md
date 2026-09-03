# Research Paper Documentation

## Associated Research

This toolkit was developed alongside the research paper:

**"Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development"**

## Paper Location

The complete manuscript is available in this directory:
- **File**: `Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development.docx`
- **Format**: Microsoft Word (.docx)

## Abstract

This research quantifies the implementation gap between traditional animal models and New Approach Methodologies (NAMs) in biomedical research and drug development. Through systematic analysis of scientific literature from 2020-2024, we demonstrate the current state of NAM adoption and identify barriers to implementation.

## Research Methodology

The study employed the NAM Research Toolkit to:

1. **Literature Search**: Systematic PubMed queries for both animal model and NAM publications
2. **Data Collection**: Automated PDF download and metadata extraction (n=120 animal model papers)
3. **Statistical Analysis**: Power analysis, trend analysis, and comparative statistics
4. **Visualization**: Publication-quality figures for manuscript submission
5. **Gap Analysis**: Quantitative comparison of animal vs NAM methodology adoption

## Key Findings

### Temporal Trends
- Analysis of publication trends (2020-2024)
- Year-over-year growth rates
- Statistical significance testing

### Geographic Distribution
- Global research distribution
- Regional variations in methodology adoption
- Institutional analysis

### Disease Areas
- Distribution across therapeutic areas
- NAM applicability by disease type
- Research focus areas

### Impact Analysis
- Journal impact factor distribution
- Publication quality metrics
- Citation patterns

## Reproducibility

All analyses are fully reproducible using this toolkit:

### Setup
```python
from nam_toolkit.core import NAMPipeline

pipeline = NAMPipeline(
    project_name="NAM_Research_120_Papers",
    email="your.email@example.com"
)
```

### Literature Search
```python
# Search for animal model papers
animal_results = pipeline.run_literature_search(
    query="animal model AND (mouse OR rat OR zebrafish)",
    years="2020-2024",
    max_results=200
)

# Search for NAM papers
nam_results = pipeline.run_literature_search(
    query="organoid OR organ-on-chip OR 3D cell culture",
    years="2020-2024",
    max_results=200
)
```

### Analysis
```python
from nam_toolkit.analysis import ComparativeAnalyzer, StatisticalAnalyzer

# Comparative analysis
analyzer = ComparativeAnalyzer()
trends = analyzer.compare_temporal_trends(
    nam_data=nam_results["metadata"],
    animal_data=animal_results["metadata"]
)

gap = analyzer.analyze_adoption_gap(
    nam_count=len(nam_results["pmids"]),
    animal_count=len(animal_results["pmids"])
)

# Statistical validation
stats = StatisticalAnalyzer()
power = stats.calculate_power_analysis(
    sample_size=120,
    effect_size=0.5,
    alpha=0.05
)
```

### Visualization
```python
from nam_toolkit.visualization import ResearchPlotter

plotter = ResearchPlotter(output_dir="./figures")

# Generate publication figure
figure = plotter.create_publication_figure(
    nam_data=nam_results["metadata"],
    animal_data=animal_results["metadata"]
)
```

## Data Availability

### Example Data
Sample data from this research is available in `examples/`:
- `examples/sample_data/search_results.json` - Complete search results
- `examples/sample_data/paper_download_list_120.csv` - Paper metadata
- `examples/case_studies/*.png` - All manuscript figures

### Complete Dataset
The complete dataset including:
- 120 animal model papers (2020-2024)
- Full-text PDFs (where available)
- Extracted metadata
- Statistical analysis results

Available in the generated research project: `NAM_Research_120_Papers/`

## Citation

If you use this research or toolkit, please cite:

```bibtex
@article{nam_implementation_gap_2024,
  title={Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development},
  author={Kourosh Morshedy},
  year={2024},
  journal={[To be published]},
  note={Analysis conducted using NAM Research Toolkit v1.0.0}
}
```

For the toolkit itself:

```bibtex
@software{nam_research_toolkit,
  title={NAM Research Toolkit: Automated Analysis of New Approach Methodologies in Biomedical Literature},
  author={Kourosh Morshedy},
  year={2024},
  version={1.0.0},
  url={https://github.com/morshedik/nam-research-toolkit}
}
```

## Contact

For questions about the research or methodology:
- Open an issue: https://github.com/morshedik/nam-research-toolkit/issues
- Email: morshedik@users.noreply.github.com

## Supplementary Materials

### Jupyter Notebooks
Complete analysis notebooks are available in `notebooks/examples/`:
- `NAM FINAL part 1.ipynb` - Animal model analysis pipeline
- `NAM FINAL part 2.ipynb` - NAM adoption comparative analysis

### Visualizations
All manuscript figures are available in `examples/case_studies/`:
- Timeline analysis
- Animal species distribution
- Disease area analysis
- Geographic distribution
- Impact factor analysis
- Sample size distributions
- Research dashboard

## Related Work

This research builds upon and extends existing literature on:
- NAM technology development
- Alternative testing methods
- 3R principles (Replace, Reduce, Refine)
- Translational medicine
- Drug development methodology

## Acknowledgments

This research was conducted using:
- NCBI PubMed API
- Open-access repositories (PMC, Unpaywall, Europe PMC)
- Python scientific computing ecosystem
- NAM Research Toolkit (this software)
