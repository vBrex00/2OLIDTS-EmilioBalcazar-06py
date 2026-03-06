def saludar():
    nombre = input("ingrese su nombre: ")
    edad = int(input("ingrese su edad: "))
    print("bienvenido, " + nombre + ". Tu edad es " + str(edad))

def imprimir_arreglo_estatico():
    arreglo_estatico = [5, 10, 15, 20, 25]
    print("arreglo estatico:")
    for i in range(5):
        print(arreglo_estatico[i], end=" ")
    print()

def crear_vector_dinamico(size):
    return [0] * size

def ingresar_numeros(vec, size):
    print("ingrese " + str(size) + " numeros enteros:")
    for i in range(size):
        print("Numero " + str(i + 1) + ": ", end="")
        vec[i] = int(input())

def calcular_suma(vec, size):
    suma = 0
    for i in range(size):
        suma += vec[i]
    return suma

def encontrar_mayor(vec, size):
    mayor = vec[0]
    for i in range(1, size):
        if vec[i] > mayor:
            mayor = vec[i]
    return mayor

def encontrar_menor(vec, size):
    menor = vec[0]
    for i in range(1, size):
        if vec[i] < menor:
            menor = vec[i]
    return menor

def calcular_promedio(suma, size):
    return suma / size

def imprimir_vector(vec, size):
    print("vector dinamico:", end="")
    for i in range(size):
        print(" " + str(vec[i]), end="")
    print()

def ingresar_matriz(matriz):
    print("ingrese valores para la matriz 2x3:")
    for i in range(2):
        for j in range(3):
            print("Elemento [" + str(i) + "][" + str(j) + "]: ", end="")
            matriz[i][j] = float(input())

def calcular_suma_matriz(matriz):
    suma = 0.0
    for i in range(2):
        for j in range(3):
            suma += matriz[i][j]
    return suma

def imprimir_matriz_original(matriz):
    print("matriz original:", end="")
    for i in range(2):
        for j in range(3):
            print(" " + str(matriz[i][j]), end="")
        print()
    print(end="")

def imprimir_cuadrados(matriz):
    print("valores elevados al cuadrado:")
    for i in range(2):
        for j in range(3):
            print("Posicion [" + str(i) + "][" + str(j) + "] = " + str(matriz[i][j] * matriz[i][j]))

# Main execution
saludar()
imprimir_arreglo_estatico()
size = 5
vectordinamico = crear_vector_dinamico(size)
ingresar_numeros(vectordinamico, size)
suma = calcular_suma(vectordinamico, size)
mayor = encontrar_mayor(vectordinamico, size)
menor = encontrar_menor(vectordinamico, size)
promedio = calcular_promedio(suma, size)
imprimir_vector(vectordinamico, size)
print("promedio: " + str(promedio))
print("numero mayor: " + str(mayor))
print("numero menor: " + str(menor))
print()

matriz = [[0.0 for _ in range(3)] for _ in range(2)]
ingresar_matriz(matriz)
imprimir_matriz_original(matriz)
imprimir_cuadrados(matriz)
sumamatriz = calcular_suma_matriz(matriz)
print("suma total de la matriz: " + str(sumamatriz))