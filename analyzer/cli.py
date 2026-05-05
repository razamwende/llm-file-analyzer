import click
from dotenv import load_dotenv
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from .llm_client import get_client, analyze_file
from .reporter import generate_report, write_report
from .scanner import scan_files, read_file_content

load_dotenv()
console = Console()

@click.command()
@click.option("--path", "-p", required=True, help="Chemin du projet")
@click.option("--output", "-o", default="rapport.md")
@click.option("--lang", "-l", default="all",
              type=click.Choice(["all", "python", "java", "typescript", "javascript"]))
@click.option("--provider", default="anthropic",
              type=click.Choice(["anthropic", "ollama"]))
@click.option("--dry-run", is_flag=True, help="Afficher les fichiers sans analyser")
def main(path, output, lang, provider, dry_run):
    """🔍 Analyse un projet avec un LLM et génère un rapport Markdown."""
    console.print(f"\n[bold blue]🔍 Scan de[/bold blue] [cyan]{path}[/cyan]")
    files = scan_files(path, lang)

    if not files:
        console.print("[yellow]Aucun fichier trouvé.[/yellow]")
        return
    
    table = Table(title=f"{len(files)} fichiers détectés")
    table.add_column("Fichier", style="cyan")
    table.add_column("Langage", style="green")
    table.add_column("Taille", style="yellow")

    for f in files[:10]:
        table.add_row(f["path"], f["language"], f"{f['size_kb']} Ko")
    if len(files) > 10:
        table.add_row(f"... et {len(files)-10} autres", "", "")
    console.print(table)

    if dry_run:
        return
    
    client = get_client(provider)
    results = []

    with Progress(SpinnerColumn(), TextColumn("{task.description}"), console=console) as p:
        task = p.add_task("Analyse...", total=len(files))
        for fi in files:
            p.update(task, description=f"→ {fi['path']}")
            code = read_file_content(fi["path"])
            analysis = analyze_file(client, fi["path"], fi["language"], code)
            results.append({"filepath": fi["path"], "language": fi["language"], "analysis": analysis})
            p.advance(task)
    report = generate_report(results, path)
    write_report(report, output)
    scores = [r["analysis"]["score"] for r in results]
    avg = sum(scores) / len(scores) if scores else 0
    console.print(f"\n[bold green]✅ Rapport : {output}[/bold green] | Score moyen : {avg:.1f}/10")