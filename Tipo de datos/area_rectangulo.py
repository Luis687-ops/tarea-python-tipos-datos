"""
Programa: Cálculo del área de un rectángulo
Autor: Danny Pérez
Descripción:
Este programa solicita al usuario el ancho y el alto de un rectángulo,
calcula el área y muestra el resultado en pantalla.
Utiliza diferentes tipos de datos: int, float, string y boolean.
"""

# Función para calcular el área del rectángulo
def calcular_area_rectangulo(ancho, alto):
    area = ancho * alto
    return area


# Programa principal
print("=== PROGRAMA PARA CALCULAR EL ÁREA DE UN RECTÁNGULO ===")

# Entrada de datos (float)
ancho_rectangulo = float(input("Ingrese el ancho del rectángulo en metros: "))
alto_rectangulo = float(input("Ingrese el alto del rectángulo en metros: "))

# Validación usando boolean
datos_validos = ancho_rectangulo > 0 and alto_rectangulo > 0

# Condicional
if datos_validos:
    # Cálculo del área
    area_calculada = calcular_area_rectangulo(ancho_rectangulo, alto_rectangulo)

    # Salida de datos (string + float)
    print("El área del rectángulo es:", area_calculada, "metros cuadrados")
else:
    print("Error: Los valores ingresados deben ser mayores que cero.")
