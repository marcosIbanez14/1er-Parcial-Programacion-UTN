from random import randint
from funciones import convertir_a_minusculas
from funciones import imprimir_lista
from funciones import calcular_porcentajes
from funciones import swap
lista_cantidad = []
lista_letra = []
lista_caracter = []
mayusculas = 0
minusculas = 0
numericos = 0
letra_baja = 0
salir = False
bandera = False
bandera_orden = False

while salir == False:
        
    
    print("menu de opciones")
    print("1) Generar Datos")
    print("2) Mostrar Datos")
    print("3) Calcular Porcentajes")
    print("4) Informar Letras Mas Comunes")
    print("5) Ordenar y Mostrar")
    print("6) Salir")
        
    opcion = int(input("Seleccione una opcion: "))
    
    while opcion != 1 and bandera == False:
        print("Para acceder a las demas opciones primero se deben generar datos")
        
        opcion = int(input("Seleccione una opcion: "))
    
    match opcion:
        case 1:
            mayusculas = 0
            minusculas = 0
            numericos = 0
            bandera_orden = False
            bandera = True
            lista_caracter = []
            for i in range(75):
                rango = randint(1, 3)

                if rango == 1:
                    numero_random = chr(randint(65, 90))
                    lista_caracter = lista_caracter + [numero_random]
                    mayusculas = mayusculas + 1
                elif rango == 2:
                    numero_random = chr(randint(97, 122))
                    lista_caracter = lista_caracter + [numero_random]
                    minusculas = minusculas + 1
                else:
                    numero_random = chr(randint(48, 57))
                    lista_caracter = lista_caracter + [numero_random]
                    numericos = numericos + 1
        case 2:
            imprimir_lista(lista_caracter)
            
        case 3:
            calcular_porcentajes(mayusculas, minusculas, numericos)

        case 4:
            if bandera_orden == False:
                print("Primero ordená los datos (opción 5)")
            else:
                maximo = lista_cantidad[0]
                for i in range(len(lista_cantidad)):
                    if lista_cantidad[i] > maximo:
                        maximo = lista_cantidad[i]
                    elif lista_cantidad[i] == maximo:
                        print("Caracter mas veces generado", lista_letra[i], end=", ")
                        print("Numero de veces Generado: ", maximo)                
        case 5:
            bandera_orden = True
            print("Seleccione el criterio de ordenamiento")
            orden = input("Ingrese orden (ASC o DESC): ")
            orden = convertir_a_minusculas(orden)
            criterio = input("a) Orden alfabetico  b) Segun cantidad: ")
            criterio = convertir_a_minusculas(criterio)

            for letra in lista_caracter:
                if ord(letra) >= 65 and ord(letra) <= 90:
                    letra_baja = chr(ord(letra) + 32)
                else:
                    letra_baja = letra
                if ord(letra_baja) >= 97 and ord(letra_baja) <= 122:
                    bandera = False
                    for j in range(len(lista_letra)):
                        if lista_letra[j] == letra_baja:
                            bandera = True
                            lista_cantidad[j] += 1
                    if bandera == False:
                        lista_letra += [letra_baja]
                        lista_cantidad += [1]

            for i in range(len(lista_letra) - 1):
                for j in range(i + 1, len(lista_letra)):
                    if criterio == "a" and orden == "asc":
                        if lista_letra[j] < lista_letra[i]:
                            swap(lista_letra, lista_cantidad, i, j)

                    elif criterio == "a" and orden == "desc":
                        if  lista_letra[j] > lista_letra[i]:
                            swap(lista_letra, lista_cantidad, i, j)
                
                    elif criterio == "b" and orden == "asc":
                        if lista_cantidad[j] < lista_cantidad[i]:
                            swap(lista_letra, lista_cantidad, i, j)
                    else:
                        if lista_cantidad[j] > lista_cantidad[i]:
                            swap(lista_letra, lista_cantidad, i, j)

            for i in range(len(lista_letra)):
                print(lista_letra[i], lista_cantidad[i])
        
        case 6:
            salir = True
        
        case _:
            print("por favor ingrese una opcion del menu")        




range(1, 10, 2)
