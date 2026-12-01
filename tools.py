
import requests
from bs4 import BeautifulSoup

from extracciones import extraer_detalles_libro

def completar_libros(libros):

    for libro in libros:

        try:
            response = requests.get(libro["url"], timeout=10)
            response.raise_for_status()
            response.encoding = "utf-8"
            soup = BeautifulSoup(response.text, "html.parser")
            libro.update(extraer_detalles_libro(soup))

        except requests.exceptions.RequestException as e:
            print(f'Error en {libro["url"]}: {e}')
            
    return libros
