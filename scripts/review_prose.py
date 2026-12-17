"""Run after Jekyll build. Install the local reviewer with:
git clone https://github.com/illien-dev/quiron.git vendor/quiron
git -C vendor/quiron checkout 3d154d7aac072141cc18675e837d2739710b25db
python3 scripts/review_prose.py
Treat blog-register scores as prompts for review, not publication gates.
"""
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
TOOLS = ROOT / "vendor/quiron/scripts"


class Paragraphs(HTMLParser):
    """Take paragraph text, leaving menus, code blocks and headings out."""
    def __init__(self, standalone=False):
        super().__init__()
        self.main = standalone
        self.current = None
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.main = True
        if self.main and tag == "p":
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "p" and self.current is not None:
            self.text.append(" ".join("".join(self.current).split()))
            self.current = None
        if tag == "main":
            self.main = False


def review(directory):
    files = []
    for page in sorted(SITE.rglob("*.html")):
        relative = page.relative_to(SITE)
        html = page.read_text(encoding="utf-8")
        parser = Paragraphs(standalone="<main" not in html)
        parser.feed(html)
        parser.close()
        if not any(p.strip() for p in parser.text):
            print(f"No paragraph text: {relative}", flush=True)
            continue
        route = relative.parent if page.name == "index.html" else relative.with_suffix("")
        draft = directory / (("_".join(route.parts) or "home") + ".txt")
        draft.write_text("\n\n".join(parser.text), encoding="utf-8")
        files.append(draft)
    print(f"Reviewing {len(files)} rendered pages", flush=True)
    if not files:
        raise SystemExit("No rendered prose found. Build the site first.")
    subprocess.run([sys.executable, TOOLS / "aimeter.py", *files], check=True)
    # audit.py returns the count of flagged checks, capped at 120.
    result = subprocess.run([sys.executable, TOOLS / "audit.py", "--brief", *files],
                            capture_output=True, text=True)
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    if result.returncode != min(result.stdout.count("\n!!"), 120):
        result.check_returncode()


if __name__ == "__main__":
    with TemporaryDirectory(dir=TOOLS.parent) as tmp:
        review(Path(tmp))
