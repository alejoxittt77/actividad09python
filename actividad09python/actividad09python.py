MaxTamC = 10
A = [0] * MaxTamC
frente = 0
final = 0
contador = 0

# Inicializar la cola
frente = 0
final = 0

respuesta = input("¿Desea agregar elementos a la cola? (s/n): ").lower()

while (respuesta == 's') and contador < 10:

    if (final + 1) % MaxTamC == frente:
        print("Desbordamiento de la cola")
        exit()

    elemento = int(input("Ingrese un elemento para la cola: "))

    final = (final + 1) % MaxTamC
    A[final] = elemento
    contador += 1

    print(f"Elemento {contador} agregado a la cola: {elemento}")

    if contador < 10:
        respuesta = input("¿Desea agregar más elementos a la cola? (s/n): ").lower()

# Validar si la cola está vacía
if frente == final:
    print("La cola está vacía")
    exit()

# Obtener el primer elemento
primerElemento = A[(frente + 1) % MaxTamC]
print(f"El primer elemento de la cola es: {primerElemento}")

# Eliminar un elemento
frente = (frente + 1) % MaxTamC

# Imprimir elementos
print("Elementos de la cola en el orden en que fueron ingresados:")

i = (frente + 1)
while i != (final + 1):
    print(A[i])
    i = (i + 1) % MaxTamC

print()
