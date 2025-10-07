# NAM Research Toolkit - Examples

This directory contains example data, case studies, and tutorial notebooks demonstrating the use of the NAM Research Toolkit.

## Directory Structure

```
examples/
├── README.md                           # This file
├── case_studies/                       # Real-world case studies
│   ├── manuscript_animals.png         # Animal model usage visualization
│   ├── manuscript_dashboard.png       # Research dashboard
│   ├── manuscript_disease.png         # Disease area analysis
│   ├── manuscript_geographic.png      # Geographic distribution
│   ├── manuscript_impact.png          # Impact factor analysis
│   ├── manuscript_samples.png         # Sample distribution
│   └── manuscript_timeline.png        # Temporal trends
└── sample_data/                        # Example datasets
    ├── search_results.json            # PubMed search results (120 papers)
    └── paper_download_list_120.csv    # Paper metadata CSV
```

## Case Study: NAM Implementation Gap Analysis

The visualizations in `case_studies/` are from a comprehensive research study:

**"Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development"**

This study analyzed 120 papers on animal model usage (2020-2024) to quantify the adoption gap between traditional animal models and NAM technologies.

### Key Findings Visualized:

1. **manuscript_timeline.png**: Temporal trends in research publications
2. **manuscript_animals.png**: Distribution of animal species used in research
3. **manuscript_disease.png**: Disease areas using animal models
4. **manuscript_geographic.png**: Geographic distribution of research
5. **manuscript_impact.png**: Journal impact factor analysis
6. **manuscript_samples.png**: Sample size distributions
7. **manuscript_dashboard.png**: Comprehensive research dashboard

### Generated Using:

These visualizations were generated using the NAM Research Toolkit pipeline:

```python
from nam_toolkit.core import NAMPipeline

# Initialize pipeline
pipeline = NAMPipeline(
    project_name="NAM_Research_120_Papers",
    email="your.email@example.com"
)

# Run literature search
results = pipeline.run_literature_search(
    query="animal model AND (mouse OR rat OR zebrafish)",
    years="2020-2024",
    max_results=200
)

# Download PDFs
stats = pipeline.download_papers(
    pmids=results["pmids"][:120],
    metadata=results["metadata"]
)

# Generate visualizations
# (See notebooks for complete analysis code)
```

## Sample Data

### search_results.json
Complete PubMed search results with metadata for 120 papers including:
- PMIDs
- Titles
- Authors
- Abstracts
- Publication dates
- Journal information
- Keywords

### paper_download_list_120.csv
Structured CSV with paper metadata ready for analysis:
- PMID
- Title
- Authors
- Journal
- Year
- DOI
- Keywords
- Abstract

## Using the Examples

### Quick Start

```python
import pandas as pd
from nam_toolkit.visualization import ResearchPlotter

# Load sample data
papers = pd.read_csv("examples/sample_data/paper_download_list_120.csv")

# Create visualizations
plotter = ResearchPlotter(output_dir="./my_figures")

# Plot temporal trends
trend_data = papers.groupby("Year").size().reset_index(name="Count")
plotter.plot_temporal_trend(
    data=trend_data,
    title="Animal Model Publications Over Time"
)
```

### Tutorial Notebooks

See `notebooks/examples/` for complete tutorial notebooks:

1. **NAM FINAL part 1.ipynb**: Complete pipeline for animal model analysis
2. **NAM FINAL part 2.ipynb**: NAM technology adoption comparative analysis

## Related Research

The full research paper is available in `docs/`:
- **Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development.docx**

## Citation

If you use these examples in your research, please cite:

```bibtex
@article{nam_implementation_gap,
  title={Quantifying the Implementation Gap Between Animal Models and New Approach Methodologies in Drug Development},
  author={NAM Research Team},
  year={2024},
  note={Analysis conducted using NAM Research Toolkit}
}
```

## License

Example data is provided for educational and research purposes. Original research papers are subject to their respective publisher copyrights.
