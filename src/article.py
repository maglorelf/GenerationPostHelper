from jinja2 import Template
from pathlib import Path


def render_article(html_content: str, image_url: str, project_root: Path) -> str:
    template_path = project_root / "templates" / "article.html"
    template = Template(open(template_path, encoding="utf-8").read())
    return template.render(content=html_content, image=image_url)
