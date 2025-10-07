"""
PubMed search functionality for NAM research.
"""

import os
import time
import json
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from datetime import datetime
import pandas as pd
from Bio import Entrez, Medline


class PubMedSearchEngine:
    """Handles PubMed searches for NAM and animal model research papers."""

    def __init__(self, email: str, api_key: Optional[str] = None):
        """
        Initialize PubMed search engine.

        Args:
            email: Email address for NCBI API
            api_key: Optional NCBI API key for higher rate limits
        """
        self.email = email
        self.api_key = api_key
        Entrez.email = email
        if api_key:
            Entrez.api_key = api_key

    def search_papers(
        self,
        query: str,
        years: str = "2020-2024",
        max_results: int = 200,
        retries: int = 3
    ) -> Tuple[List[str], pd.DataFrame]:
        """
        Search PubMed for papers matching the query.

        Args:
            query: PubMed search query
            years: Year range (e.g., "2020-2024")
            max_results: Maximum number of results to retrieve
            retries: Number of retry attempts on failure

        Returns:
            Tuple of (list of PMIDs, DataFrame with paper metadata)
        """
        year_start, year_end = years.split("-")
        date_query = f"{year_start}[PDAT]:{year_end}[PDAT]"
        full_query = f"({query}) AND ({date_query})"

        print(f"🔍 Searching PubMed: {full_query}")
        print(f"📊 Retrieving up to {max_results} results...")

        for attempt in range(retries):
            try:
                # Search
                handle = Entrez.esearch(
                    db="pubmed",
                    term=full_query,
                    retmax=max_results,
                    sort="relevance"
                )
                record = Entrez.read(handle)
                handle.close()

                pmids = record["IdList"]
                print(f"✅ Found {len(pmids)} papers")

                # Fetch details
                metadata = self._fetch_metadata(pmids)

                return pmids, metadata

            except Exception as e:
                print(f"⚠️ Attempt {attempt + 1} failed: {e}")
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                else:
                    raise

    def _fetch_metadata(self, pmids: List[str], batch_size: int = 100) -> pd.DataFrame:
        """
        Fetch metadata for a list of PMIDs.

        Args:
            pmids: List of PubMed IDs
            batch_size: Number of records to fetch per request

        Returns:
            DataFrame with paper metadata
        """
        records = []

        for i in range(0, len(pmids), batch_size):
            batch = pmids[i:i + batch_size]

            try:
                handle = Entrez.efetch(
                    db="pubmed",
                    id=batch,
                    rettype="medline",
                    retmode="text"
                )

                medline_records = Medline.parse(handle)

                for record in medline_records:
                    records.append({
                        "PMID": record.get("PMID", ""),
                        "Title": record.get("TI", ""),
                        "Authors": "; ".join(record.get("AU", [])),
                        "Journal": record.get("TA", ""),
                        "Year": record.get("DP", "").split()[0] if record.get("DP") else "",
                        "Abstract": record.get("AB", ""),
                        "DOI": record.get("LID", [""])[0] if record.get("LID") else "",
                        "Keywords": "; ".join(record.get("OT", [])),
                    })

                handle.close()
                time.sleep(0.34)  # NCBI rate limit: 3 requests/second

            except Exception as e:
                print(f"⚠️ Error fetching batch {i//batch_size + 1}: {e}")

        return pd.DataFrame(records)

    def save_results(
        self,
        pmids: List[str],
        metadata: pd.DataFrame,
        output_dir: Path,
        prefix: str = "search"
    ) -> Dict[str, Path]:
        """
        Save search results to files.

        Args:
            pmids: List of PMIDs
            metadata: DataFrame with metadata
            output_dir: Output directory
            prefix: Filename prefix

        Returns:
            Dictionary of output file paths
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save PMIDs
        pmid_file = output_dir / f"{prefix}_pmids_{timestamp}.txt"
        pmid_file.write_text("\n".join(pmids))

        # Save metadata
        csv_file = output_dir / f"{prefix}_metadata_{timestamp}.csv"
        metadata.to_csv(csv_file, index=False)

        json_file = output_dir / f"{prefix}_metadata_{timestamp}.json"
        metadata.to_json(json_file, orient="records", indent=2)

        # Save summary
        summary_file = output_dir / f"{prefix}_summary_{timestamp}.txt"
        with open(summary_file, "w") as f:
            f.write(f"Search Results Summary\n")
            f.write(f"{'='*50}\n")
            f.write(f"Total papers: {len(pmids)}\n")
            f.write(f"Year range: {metadata['Year'].min()} - {metadata['Year'].max()}\n")
            f.write(f"Unique journals: {metadata['Journal'].nunique()}\n")
            f.write(f"Search date: {datetime.now().isoformat()}\n")

        return {
            "pmids": pmid_file,
            "csv": csv_file,
            "json": json_file,
            "summary": summary_file
        }
