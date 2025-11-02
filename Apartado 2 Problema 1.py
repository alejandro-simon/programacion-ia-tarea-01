'''
    Problema 1. Procesamiento de una lista de enteros.
    Crea una función que reciba una lista de enteros por parámetro y devuelva otra
    lista, de acuerdo a las siguientes acciones:
    1. Eliminar los números negativos de la lista.
    2. Eliminar los valores que están repetidos, quedándonos con uno de ellos.
    3. Ordenar los números resultantes de menor a mayor.
    Por ejemplo, si le pasara [4, -1, 2, 4, 3, -5, 2], debería retornar [2,3,4]. 
'''

def procesar_lista_enteros(lista_enteros):
    if None == lista_enteros or type(lista_enteros) != list:
        return None

    lista_sin_duplicados = set(lista_enteros)
    lista_valores_admitidos = []
    
    for numero in lista_sin_duplicados:
        if numero > 0:
            lista_valores_admitidos.append(numero)
        
    lista_valores_admitidos.sort()
    return lista_valores_admitidos

print(procesar_lista_enteros([4, -1, 2, 4, 3, -5, 2]))
