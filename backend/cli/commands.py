import typer
import webbrowser
from backend.app.auth import start_login
from backend.app.drafts import generate_draft, list_drafts, update_draft
from backend.app.twitter import post_tweet
from backend.app.editor import open_editor

app = typer.Typer()

@app.command()
def login():
    """
    Authenticate with X (Twitter) via browser.
    """
    url = start_login()
    print("\n🔐 Opening browser for authentication...")
    webbrowser.open(url)



@app.command()
def generate():
    draft = generate_draft()
    print("\nGenerated Draft:\n")
    print(draft["content"])


@app.command()
def review():
    drafts = list_drafts()
    if not drafts:
        print("No drafts available.")
        return

    print("\nPending Drafts:\n")
    for d in drafts:
        print(f"[{d['id']}] {d['content']}")


@app.command()
def edit(id: int):
    """Edit a draft in your editor"""
    drafts = list_drafts()
    draft = next((d for d in drafts if d["id"] == id), None)

    if not draft:
        print("Draft not found.")
        return

    updated_text = open_editor(draft["content"])

    if not updated_text.strip():
        print("Edit cancelled.")
        return

    update_draft(id, updated_text)
    print("\n✅ Draft updated.\n")


@app.command()
def post(id: int):
    from backend.app.twitter import post_tweet
    from backend.app.drafts import list_drafts

    drafts = list_drafts()
    draft = next((d for d in drafts if d["id"] == id), None)

    if not draft:
        print("Draft not found.")
        return

    post_tweet(draft["content"])
    print("✅ Posted successfully.")
