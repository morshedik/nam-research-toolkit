# NAM Research Toolkit

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Documentation](https://img.shields.io/badge/docs-available-brightgreen.svg)](docs/)

A comprehensive Python toolkit for analyzing New Approach Methodologies (NAM) adoption in biomedical research literature. This package automates literature search, PDF collection, statistical analysis, and visualization generation for systematic reviews of NAM implementation trends.

## 🎯 Overview

The **NAM Research Toolkit** is designed for researchers conducting systematic literature reviews on the adoption of New Approach Methodologies (NAMs) as alternatives to traditional animal models in biomedical research. It provides end-to-end automation for:

- **Automated PubMed searches** with customizable queries
- **PDF collection** from multiple open-access sources
- **Statistical validation** and power analysis
- **Comparative analysis** of NAM vs animal model usage
- **Publication-quality visualizations**
- **Comprehensive reporting** for peer-reviewed publications

## ✨ Features

### 🔍 Literature Search
- Automated PubMed/NCBI queries with rate-limiting
- Customizable search parameters (years, keywords, filters)
- Metadata extraction (authors, journals, abstracts, DOIs)
- Export to CSV, JSON, and structured formats

### 📥 PDF Management
- Multi-source PDF retrieval (PubMed Central, Unpaywall, Europe PMC)
- Batch download with progress tracking
- Automatic retry and error handling
- Organized file structure

### 📊 Statistical Analysis
- Power analysis and sample size validation
- Temporal trend analysis (linear regression, Mann-Kendall)
- Comparative statistics (t-tests, Mann-Whitney U)
- Adoption gap analysis

### 📈 Visualization
- Publication-ready figures (300 DPI)
- Temporal trend plots
- Comparative analysis charts
- Multi-panel figures
- Customizable styling

### 📝 Reporting
- Automated report generation
- Pipeline state tracking
- Comprehensive summaries
- Citation-ready outputs

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/morshedik/nam-research-toolkit.git
cd nam-research-toolkit

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install package
pip install -e .

# Or install from PyPI (when available)
pip install nam-research-toolkit
```

### Basic Usage

```python
from nam_toolkit.core import NAMPipeline

# Initialize pipeline
pipeline = NAMPipeline(
    project_name="My_NAM_Study",
    email="your.email@example.com"  # Required for PubMed
)

# Step 1: Search literature
results = pipeline.run_literature_search(
    query="organoid OR organ-on-chip OR 3D cell culture",
    years="2020-2024",
    max_results=200
)

# Step 2: Download PDFs
stats = pipeline.download_papers(
    pmids=results["pmids"],
    metadata=results["metadata"],
    max_papers=100
)

# Step 3: Generate report
report_path = pipeline.generate_report()
print(f"Report saved to: {report_path}")
```

### Advanced Example: Comparative Analysis

```python
from nam_toolkit.core import PubMedSearchEngine
from nam_toolkit.analysis import ComparativeAnalyzer
from nam_toolkit.visualization import ResearchPlotter

# Initialize components
search = PubMedSearchEngine(email="your.email@example.com")
analyzer = ComparativeAnalyzer()
plotter = ResearchPlotter(output_dir="./figures")

# Search NAM papers
nam_pmids, nam_metadata = search.search_papers(
    query="organoid OR organ-on-chip",
    years="2020-2024",
    max_results=200
)

# Search animal model papers
animal_pmids, animal_metadata = search.search_papers(
    query="animal model AND (mouse OR rat)",
    years="2020-2024",
    max_results=200
)

# Comparative analysis
trends = analyzer.compare_temporal_trends(
    nam_data=nam_metadata,
    animal_data=animal_metadata
)

gap = analyzer.analyze_adoption_gap(
    nam_count=len(nam_pmids),
    animal_count=len(animal_pmids)
)

# Create visualizations
figure = plotter.create_publication_figure(
    nam_data=nam_metadata,
    animal_data=animal_metadata
)

print(f"NAM adoption: {gap['nam_percentage']}%")
print(f"Gap ratio: {gap['gap_ratio']}x")
print(f"Figure saved: {figure}")
```

## 📚 Documentation

### Configuration

Create a configuration file `config.yaml`:

```yaml
email: your.email@example.com
ncbi_api_key: your_api_key_here  # Optional, for higher rate limits

search:
  default_years: "2020-2024"
  max_results: 200
  retries: 3

download:
  max_papers: 100
  delay_seconds: 1.0

analysis:
  power_threshold: 0.80
  alpha: 0.05
  effect_size: 0.5

visualization:
  dpi: 300
  style: whitegrid
  figure_format: png
```

### Project Structure

After initialization, your project will have this structure:

```
My_NAM_Study/
├── 01_Literature_Search/    # Search results and metadata
├── 02_PDF_Collection/       # Downloaded PDFs
├── 03_Analysis/             # Analysis results
├── 04_Visualizations/       # Generated figures
├── 05_Reports/              # Summary reports
├── 06_Publication/          # Publication-ready outputs
└── pipeline_state.json      # Pipeline state tracking
```

### Command-Line Interface

```bash
# The validated CLI currently exposes literature search.
export NCBI_EMAIL="researcher@institution.edu"
nam-toolkit search \
  --query "organoid OR organ-on-chip" \
  --years "2020-2024" \
  --max-results 200 \
  --output ./nam_search_results
```

PDF collection, comparative analysis, visualization, and report generation are
currently Python API features. Additional CLI subcommands should not be documented as
available until they have tests.

## 🔬 Research Applications

This toolkit has been used in:

- Systematic reviews of NAM adoption trends
- Comparative analyses of research methodologies
- Publication gap analysis
- Funding impact studies
- Policy recommendation reports

## 📖 Citation

If you use this toolkit in your research, please cite:

```bibtex
@software{nam_research_toolkit,
  title = {NAM Research Toolkit: Automated Analysis of New Approach Methodologies in Biomedical Literature},
  author = {Kourosh Morshedy},
  year = {2024},
  version = {1.0.0},
  url = {https://github.com/morshedik/nam-research-toolkit}
}
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Development Setup

```bash
# Clone repository
git clone https://github.com/morshedik/nam-research-toolkit.git
cd nam-research-toolkit

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
black src/ tests/
flake8 src/ tests/
mypy src/

# Build documentation
cd docs
make html
```

## 📋 Requirements

- Python 3.8+
- See [requirements.txt](requirements.txt) for full dependency list

### Core Dependencies
- `biopython` - PubMed/NCBI API access
- `pandas` - Data manipulation
- `numpy` - Numerical operations
- `scipy` - Statistical analysis
- `statsmodels` - Power analysis
- `matplotlib` - Visualization
- `seaborn` - Statistical plots
- `requests` - HTTP requests
- `tqdm` - Progress bars

## 🐛 Known Issues & Limitations

- PDF download success rate depends on open-access availability (~30-60%)
- NCBI API rate limits: 3 requests/second (10 with API key)
- Large-scale downloads may take significant time
- Some publishers block automated access

See [CHANGELOG.md](CHANGELOG.md) for version history and known issues.

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- NCBI for PubMed API access
- Unpaywall for open-access PDF links
- Europe PMC for additional full-text access
- Contributors and beta testers

## 📧 Contact

- **Issues**: [GitHub Issues](https://github.com/morshedik/nam-research-toolkit/issues)
- **Discussions**: [GitHub Discussions](https://github.com/morshedik/nam-research-toolkit/discussions)
- **Email**: morshedik@users.noreply.github.com

## 🔗 Links

- **Documentation**: https://nam-research-toolkit.readthedocs.io
- **PyPI**: https://pypi.org/project/nam-research-toolkit
- **GitHub**: https://github.com/morshedik/nam-research-toolkit
- **Paper**: [Link to published paper when available]

---

**Note**: This toolkit is designed for research purposes. Users are responsible for complying with copyright laws and publisher terms of service when downloading and using published materials.
