from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


def scrape_site(url: str, selector: str, max_posts: int = 10) -> str:
    """
    Scrapea una web y extrae el contenido de múltiples posts.
    
    Args:
        url: URL de la web a scrapear
        selector: Selector CSS para los posts
        max_posts: Número máximo de posts a extraer (default: 10)
    
    Returns:
        Texto concatenado de todos los posts encontrados
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        html = page.content()
        browser.close()

    soup = BeautifulSoup(html, "html.parser")
    
    # Seleccionar TODOS los elementos que coincidan, no solo el primero
    posts = soup.select(selector)
    
    if not posts:
        return ""
    
    # Extraer texto de cada post (limitado a max_posts)
    all_text = []
    for post in posts[:max_posts]:
        text = post.get_text(separator="\n", strip=True)
        if text:
            all_text.append(text)
    
    return "\n\n---\n\n".join(all_text)
