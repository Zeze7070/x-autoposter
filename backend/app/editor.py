import os
import tempfile
import subprocess

def open_editor(initial_text: str) -> str:
    editor = os.environ.get("EDITOR", "nano")

    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as tf:
        tf.write(initial_text.encode())
        tf.flush()
        temp_path = tf.name

    subprocess.call([editor, temp_path])

    with open(temp_path, "r") as f:
        updated_text = f.read()

    os.unlink(temp_path)
    return updated_text.strip()
