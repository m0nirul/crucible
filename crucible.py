import typer
from pathlib import Path
from typing_extensions import Annotated

# Using Rich for pretty console output
from rich.console import Console
from rich.table import Table
from rich.syntax import Syntax

console = Console()
app = typer.Typer(
    help="Crucible CLI: Manage isolated, ephemeral development environments.",
    rich_markup_numpad=False # Disable numeric key shortcuts for Rich elements
)

CRUCIBLE_CONFIG_FILE = "crucible.yaml"

def _create_default_config(path: Path):
    """Creates a default crucible.yaml file."""
    default_config_content = """
# Crucible Environment Configuration
# Define your development environments here.

environments:
  default-python-env:
    type: python
    python_version: 3.9
    working_dir: .
    dependencies:
      pip:
        - requests==2.31.0
        - rich==13.7.0
    setup_scripts:
      - echo "Hello from default Crucible Python setup!"
      - pip install -e .
    ports:
      - 8000:8000
    commands:
      start: python app.py
      test: pytest

  my-node-app-env:
    type: nodejs
    node_version: 18
    working_dir: frontend
    dependencies:
      npm:
        - react
        - express
    setup_scripts:
      - npm install
    ports:
      - 3000:3000
    commands:
      start: npm start
      build: npm run build
"""
    try:
        path.write_text(default_config_content)
        console.print(f"[green]Created default configuration file:[/green] [cyan]{path}[/cyan]")
        syntax = Syntax(default_config_content, "yaml", theme="dracula", line_numbers=True)
        console.print(syntax)
    except IOError as e:
        console.print(f"[red]Error creating config file {path}:[/red] {e}")
        raise typer.Exit(code=1)

@app.command()
def init(
    path: Annotated[Path, typer.Argument(help="Path to create the crucible.yaml file.")] = Path(CRUCIBLE_CONFIG_FILE),
):
    """Initializes a new Crucible environment configuration file in the current directory."""
    console.print("[bold blue]Initializing Crucible environment...[/bold blue]")
    if path.exists():
        console.print(f"[yellow]Warning:[/yellow] File '[cyan]{path}[/cyan]' already exists. Skipping creation.\nEdit the existing file or remove it to generate a new one.")
        raise typer.Exit(code=0)
    
    _create_default_config(path)
    console.print("[green]Initialization complete![/green] Edit your `crucible.yaml` to define your environment(s).")

@app.command()
def up(env_name: Annotated[str, typer.Argument(help="Name of the environment to bring up.")] = "default-python-env"):
    """Brings up and prepares an isolated development environment."""
    console.print(f"[bold blue]Bringing up environment:[/bold blue] [cyan]{env_name}[/cyan]")
    console.print("  [dim]Reading configuration from crucible.yaml...[/dim]")
    console.print("  [dim]Activating/creating virtual environment/isolation layer...[/dim]")
    console.print("  [dim]Installing dependencies (pip, npm, go mod, etc.)...[/dim]")
    console.print("  [dim]Executing setup scripts defined in config...[/dim]")
    console.print(f"[green]Environment '[cyan]{env_name}[/cyan]' is ready![/green]")
    console.print("  [dim]Run 'crucible shell' to enter or 'crucible exec' to run commands.[/dim]")

@app.command()
def down(
    env_name: Annotated[str, typer.Argument(help="Name of the environment to tear down.")] = "default-python-env",
    force: Annotated[bool, typer.Option("--force", "-f", help="Force teardown without confirmation.")] = False
):
    """Tears down and cleans up an active development environment."""
    console.print(f"[bold blue]Tearing down environment:[/bold blue] [cyan]{env_name}[/cyan]")
    if not force:
        console.print("[yellow]Warning:[/yellow] This action will remove the environment's resources and state.")
        confirm = typer.confirm("Are you sure you want to proceed?")
        if not confirm:
            console.print("[yellow]Aborted.[/yellow]")
            raise typer.Exit()
    
    console.print("  [dim]Deactivating environment and stopping processes...[/dim]")
    console.print("  [dim]Removing isolation layer, virtual environments, and temporary files...[/dim]")
    console.print(f"[green]Environment '[cyan]{env_name}[/cyan]' has been successfully torn down.[/green]")

@app.command()
def shell(env_name: Annotated[str, typer.Argument(help="Name of the environment to enter.")] = "default-python-env"):
    """Enters an interactive shell within the specified environment."""
    console.print(f"[bold blue]Entering interactive shell for environment:[/bold blue] [cyan]{env_name}[/cyan]")
    console.print("  [dim]Note: This is a placeholder. In a real scenario, this would spawn a new shell process with the environment's context.[/dim]")
    console.print("  [dim]Exiting placeholder shell. Use Ctrl+D or 'exit' in a real shell.[/dim]")

@app.command(name="exec") # 'exec' is a Python keyword, so use name parameter
def execute_command(
    command: Annotated[str, typer.Argument(help="The command string to execute within the environment.")],
    env_name: Annotated[str, typer.Argument(help="Name of the environment to execute in.")] = "default-python-env"
):
    """Executes a command within the specified environment."""
    console.print(f"[bold blue]Executing command in environment:[/bold blue] [cyan]{env_name}[/cyan]")
    console.print(f"  [dim]Command:[/dim] [white]{command}[/white]")
    console.print("  [dim]Note: This is a placeholder. In a real scenario, this would run the command within the isolated environment's context.[/dim]")
    console.print("[green]Command execution simulated.[/green]")

@app.command(name="list") # 'list' is a Python built-in, though often safe as a command name
def list_environments():
    """Lists available and active Crucible environments configured."""
    console.print("[bold blue]Listing Crucible environments:[/bold blue]")
    table = Table(title="[bold]Configured Crucible Environments[/bold]")
    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Type", style="magenta")
    table.add_column("Status", style="green")
    table.add_column("Working Dir", style="dim")
    table.add_column("Ports", style="yellow")

    # Placeholder data for demonstration
    table.add_row("default-python-env", "python", "Active", ".", "8000")
    table.add_row("my-node-app-env", "nodejs", "Inactive", "./frontend", "3000")

    console.print(table)
    console.print("[dim]Status reflects a simulated state.[/dim]")


if __name__ == "__main__":
    app()
