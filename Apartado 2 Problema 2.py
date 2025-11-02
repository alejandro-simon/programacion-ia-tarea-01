'''
    Problema 2. Frecuencia de palabras en un texto.
    Escribe una función que reciba por parámetro una lista de palabras y la ruta a
    un fichero de texto y devuelva un diccionario que muestre cuantas veces
    aparecen las distintas palabras de la lista en el fichero de texto. Haz un pequeño
    programa que la ponga a prueba.
    Requisitos:
    1. Eliminar signos de puntuación y convertir todo a minúsculas.
    2. Usar un diccionario donde la clave sea la palabra y el valor su frecuencia.
    3. Mostrar las palabras y sus frecuencias de forma ordenada por la palabra. 
'''

import re

def recuento_palabras(lista_palabras, ruta_fichero_texto):
    if(None == lista_palabras or type(lista_palabras) != list):
        return None

    try:
        with open(ruta_fichero_texto, 'r', encoding='utf-8') as fichero_texto:
            contenido = fichero_texto.read()
    except FileNotFoundError:
        return f"ERROR: El fichero no existe"
    except Exception:
        return "Ocurrió un error"
    
    contenido = contenido.lower()
    contenido = re.sub(r"[.,;:¡!¿?\-—()\"'«»\[\]{}]", '', contenido)

    palabras_texto = contenido.split()

    resultado = {}

    for palabra_buscar in lista_palabras:
        resultado[palabra_buscar.lower()]=palabras_texto.count(palabra_buscar.lower())

    return dict(sorted(resultado.items()))

print(recuento_palabras(["HolA", "no se encuentra", "python"], "Apartado 2 Problema 2 fichero texto.txt"))