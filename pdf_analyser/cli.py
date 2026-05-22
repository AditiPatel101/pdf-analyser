import typer
from pathlib import Path
from typing import Optional
from pdf_analyser import analyser

app = typer.Typer(help="PDF Analyser CLI")

@app.command()
def info(file: Path = typer.Argument(..., help="Path to the PDF file", exists=True, file_okay=True, dir_okay=False, readable=True)):
    """Display metadata information of a PDF file."""
    try:
        metadata = analyser.extract_metadata(file)
        typer.echo(f"PDF Information for: {file}")
        for key, value in metadata.items():
            typer.echo(f"  {key}: {value}")
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)

@app.command()
def extract(
    file: Path = typer.Argument(..., help="Path to the PDF file", exists=True, file_okay=True, dir_okay=False, readable=True),
    max_pages: Optional[int] = typer.Option(None, "--max-pages", "-n", help="Maximum number of pages to extract")
):
    """Extract text from a PDF file."""
    try:
        text = analyser.extract_text(file, max_pages)
        typer.echo(text)
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
