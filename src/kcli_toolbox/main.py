import typer # импорты
import subprocess
import sys
import json
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
import config as c

app = typer.Typer( # старт. настройки
    help=f"Это {c.PROJECT_NAME} {c.version} от {c.CREATOR}. Чтобы вызвать помощь, пропишите {c.COMMAND_NAME} --help",
    add_completion=False,
    invoke_without_command=True,
)

console = Console()


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand is None:
        console.print(
            Panel.fit(
                f"[bold cyan]{c.PROJECT_NAME}[/bold cyan] [dim]v{c.version}[/dim]\n"
                f"Команда: [green]{c.COMMAND_NAME}[/green]",
                border_style="blue",
            )
        )


if __name__ == "__main__":
    app()
