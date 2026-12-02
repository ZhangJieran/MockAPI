import subprocess
import sys
from pathlib import Path
import click

PROJECT_ROOT = Path(__file__).resolve().parents[2]

@click.group()
def MockAPI():
    pass

@MockAPI.command()
def start():
    result = subprocess.run(
        [sys.executable, "-m", "src.Crawler.main"],
        cwd=PROJECT_ROOT,
    )
    if result.returncode != 0:
        raise click.exceptions.Exit(result.returncode)


if __name__ == "__main__":
    MockAPI()
