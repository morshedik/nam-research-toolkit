"""
PDF download and management for research papers.
"""

import time
import requests
from pathlib import Path
from typing import List, Dict, Optional
from urllib.parse import quote
import pandas as pd
from tqdm import tqdm


class PDFManager:
    """Manages PDF download and organization for research papers."""

    def __init__(self, output_dir: Path):
        """
        Initialize PDF manager.

        Args:
            output_dir: Directory to store downloaded PDFs
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (compatible; NAMResearchBot/1.0)"
        })

    def download_papers(
        self,
        pmids: List[str],
        metadata: pd.DataFrame,
        max_papers: Optional[int] = None,
        delay: float = 1.0
    ) -> Dict[str, int]:
        """
        Download PDFs for a list of PMIDs.

        Args:
            pmids: List of PubMed IDs
            metadata: DataFrame with paper metadata
            max_papers: Maximum number of papers to download
            delay: Delay between downloads in seconds

        Returns:
            Dictionary with download statistics
        """
        if max_papers:
            pmids = pmids[:max_papers]

        stats = {
            "total": len(pmids),
            "downloaded": 0,
            "failed": 0,
            "skipped": 0
        }

        print(f"📥 Starting download of {len(pmids)} papers...")

        for pmid in tqdm(pmids, desc="Downloading PDFs"):
            output_path = self.output_dir / f"PMID_{pmid}.pdf"

            # Skip if already exists
            if output_path.exists():
                stats["skipped"] += 1
                continue

            # Try multiple sources
            success = False
            sources = [
                self._try_pubmed_central,
                self._try_doi,
                self._try_europepmc
            ]

            for source_func in sources:
                try:
                    # Get paper info from metadata
                    paper_info = metadata[metadata["PMID"] == pmid].iloc[0].to_dict()

                    if source_func(pmid, paper_info, output_path):
                        stats["downloaded"] += 1
                        success = True
                        break

                except Exception as e:
                    continue

            if not success:
                stats["failed"] += 1

            time.sleep(delay)

        print(f"\n✅ Download complete:")
        print(f"   Downloaded: {stats['downloaded']}")
        print(f"   Already existed: {stats['skipped']}")
        print(f"   Failed: {stats['failed']}")

        return stats

    def _try_pubmed_central(
        self,
        pmid: str,
        paper_info: Dict,
        output_path: Path
    ) -> bool:
        """Try downloading from PubMed Central."""
        try:
            # PMC OA Service
            url = f"https://www.ncbi.nlm.nih.gov/pmc/articles/pmid/{pmid}/pdf/"
            response = self.session.get(url, timeout=30)

            if response.status_code == 200 and b'%PDF' in response.content[:4]:
                output_path.write_bytes(response.content)
                return True

        except Exception:
            pass

        return False

    def _try_doi(
        self,
        pmid: str,
        paper_info: Dict,
        output_path: Path
    ) -> bool:
        """Try downloading via DOI using Unpaywall."""
        doi = paper_info.get("DOI", "")
        if not doi or "doi" not in doi.lower():
            return False

        try:
            # Unpaywall API
            email = "research@example.com"
            api_url = f"https://api.unpaywall.org/v2/{quote(doi)}?email={email}"
            response = self.session.get(api_url, timeout=30)

            if response.status_code == 200:
                data = response.json()

                if data.get("is_oa") and data.get("best_oa_location"):
                    pdf_url = data["best_oa_location"].get("url_for_pdf")

                    if pdf_url:
                        pdf_response = self.session.get(pdf_url, timeout=30)

                        if pdf_response.status_code == 200 and b'%PDF' in pdf_response.content[:4]:
                            output_path.write_bytes(pdf_response.content)
                            return True

        except Exception:
            pass

        return False

    def _try_europepmc(
        self,
        pmid: str,
        paper_info: Dict,
        output_path: Path
    ) -> bool:
        """Try downloading from Europe PMC."""
        try:
            url = f"https://europepmc.org/articles/PMC{pmid}?pdf=render"
            response = self.session.get(url, timeout=30)

            if response.status_code == 200 and b'%PDF' in response.content[:4]:
                output_path.write_bytes(response.content)
                return True

        except Exception:
            pass

        return False

    def get_download_status(self) -> pd.DataFrame:
        """
        Get status of downloaded PDFs.

        Returns:
            DataFrame with download status
        """
        pdf_files = list(self.output_dir.glob("PMID_*.pdf"))

        status = []
        for pdf_file in pdf_files:
            pmid = pdf_file.stem.replace("PMID_", "")
            size = pdf_file.stat().st_size

            status.append({
                "PMID": pmid,
                "Filename": pdf_file.name,
                "Size_MB": round(size / (1024 * 1024), 2),
                "Downloaded": True
            })

        return pd.DataFrame(status)
