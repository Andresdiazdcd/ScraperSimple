import re
import requests # sirve para enviar solicitudes HTTP de forma sencilla y leer las respuestas de servidores web o APIs
from bs4 import BeautifulSoup # leer, navegar, buscar y extraer datos de archivos HTML y XML de forma sencilla
from urllib.parse import urljoin


def extraer_libros(soup, url):
    libros = soup.find_all("article", class_="product_pod")
    libros_list = []

    for libro in libros:
        titulo = libro.find("a", attrs={"title": True})["title"]
        precio = libro.find("p", class_="price_color").get_text()
        precio = float(precio.replace("£", ""))
        disponibilidad = libro.find("p", class_= "instock availability").get_text().strip()
        ratings ={"One":1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating = libro.find("p", class_="star-rating")["class"][1]

        url_libro = libro.find("a")["href"]
        url_abs_libro = urljoin(url, url_libro)

        libros_list.append({"titulo": titulo, "precio": precio,
                            "disponibilidad": disponibilidad, "rating": ratings[rating], "url": url_abs_libro})
        
    return libros_list


def extraer_todos_libros(soup_inicial, url_inicial):
    soup = soup_inicial
    url = url_inicial
    todos_libros = []
    paginas_revisadas = 0
    boton_next = True
    todos_libros.extend(extraer_libros(soup, url_inicial))
    print(todos_libros)
    if todos_libros != []:
        paginas_revisadas += 1
    else:
        return print("Error con primera página, no se extrajeron libros")

    while boton_next == True:

        next_button = soup.find("li", class_ ="next")
        if next_button is None:
            print("No hay más páginas")
            break
        else:
            enlace_next = next_button.find("a")["href"]
            print(enlace_next)
        url_next = urljoin(url, enlace_next)
        url = url_next # actualizo URL
        response_next = requests.get(url_next)
        response_next.encoding = "utf-8"
        soup_next = BeautifulSoup(response_next.text, "html.parser")
        
        if paginas_revisadas > 50:
            print(enlace_next)

        soup = soup_next # actualizamos soup base

        libros_pagina_next = extraer_libros(soup_next, url)
        todos_libros.extend(libros_pagina_next)
        paginas_revisadas += 1
        print(f"Páginas revisadas: {paginas_revisadas}")

    titulos = [libro["titulo"] for libro in todos_libros]
    print(f"Total páginas revisadas: {paginas_revisadas}\n")
    print(f"Total de libros extraídos: {len(todos_libros)}\n")
    print(f"Títulos repetidos: {len(titulos) - len(set(titulos))}")
    return todos_libros

def extraer_detalles_libro(soup_catologo):
    detalles = dict()
    descripcion = soup_catologo.find("div", id="product_description")

    if descripcion is not None:
        descripcion_text = descripcion.find_next_sibling("p")
        if descripcion_text is not None:
            descripcion = descripcion_text.get_text()
            detalles["descripción"] = descripcion
    else:
        descripcion = None

    #categoria
    categoria = str()
    categoria = soup_catologo.find("ul", class_ = "breadcrumb")
    elementos = categoria.find_all("li")
    categoria = elementos[2].get_text().strip()

    detalles["categoria"]= categoria

    upc = None
    stock = None

    tabla = soup_catologo.find("table")

    if tabla is not None:

        tabla = tabla.find_all("tr")

        for fila in tabla:

            if fila.find("th").get_text() == "UPC":
                upc = fila.find("td").get_text()

            elif fila.find("th").get_text() == "Availability":
                text_stock = fila.find("td").get_text()
                stock_encontrar = re.search(r"\d+", text_stock)
                
                if stock_encontrar is not None:
                    stock = int(stock_encontrar.group())

    detalles["upc"] = upc
    detalles["stock"]=stock
    
    return detalles
