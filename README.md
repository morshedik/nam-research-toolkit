# NAM Research Project

This repository contains a comprehensive toolkit and analysis for quantifying the implementation gap between animal models and New Approach Methodologies (NAMs) in drug development.

## Project Structure

```
.
├── nam-research-toolkit/     # Main Python package and toolkit
│   ├── src/                  # Source code
│   ├── notebooks/            # Analysis notebooks
│   ├── examples/             # Usage examples
│   ├── docs/                 # Documentation
│   └── tests/                # Unit tests
│
├── NAM_Research_120_Papers/  # Research data (120 papers analysis)
│   ├── 01_Literature_Search/
│   ├── 02_PDF_Collection/
│   ├── 03_PDF_Analysis/
│   ├── 04_Visualizations/
│   ├── 05_Statistical_Validation/
│   ├── 06_Publication/
│   └── 07_Reports/
│
├── NAM_Part2_Research/       # NAM-focused research data
│   ├── 01_NAM_Literature_Search/
│   ├── 02_NAM_PDF_Collection/
│   ├── 03_NAM_PDF_Analysis/
│   ├── 04_Comparative_Visualizations/
│   ├── 05_Gap_Analysis/
│   ├── 06_Publication_Package/
│   └── 07_Reports/
│
├── original_notebooks/       # Original analysis notebooks (archived)
└── archives/                 # Archived documents and materials
```

## Getting Started

### Installation

Navigate to the toolkit directory and install:

```bash
cd nam-research-toolkit
pip install -e .
```

### Quick Start

See the [nam-research-toolkit README](nam-research-toolkit/README.md) for detailed usage instructions.

## Research Data

The research data directories (`NAM_Research_120_Papers/` and `NAM_Part2_Research/`) contain PDFs, analysis results, and visualizations. These directories are **not tracked in git** due to their size and should be managed separately.

## Documentation

- [NAM Research Toolkit Documentation](nam-research-toolkit/docs/)
- [Research Paper](nam-research-toolkit/docs/RESEARCH_PAPER.md)
- [Contributing Guidelines](nam-research-toolkit/CONTRIBUTING.md)

## Citation

If you use this toolkit in your research, please cite:

```bibtex
@software{nam_research_toolkit,
  title = {NAM Research Toolkit: Quantifying Implementation Gaps in Drug Development},
  author = {Kourosh Morshedy},
  year = {2025},
  url = {https://github.com/morshedik/nam-research-toolkit}
}
```

See [CITATION.cff](nam-research-toolkit/CITATION.cff) for more details.

## License

This project is licensed under the MIT License - see the [LICENSE](nam-research-toolkit/LICENSE) file for details.

## Acknowledgments

This research investigates the implementation gap between animal models and New Approach Methodologies (NAMs) in pharmaceutical drug development, analyzing trends, barriers, and opportunities for the adoption of alternative testing methods.
