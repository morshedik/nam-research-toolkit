# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-10-07

### Added
- Initial release of NAM Research Toolkit
- PubMed search functionality with NCBI API integration
- Multi-source PDF download manager (PMC, Unpaywall, Europe PMC)
- Statistical analysis tools (power analysis, trend analysis, comparative stats)
- Comprehensive visualization suite for publication-quality figures
- Complete research pipeline orchestrator
- Command-line interface (CLI)
- Example notebooks and case studies
- Integration with published research paper on NAM implementation gap
- Sample data from 120-paper animal model study
- GitHub Actions CI/CD workflows
- Comprehensive documentation and API reference

### Core Modules
- `nam_toolkit.core.search` - PubMed/NCBI search engine
- `nam_toolkit.core.pdf_manager` - PDF download and management
- `nam_toolkit.core.pipeline` - Complete pipeline orchestrator
- `nam_toolkit.analysis.statistical` - Statistical analysis tools
- `nam_toolkit.analysis.comparative` - Comparative analysis for NAM vs animal models
- `nam_toolkit.visualization.plotter` - Publication-quality visualizations
- `nam_toolkit.utils` - Helper utilities and logging

### Documentation
- Comprehensive README with installation and usage examples
- Contributing guidelines
- Code of conduct
- API documentation
- Research paper integration
- Tutorial notebooks
- Case study examples

### Examples
- 120-paper animal model analysis
- NAM adoption comparative study
- Publication-ready visualizations
- Sample search results and metadata

### Infrastructure
- GitHub Actions for CI/CD
- Automated testing with pytest
- Code quality checks (black, flake8, mypy)
- Documentation building
- PyPI publishing workflow

## [Unreleased]

### Planned Features
- Web-based dashboard interface
- Enhanced PDF text extraction
- Machine learning-based content classification
- Additional statistical tests
- Interactive visualizations
- RESTful API
- Database backend for large-scale studies
- Collaborative features for team research

### Under Consideration
- Integration with additional literature databases (Web of Science, Scopus)
- Citation network analysis
- Automated systematic review workflows
- Meta-analysis tools
- Export to systematic review formats (PRISMA, Cochrane)

---

## Version History

### Version Naming Convention
- **Major.Minor.Patch** (e.g., 1.0.0)
- **Major**: Breaking changes, major new features
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes, minor improvements

### Support Policy
- Latest major version: Full support
- Previous major version: Security updates only
- Older versions: Community support

---

## How to Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Reporting bugs
- Suggesting enhancements
- Submitting pull requests
- Development workflow

## Questions or Issues?

- 📋 [Open an issue](https://github.com/morshedik/nam-research-toolkit/issues)
- 💬 [Start a discussion](https://github.com/morshedik/nam-research-toolkit/discussions)
- 📧 Email: morshedik@users.noreply.github.com
