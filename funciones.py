

def convertir_a_minusculas(cadena:str)->str:
    """
    Normaliza una cadena convirtiendola a minusculas.\n
    Parametros:
    -cadena: (str) representa la cadena que se va a normalizar 
    Retorno:
    -return: (str) retorna la cadena normalizada 
    """
    resultado = ""
    for i in range(len(cadena)):
        if ord(cadena[i]) >= 65 and ord(cadena[i]) <= 90: # ES mayus?
            resultado += chr(ord(cadena[i]) + 32)
            nuevo_valor_ascii = ord(cadena[i]) + 32
            letra_minuscula = chr(nuevo_valor_ascii)
        else:
            resultado += cadena[i]
    return resultado


def swap(lista_a:list, lista_b:list, i:int, j:int)->None:
    """
    Intercambia los elementos de las posiciones i y j de dos listas paralelas
    Parametros:
    -lista_a: (list) primera lista a intercambiar 
    -lista_b: (list) segunda lista a intercambiar
    -i: (int) indice del primer elemento a intercambiar
    -j: (int) indice del segundo elemento a intercambiar
    Retorno:
    -return: (None) no retorna ningun valora
    """
    aux = lista_a[i]
    lista_a[i] = lista_a[j]
    lista_a[j] = aux
    aux = lista_b[i]
    lista_b[i] = lista_b[j]
    lista_b[j] = aux
    
def imprimir_lista(lista:list)->None:
    """
    Imprime los elementos de una lista en una sola línea con separadores específicos.
    Parametros:
    -lista: (list) lista de elementos a imprimir
    Retorno:
    -return: (None) no retorna ningun valor
    """
    for i in range(len(lista)):
        print(lista[i], end="")
        if i == 74:
            print(".")
        elif i == 24 or i == 49:
            print()
        else:
            print(", ", end="")

def calcular_porcentajes(contador_mayus:int, contador_minus:int, contador_numerico:int)->None:
    """
    Calcula e imprime el porcentaje de mayusculas, minusculas y numericos de una lista de 75 caracteres.
    Parametros:
    -contador_mayus: (int) cantidad de letras mayusculas
    -contador_minus: (int) cantidad de letras minusculas
    -contador_numerico: (int) cantidad de caracteres numericos
    Retorno:
    -return: (None) no retorna ningun valor
    """
    
    cant_mayusculas = (contador_mayus / 75) * 100
    cant_minusculas = (contador_minus / 75) * 100
    cant_numericos = (contador_numerico / 75) * 100
    print("Mayusculas:", int(cant_mayusculas), "%")
    print("Minusculas:", int(cant_minusculas), "%")
    print("Numericos:", int(cant_numericos), "%")