# Datos iniciales de los empleados
DATOS_EMPLEADOS = [
    {"nombre": "Ana García", "horas": 160, "tarifa": 15.5},
    {"nombre": "Luis Pérez", "horas": 150, "tarifa": 18.0},  # Corregido: horas como número entero
    {"nombre": "Marta López", "horas": 165, "tarifa": 12.0},
]

TASA_DESCUENTO = 0.15


def calcular_bruto(h, t):
    """Calcula el salario bruto a partir de las horas trabajadas y la tarifa."""
    return h * t


def calcular_neto(salario_bruto):
    """Calcula el salario neto aplicando la tasa de descuento fija."""
    descuento = salario_bruto * TASA_DESCUENTO
    return salario_bruto - descuento


def generar_informe(lista_empleados):
    """Recorre la lista de empleados e imprime el salario neto formateado a dos decimales."""
    for empleado in lista_empleados:
        nombre = empleado["nombre"]
        horas = empleado["horas"]
        tarifa = empleado["tarifa"]

        salario_bruto = calcular_bruto(horas, tarifa)
        salario_neto = calcular_neto(salario_bruto)

        print(f"Informe de {nombre}: Salario Neto: ${salario_neto:.2f}")


generar_informe(DATOS_EMPLEADOS)
