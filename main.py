
from fibonacci import fibonacci
from factorial import factorial
from primos import es_primo
from perfectos import numeros_perfectos

def mostrar_menu():
    print("
--- MENÚ PRINCIPAL ---")
    print("1. Calcular Fibonacci")
    print("2. Calcular Factorial")
    print("3. Verificar número primo")
    print("4. Generar N números perfectos")
    print("5. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            n = int(input("Ingrese un número para Fibonacci: "))
            print(f"Resultado: {fibonacci(n)}")
        elif opcion == "2":
            n = int(input("Ingrese un número para Factorial: "))
            print(f"Resultado: {factorial(n)}")
        elif opcion == "3":
            n = int(input("Ingrese un número para verificar si es primo: "))
            print(f"¿Es primo?: {es_primo(n)}")
        elif opcion == "4":
            n = int(input("Ingrese cuántos números perfectos desea: "))
            print(f"Números perfectos: {numeros_perfectos(n)}")
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
