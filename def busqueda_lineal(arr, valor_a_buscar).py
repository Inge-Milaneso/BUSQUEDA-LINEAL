def busqueda_lineal(arr, valor_a_buscar):
    """
    Realiza una búsqueda lineal en un arreglo unidimensional.

    Args:
        arr (list): El arreglo de números.
        valor_a_buscar (int or float): El valor a buscar.

    Returns:
        int: El número de comparaciones realizadas.
    """
    n_comparaciones = 0
    for elemento in arr:
        n_comparaciones += 1
        if elemento == valor_a_buscar:
            return n_comparaciones
    return n_comparaciones
# Caso 1: El valor se encuentra en el arreglo
numeros = [10, 25, 30, 45, 50, 65, 80]
valor = 45
comparaciones_caso1 = busqueda_lineal(numeros, valor)
print(f"Arreglo: {numeros}")
print(f"Valor a buscar: {valor}")
print(f"Comparaciones realizadas: {comparaciones_caso1}")
print("El valor fue encontrado en la búsqueda.")

print("\n" + "-"*30 + "\n")

# Caso 2: El valor NO se encuentra en el arreglo
numeros_2 = [10, 25, 30, 45, 50, 65, 80]
valor_2 = 90
comparaciones_caso2 = busqueda_lineal(numeros_2, valor_2)
print(f"Arreglo: {numeros_2}")
print(f"Valor a buscar: {valor_2}")
print(f"Comparaciones realizadas: {comparaciones_caso2}")
print("El valor NO fue encontrado en la búsqueda.")