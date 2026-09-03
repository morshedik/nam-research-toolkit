# Notebooks

This directory contains Jupyter notebooks demonstrating the use of the NAM Research Toolkit.

## Directory Structure

```
notebooks/
├── README.md                    # This file
├── tutorials/                   # Tutorial notebooks (to be created)
│   ├── 01_getting_started.ipynb
│   ├── 02_literature_search.ipynb
│   ├── 03_pdf_download.ipynb
│   ├── 04_statistical_analysis.ipynb
│   └── 05_visualization.ipynb
└── examples/                    # Complete research examples
    ├── NAM FINAL part 1.ipynb  # Animal model analysis
    └── NAM FINAL part 2.ipynb  # NAM adoption analysis
```

## Example Notebooks

### NAM FINAL part 1.ipynb
**Complete Pipeline for Animal Model Analysis**

This notebook demonstrates a complete research workflow:
- Literature search for animal model papers
- PDF collection and organization
- Statistical validation
- Publication-ready visualizations
- Comprehensive reporting

**Research Focus**: Analysis of 120 papers on animal model usage (2020-2024)

**Key Features**:
- Automated PubMed searches
- Multi-source PDF downloads
- Power analysis and sample size validation
- Temporal trend analysis
- Geographic distribution
- Disease area classification
- Journal impact factor analysis

**Outputs Generated**:
- `NAM_Research_120_Papers/` project directory
- Publication figures
- Statistical reports
- Metadata CSV files

### NAM FINAL part 2.ipynb
**NAM Technology Adoption Comparative Analysis**

This notebook focuses on:
- NAM technology publication trends
- Comparative analysis vs animal models
- Implementation gap quantification
- Adoption barriers identification

**Research Focus**: Systematic comparison of NAM vs traditional methodologies

**Key Features**:
- Comparative literature searches
- Temporal trend comparison
- Gap analysis metrics
- Domain identification
- Growth rate calculations

**Outputs Generated**:
- `NAM_Part2_Research/` project directory
- Comparative visualizations
- Gap analysis reports

## Running the Notebooks

### Prerequisites

```bash
# Install the toolkit with notebook dependencies
pip install -e ".[dev]"

# Or install Jupyter separately
pip install jupyter notebook
```

### Launch Jupyter

```bash
# From the project root
jupyter notebook

# Navigate to notebooks/examples/
```

### Configuration

Before running the notebooks, configure your email for PubMed API:

```python
# In the notebook
email = "your.email@example.com"  # Required for NCBI
api_key = "your_api_key"  # Optional, for higher rate limits
```

Get a free NCBI API key: https://www.ncbi.nlm.nih.gov/account/

## Tutorial Notebooks (Coming Soon)

We're developing tutorial notebooks covering:

### 01_getting_started.ipynb
- Installation and setup
- Basic configuration
- First literature search
- Understanding outputs

### 02_literature_search.ipynb
- Advanced PubMed queries
- Search strategies
- Filtering results
- Metadata extraction

### 03_pdf_download.ipynb
- PDF collection workflows
- Multiple source strategies
- Error handling
- Progress tracking

### 04_statistical_analysis.ipynb
- Power analysis
- Trend analysis
- Comparative statistics
- Sample validation

### 05_visualization.ipynb
- Creating publication figures
- Customizing plots
- Multi-panel figures
- Exporting for publication

## Using the Examples in Your Research

### Modify for Your Needs

The example notebooks are designed to be easily adapted:

1. **Change the search query**:
```python
results = pipeline.run_literature_search(
    query="YOUR QUERY HERE",
    years="2020-2024",
    max_results=200
)
```

2. **Adjust analysis parameters**:
```python
# Sample size
max_papers = 100

# Statistical parameters
alpha = 0.05
power_threshold = 0.80
effect_size = 0.5
```

3. **Customize visualizations**:
```python
plotter = ResearchPlotter(output_dir="./my_figures")

plotter.plot_temporal_trend(
    data=my_data,
    title="My Custom Title",
    filename="my_figure.png"
)
```

## Best Practices

1. **Start with small samples** during development
2. **Save your work frequently** - searches can take time
3. **Check NCBI rate limits** (3 req/sec, 10 with API key)
4. **Document your queries** for reproducibility
5. **Version control your notebooks** (consider using git)

## Troubleshooting

### Common Issues

**"Email parameter is required"**
- Set your email for NCBI API access

**"Rate limit exceeded"**
- Wait and retry, or get an API key

**"PDF download failed"**
- Not all papers are open-access
- Check journal policies
- Consider institutional access

**"Kernel dies during large downloads"**
- Reduce batch size
- Increase timeout values
- Process in smaller chunks

## Contributing Notebooks

We welcome community contributions! If you've created a useful notebook:

1. Ensure it runs from top to bottom
2. Clear all outputs before committing
3. Add explanatory markdown cells
4. Include a brief description
5. Submit a PR

See [CONTRIBUTING.md](../CONTRIBUTING.md) for details.

## Citation

If you use these notebooks in your research:

```bibtex
@software{nam_research_toolkit_notebooks,
  title={NAM Research Toolkit: Example Notebooks},
  author={Kourosh Morshedy},
  year={2024},
  url={https://github.com/morshedik/nam-research-toolkit}
}
```

## Support

- **Issues**: https://github.com/morshedik/nam-research-toolkit/issues
- **Discussions**: https://github.com/morshedik/nam-research-toolkit/discussions
- **Email**: morshedik@users.noreply.github.com
