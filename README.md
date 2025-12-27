# GenerationPostHelper

Generador de artículos para blogs usando scraping web + IA (Google Gemini).

## 🧠 Arquitectura

```
GenerationPostHelper/
├── config/
│   └── sites.yaml          # Webs y selectores CSS
├── templates/
│   └── article.html        # Plantilla HTML del artículo
├── src/
│   ├── main.py             # CLI principal
│   ├── scraper.py          # Scraping con Playwright
│   ├── ai_client.py        # Cliente Google Gemini
│   ├── article.py          # Renderizado HTML
│   └── images.py           # URLs de imágenes
└── .env                    # Variables de entorno (no subir al repo) 
```

## 📦 Instalación

### 1. Crear entorno virtual (recomendado)

```bash
py -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Instalar navegadores de Playwright

```bash
playwright install chromium
```

## ⚙️ Configuración

### API Key de Google Gemini

1. Obtén tu API key en: https://aistudio.google.com/app/apikey

2. Edita el archivo `.env` en la raíz del proyecto:

```env
GEMINI_API_KEY=tu_api_key_aqui
```

> ⚠️ El archivo `.env` está en `.gitignore` y no se subirá al repositorio.

### Configurar webs a scrapear

Edita `config/sites.yaml`:

```yaml
queries:
  - "inteligencia artificial"

sites:
  - name: "Wikipedia IA"
    url: "https://es.wikipedia.org/wiki/Inteligencia_artificial"
    selector: "#mw-content-text"
```

## 🚀 Ejecución

```bash
py src/main.py
```

El artículo generado se guardará en `output.html`.

## ✅ Características

- ✔ CLI totalmente funcional
- ✔ Scraping real con Playwright (soporta JavaScript)
- ✔ Generación de artículos con IA (Google Gemini 2.0 Flash)
- ✔ HTML listo para publicar
- ✔ Añadir webs = editar YAML
- ✔ Fácilmente extensible a otros modelos de IA

## 🔧 Personalización

### Cambiar modelo de IA

Edita `src/ai_client.py` y modifica el parámetro `model`:

```python
response = client.models.generate_content(
    model="gemini-2.0-flash",  # o "gemini-1.5-pro", etc.
    ...
)
```

### Modificar plantilla HTML

Edita `templates/article.html` para personalizar el diseño del artículo generado.
