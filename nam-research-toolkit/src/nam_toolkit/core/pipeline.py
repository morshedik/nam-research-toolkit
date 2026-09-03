"""
Main pipeline orchestrator for NAM research.
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict
import pandas as pd

from .search import PubMedSearchEngine
from .pdf_manager import PDFManager
from ..analysis.statistical import StatisticalAnalyzer
from ..visualization.plotter import ResearchPlotter


class NAMPipeline:
    """Complete NAM research pipeline orchestrator."""

    def __init__(
        self,
        project_name: str = "NAM_Research",
        base_dir: Optional[Path] = None,
        email: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        """
        Initialize NAM research pipeline.

        Args:
            project_name: Name of the research project
            base_dir: Base directory for outputs
            email: Real contact email required by NCBI and Unpaywall
            api_key: Optional NCBI API key
        """
        if not email or email.endswith("@example.com"):
            raise ValueError(
                "A real contact email is required for NCBI and Unpaywall requests."
            )

        self.project_name = project_name
        self.base_dir = Path(base_dir) if base_dir else Path.cwd()
        self.email = email

        # Create project structure
        self.project_dir = self.base_dir / project_name
        self.structure = {
            "01_Literature_Search": "PubMed search results and paper selection",
            "02_PDF_Collection": "Downloaded PDF files",
            "03_Analysis": "Statistical and content analysis",
            "04_Visualizations": "Generated figures and plots",
            "05_Reports": "Summary reports and documentation",
            "06_Publication": "Publication-ready outputs"
        }

        self._setup_project_structure()

        # Initialize components
        self.search_engine = PubMedSearchEngine(email=email, api_key=api_key)
        self.pdf_manager = PDFManager(
            self.project_dir / "02_PDF_Collection",
            email=email,
        )
        self.stats_analyzer = StatisticalAnalyzer()
        self.plotter = ResearchPlotter(self.project_dir / "04_Visualizations")

        # Pipeline state
        self.state = {
            "created_at": datetime.now().isoformat(),
            "last_updated": None,
            "steps_completed": []
        }

    def _setup_project_structure(self):
        """Create project directory structure."""
        print(f"🏗️  Setting up project: {self.project_name}")
        print("=" * 80)

        self.project_dir.mkdir(parents=True, exist_ok=True)

        for folder, description in self.structure.items():
            folder_path = self.project_dir / folder
            folder_path.mkdir(exist_ok=True)

            # Create README
            readme_path = folder_path / "README.txt"
            readme_content = f"{folder}\n{'=' * len(folder)}\n{description}\n"
            readme_path.write_text(readme_content)

        print(f"✅ Project structure created at: {self.project_dir}")

    def run_literature_search(
        self,
        query: str,
        years: str = "2020-2024",
        max_results: int = 200
    ) -> Dict:
        """
        Step 1: Run literature search.

        Args:
            query: PubMed search query
            years: Year range
            max_results: Maximum results to retrieve

        Returns:
            Dictionary with search results
        """
        print("\n" + "=" * 80)
        print("📚 STEP 1: LITERATURE SEARCH")
        print("=" * 80)

        output_dir = self.project_dir / "01_Literature_Search"

        # Perform search
        pmids, metadata = self.search_engine.search_papers(
            query=query,
            years=years,
            max_results=max_results
        )

        # Save results
        output_files = self.search_engine.save_results(
            pmids=pmids,
            metadata=metadata,
            output_dir=output_dir,
            prefix="nam_search"
        )

        # Update state
        self.state["steps_completed"].append("literature_search")
        self.state["last_updated"] = datetime.now().isoformat()
        self.state["search_results"] = {
            "pmids": pmids,
            "total_papers": len(pmids),
            "output_files": {k: str(v) for k, v in output_files.items()}
        }

        self._save_state()

        return {
            "pmids": pmids,
            "metadata": metadata,
            "output_files": output_files
        }

    def download_papers(
        self,
        pmids: Optional[list] = None,
        metadata: Optional[pd.DataFrame] = None,
        max_papers: Optional[int] = None
    ) -> Dict:
        """
        Step 2: Download PDFs.

        Args:
            pmids: List of PMIDs (uses search results if not provided)
            metadata: Paper metadata
            max_papers: Maximum papers to download

        Returns:
            Dictionary with download statistics
        """
        print("\n" + "=" * 80)
        print("📥 STEP 2: PDF DOWNLOAD")
        print("=" * 80)

        if pmids is None:
            pmids = self.state.get("search_results", {}).get("pmids", [])

        if not pmids:
            raise ValueError("No PMIDs available. Run literature search first.")

        stats = self.pdf_manager.download_papers(
            pmids=pmids,
            metadata=metadata,
            max_papers=max_papers
        )

        # Update state
        self.state["steps_completed"].append("pdf_download")
        self.state["last_updated"] = datetime.now().isoformat()
        self.state["download_stats"] = stats

        self._save_state()

        return stats

    def generate_report(self) -> Path:
        """
        Generate comprehensive project report.

        Returns:
            Path to generated report
        """
        report_dir = self.project_dir / "05_Reports"
        report_file = report_dir / f"project_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

        with open(report_file, "w") as f:
            f.write(f"# {self.project_name} - Research Report\n\n")
            f.write(f"Generated: {datetime.now().isoformat()}\n\n")
            f.write("## Project Overview\n\n")
            f.write(f"- Project directory: `{self.project_dir}`\n")
            f.write(f"- Steps completed: {', '.join(self.state.get('steps_completed', []))}\n\n")

            if "search_results" in self.state:
                f.write("## Literature Search Results\n\n")
                f.write(f"- Total papers found: {self.state['search_results']['total_papers']}\n\n")

            if "download_stats" in self.state:
                f.write("## PDF Download Statistics\n\n")
                stats = self.state["download_stats"]
                f.write(f"- Total: {stats['total']}\n")
                f.write(f"- Downloaded: {stats['downloaded']}\n")
                f.write(f"- Failed: {stats['failed']}\n")
                f.write(f"- Skipped (existing): {stats['skipped']}\n\n")

        print(f"\n📄 Report generated: {report_file}")
        return report_file

    def _save_state(self):
        """Save pipeline state to JSON."""
        state_file = self.project_dir / "pipeline_state.json"

        # Convert non-serializable objects
        serializable_state = {}
        for key, value in self.state.items():
            if isinstance(value, (str, int, float, bool, list, dict, type(None))):
                serializable_state[key] = value

        with open(state_file, "w") as f:
            json.dump(serializable_state, f, indent=2)

    def load_state(self):
        """Load pipeline state from JSON."""
        state_file = self.project_dir / "pipeline_state.json"

        if state_file.exists():
            with open(state_file, "r") as f:
                self.state = json.load(f)
