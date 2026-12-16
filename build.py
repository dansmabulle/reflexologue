"""Génère les pages statiques pour GitHub Pages depuis src/pages et src/partials.

Usage : python build.py
Aucune dépendance Python externe n'est requise.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "src" / "pages"
PARTIALS = ROOT / "src" / "partials"


def build() -> None:
    header_template = (PARTIALS / "header.html").read_text(encoding="utf-8").strip()
    footer = (PARTIALS / "footer.html").read_text(encoding="utf-8").strip()
    source_pages = sorted(PAGES.glob("*.html"))
    if not source_pages:
        raise RuntimeError("Aucune page trouvée dans src/pages")

    for page in source_pages:
        html = page.read_text(encoding="utf-8")
        if html.count("<!-- @include header -->") != 1 or html.count("<!-- @include footer -->") != 1:
            raise ValueError(f"Marqueur header/footer manquant ou en double : {page.name}")
        # Highlight du lien courant, sans maintenir onze menus différents.
        current_link = f'href="{page.name}"'
        if header_template.count(current_link) != 1:
            raise ValueError(f"Lien manquant dans le menu : {page.name}")
        header = header_template.replace(
            current_link, f'{current_link} class="active" aria-current="page"', 1
        )
        html = html.replace("<!-- @include header -->", header)
        html = html.replace("<!-- @include footer -->", footer)
        (ROOT / page.name).write_text(html.rstrip() + "\n", encoding="utf-8")
        print(f"Générée : {page.name}")


if __name__ == "__main__":
    build()
