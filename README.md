# Web Scraping with Python

Proyecto de aprendizaje y práctica de web scraping utilizando Python, Requests y BeautifulSoup.

El objetivo es extraer información del catálogo de [Books to Scrape](https://books.toscrape.com/), recorriendo sus distintas páginas y accediendo a los detalles individuales de cada producto.

## Contenidos

- Extracción y procesamiento de HTML.
- Navegación y paginación de sitios web.
- Limpieza y estructuración de datos.
- Manejo de errores HTTP y datos faltantes.
- Exportación de información a JSON y CSV.
- Consultas a APIs REST mediante GET y POST.

## Estructura del proyecto

- `scraper.py`: programa principal.
- `extracciones.py`: funciones de extracción de datos.
- `tools.py`: funciones auxiliares.
- `lectura_guardado.py`: lectura y almacenamiento de información.
- `training.ipynb`: ejercicios y pruebas de aprendizaje.
- `url.txt`: URL del sitio web.

## Instalación y ejecución

Instalar las dependencias:

```bash
pip install requests beautifulsoup4
```

Ejecutar el scraper:

```bash
python scraper.py
```

## Propósito

Familiarizarse con herramientas de extracción automatizada de datos, modularización de código y buenas prácticas básicas de programación en Python.