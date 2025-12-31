import typer
from backend.cli.commands import (
    login,
    generate,
    review,
    edit,
    post,
)

app = typer.Typer()
app.command()(login)
app.command()(generate)
app.command()(review)
app.command()(edit)
app.command()(post)

