"""LLM interface: prefers Ollama local runtime, falls back to raise if not available."""
import shutil
import subprocess
from typing import Optional

def run_prompt(prompt: str, model: str = "llama3") -> str:
    """Run prompt using `ollama run <model> --prompt '...'` if `ollama` exists."""
    if shutil.which("ollama"):
        try:
            completed = subprocess.run(["ollama", "run", model, "--prompt", prompt], check=True, capture_output=True, text=True)
            return completed.stdout.strip()
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"Ollama error: {e.stderr}") from e
    raise RuntimeError("No local LLM runner found. Install Ollama or implement API connector.")
