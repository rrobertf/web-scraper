import requests
from bs4 import BeautifulSoup
import datetime

# ── 1. La página que vamos a scrapear ──
URL = "https://news.ycombinator.com"  # Hacker News — noticias de tecnología

print("=== Web Scraper — Hacker News ===\n")
print(f"Obteniendo noticias de {URL}...\n")

# ── 2. Hacer la solicitud HTTP ──
respuesta = requests.get(URL)

# ── 3. Verificar que funcionó ──
if respuesta.status_code != 200:
    print(f"Error: No se pudo conectar. Código: {respuesta.status_code}")
    exit()

# ── 4. Parsear el HTML ──
soup = BeautifulSoup(respuesta.text, "html.parser")

# ── 5. Extraer los títulos y links ──
noticias = soup.find_all("span", class_="titleline")

print(f"{'#':<4} {'TÍTULO':<70} LINK")
print("-" * 120)

resultados = []

for i, noticia in enumerate(noticias[:20], start=1):
    enlace = noticia.find("a")
    if enlace:
        titulo = enlace.text.strip()
        link = enlace.get("href", "Sin link")
        print(f"{i:<4} {titulo[:68]:<70} {link[:50]}")
        resultados.append(f"{i}. {titulo} | {link}")

# ── 6. Guardar en archivo ──
fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("noticias.txt", "w") as archivo:
    archivo.write(f"Noticias de Hacker News — {fecha}\n")
    archivo.write("=" * 80 + "\n")
    for r in resultados:
        archivo.write(r + "\n")

print(f"\n✓ {len(resultados)} noticias guardadas en noticias.txt")