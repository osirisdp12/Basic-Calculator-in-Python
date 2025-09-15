
def sumar(lista_de_números):
    return sum(lista_de_números)

def restar(lista_de_números):
    resultado = lista_de_números[0]
    for num in lista_de_números[1:]:
        resultado -= num
    return resultado

def multiplicar(lista_de_números):
    resultado = 1
    for num in lista_de_números:
        resultado *= num
    return resultado

def dividir(lista_de_números):
    resultado = lista_de_números[0]
    for num in lista_de_números[1:]:
        if num == 0: 
            return "Error: No se puede dividir por cero"
        resultado /= num
    return resultado

while True:
    print("\n Calculadora Básica")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Elige una opción (1-5): ")

    if opcion == '5':
        print("¡Hasta luego!")
        break

    elif opcion == '1':
        #try:
        entrada = input("Ingresa los números separados por espacio: ")
        numeros_str=entrada.split()
        numeros=list(map(float,numeros_str))
        print(numeros)
        resultado= sumar(numeros)
        print(f'Resultado:{resultado}')
  
    elif opcion =='2':
        entrada = input("Ingresa los números separados por espacio: ")
        numeros_str=entrada.split()
        numeros=list(map(float,numeros_str))
        resultado = restar (numeros)
        print(f'Resultado:{resultado}')
   
    elif opcion == '3':
        entrada = input("Ingresa los números separados por espacio: ")
        numeros_str = entrada.split()
        numeros=list(map(float,numeros_str))
        resultado = multiplicar (numeros)
        print(f'Resultado:{resultado}')
    
    elif opcion == '4':
        entrada = input("Ingresa los números separados por espacio: ")
        numeros_str = entrada.split()
        numeros=list(map(float,numeros_str))
        resultado = dividir (numeros)
        print(f'Resultado:{resultado}')