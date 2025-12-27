import os
from groq import Groq
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Cliente de Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Límite de caracteres para el texto (aprox 4000 tokens)
MAX_TEXT_CHARS = 12000


def generate_article(text: str, topic: str) -> str:
    # Truncar texto si es muy largo
    if len(text) > MAX_TEXT_CHARS:
        text = text[:MAX_TEXT_CHARS] + "\n\n[... texto truncado ...]"
    
    prompt = f"""
Eres un redactor especializado en eventos de ajedrez.
FECHA DE HOY: 26 de diciembre de 2025

A partir del texto siguiente, genera un artículo en HTML PURO listando SOLO los torneos y eventos de ajedrez FUTUROS.

REGLAS ESTRICTAS:
- SOLO incluir eventos con fecha POSTERIOR al 26 de diciembre de 2025
- DESCARTAR completamente cualquier evento con fecha anterior o igual a hoy
- Si la fecha es 27, 28, 29, 30, 31 de diciembre de 2025, o cualquier fecha de enero 2026 en adelante: INCLUIR
- Si la fecha es 26, 25, 24... de diciembre de 2025 o anterior: IGNORAR

Para CADA evento incluye OBLIGATORIAMENTE:
1. Nombre del torneo/evento
2. Fecha y HORA exactas
3. Modalidad: PRESENCIAL o ONLINE (si es en Lichess, Chess.com u otra plataforma, indicar "ONLINE - [plataforma]")
4. Lugar de juego (para presenciales) o plataforma (para online)
5. Enlace a más información (si existe)
6. Breve descripción

REQUISITOS DE FORMATO HTML:
- Usa SOLO etiquetas HTML, NUNCA Markdown
- Título principal con <h1>
- Cada evento como sección con <h2>
- Datos del evento en lista <ul><li>
- Para torneos ONLINE, añadir: <li><strong>Modalidad:</strong> 💻 ONLINE - Lichess</li>
- Para torneos PRESENCIALES: <li><strong>Modalidad:</strong> 🏛️ Presencial</li>
- Enlaces con <a href="URL" target="_blank">texto</a>
- Párrafos con <p>
- Negrita con <strong>, NO con **
- Idioma: gallego

EJEMPLO TORNEO PRESENCIAL:
<h2>Torneo Nadal Cariño</h2>
<ul>
<li><strong>Fecha:</strong> 29 de decembro de 2025, 17:00h</li>
<li><strong>Modalidad:</strong> 🏛️ Presencial</li>
<li><strong>Lugar:</strong> Casa da Cultura, Cariño</li>
<li><strong>Máis info:</strong> <a href="https://..." target="_blank">Ver convocatoria</a></li>
</ul>

EJEMPLO TORNEO ONLINE:
<h2>Torneo Aninovo 2026</h2>
<ul>
<li><strong>Fecha:</strong> 1 de xaneiro de 2026, 00:30h</li>
<li><strong>Modalidad:</strong> 💻 ONLINE - Lichess</li>
<li><strong>Plataforma:</strong> <a href="https://lichess.org/..." target="_blank">Lichess AGAX</a></li>
</ul>

Si no hay eventos futuros, indícalo claramente.
NO uses: **, *, #, ##, - para listas

TEXTO:
{text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )

    return response.choices[0].message.content
