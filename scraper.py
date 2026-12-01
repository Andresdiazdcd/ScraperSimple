# Importaciones
import re
import csv
import json
import requests # sirve para enviar solicitudes HTTP de forma sencilla y leer las respuestas de servidores web o APIs
from bs4 import BeautifulSoup # leer, navegar, buscar y extraer datos de archivos HTML y XML de forma sencilla
from urllib.parse import urljoin

from extracciones import extraer_libros, extraer_todos_libros
from tools import completar_libros

from lectura_guardado import url

def main(url):
    # Obtener la página inicial
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")
    
    except requests.exceptions.RequestException as e:
        print(f'Error {url}: {e}')
        return
    # Extraer los libros del catálogo
    libros = extraer_todos_libros(soup, url)
    # Completar los detalles de los primeros 5 libros
    completar_libros(libros[:5])
    # Guardar los resultados en JSON
    with open("libros.json", "w", encoding="utf-8") as archivo:
        json.dump(libros, archivo, indent=4, ensure_ascii=False)
    return 

if __name__ == "__main__":
    main(url)