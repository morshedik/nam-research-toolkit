"""Command-line interface for the validated NAM toolkit surface."""

from __future__ import annotations

from pathlib import Path

import click

from . import __version__
from .core.search import PubMedSearchEngine


@click.group()
@click.version_option(version=__version__)
def main() -> None:
    """Search and organize literature for NAM research."""


@main.command("search")
@click.option("--query", required=True, help="PubMed query.")
@click.option("--years", default="2020-2024", show_default=True)
@click.option("--max-results", default=200, show_default=True, type=click.IntRange(1))
@click.option(
    "--email",
    envvar="NCBI_EMAIL",
    required=True,
    help="Real contact email required by NCBI.",
)
@click.option("--api-key", envvar="NCBI_API_KEY")
@click.option(
    "--output",
    type=click.Path(path_type=Path),
    default=Path("nam_search_results"),
    show_default=True,
)
def search_command(
    query: str,
    years: str,
    max_results: int,
    email: str,
    api_key: str | None,
    output: Path,
) -> None:
    """Run a PubMed search and save a timestamped evidence packet."""
    if email.endswith("@example.com"):
        raise click.UsageError("Replace the placeholder with a real contact email.")

    engine = PubMedSearchEngine(email=email, api_key=api_key)
    pmids, metadata = engine.search_papers(
        query=query,
        years=years,
        max_results=max_results,
    )
    paths = engine.save_results(pmids, metadata, output)
    click.echo(f"Saved {len(pmids)} records to {output}")
    for label, path in paths.items():
        click.echo(f"{label}: {path}")


if __name__ == "__main__":
    main()
