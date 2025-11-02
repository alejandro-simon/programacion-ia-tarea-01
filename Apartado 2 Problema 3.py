'''
    Problema 3. Trabajo con conjuntos
    Escribe una función que reciba dos listas de enteros y devuelva un diccionario
    con la siguiente información (ES OBLIGATORIO USAR CONJUNTOS PARA
    CALCULARLOS)
    1. La intersección de ambos conjuntos (elementos comunes).
    2. La unión de ambos conjuntos (todos los elementos sin duplicados).
    3. La diferencia simétrica (elementos que están en uno u otro conjunto,
    pero no en ambos). 
'''

def trabajo_conjuntos(lista_enteros_1, lista_enteros_2):
    if None == lista_enteros_1 or type(lista_enteros_1) != list or None == lista_enteros_2 or type(lista_enteros_2) != list:
        return None
    
    conjunto_lista_enteros_1 = set(lista_enteros_1)
    conjunto_lista_enteros_2 = set(lista_enteros_2)

    resultado = {}

    resultado["La intersección de ambos conjuntos"]=  list(conjunto_lista_enteros_1 & conjunto_lista_enteros_2)
    resultado["La unión de ambos conjuntos"]= list(conjunto_lista_enteros_1 | conjunto_lista_enteros_2)
    resultado["La diferencia simétrica"]= list(conjunto_lista_enteros_1 ^ conjunto_lista_enteros_2)

    return resultado

print(trabajo_conjuntos([1,2,3], [2,3,4,5]))
