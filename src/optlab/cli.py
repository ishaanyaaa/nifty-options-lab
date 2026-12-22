"""Command line: `optlab download --start 2023-01-01 --end 2023-01-31`, `optlab ingest`, `optlab check`."""
from datetime import date

import typer

app = typer.Typer(help="NIFTY options lab")


@app.command()
def download(start: str, end: str):
    """Download raw bhavcopies for a date range (YYYY-MM-DD)."""
    from optlab.data.download import download_range
    download_range(date.fromisoformat(start), date.fromisoformat(end))


@app.command()
def ingest():
    """Parse every raw file and load it into the database."""
    raise NotImplementedError("Phase 1 / Task 4")


@app.command()
def check():
    """Run data-quality checks and print a summary."""
    raise NotImplementedError("Phase 1 / Task 5")


if __name__ == "__main__":
    app()
