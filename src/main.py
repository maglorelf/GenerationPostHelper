import yaml
from pathlib import Path
from scraper import scrape_site
from ai_client import generate_article
from images import get_image_url
from article import render_article
from rich import print

# Get the project root directory (parent of src/)
PROJECT_ROOT = Path(__file__).parent.parent


def main():
    config_path = PROJECT_ROOT / "config" / "sites.yaml"
    config = yaml.safe_load(open(config_path, encoding="utf-8"))

    all_text = ""

    print("[bold cyan]Scrapeando webs...[/bold cyan]")
    for site in config["sites"]:
        print(f"→ {site['name']}")
        text = scrape_site(site["url"], site["selector"])
        all_text += f"\n{text}"

    topic = config["queries"][0]

    print("[bold green]Generando artículo con IA...[/bold green]")
    article_html = generate_article(all_text, topic)

    image_url = get_image_url(topic)
    final_html = render_article(article_html, image_url, PROJECT_ROOT)

    output_file = PROJECT_ROOT / "output.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(final_html)

    print(f"[bold yellow]✔ Artículo generado:[/bold yellow] {output_file}")


if __name__ == "__main__":
    main()
