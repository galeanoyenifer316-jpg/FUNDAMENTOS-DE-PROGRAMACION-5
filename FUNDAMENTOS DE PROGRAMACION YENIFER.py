# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
# Estudiante: Yenifer Tatiana Galeano Campos

# 1. Datos iniciales: Matriz con 5 sesiones [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    ["CLI-01", 240, 12],
    ["CLI-02", 45, 6],
    ["CLI-03", 130, 2],
    ["CLI-04", 150, 6],
    ["CLI-05", 210, 5]
]

# 2. Módulo: Función que calcula la clasificación de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# 3. Salida: Informe con el ID del cliente y su clasificación final
def generar_informe(matriz_sesiones):
    print("=== INFORME DE NIVEL DE COMPROMISO POR SESIÓN ===")
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"ID del Cliente: {id_cliente} - Clasificación de compromiso: {clasificacion}")

# Ejecución del programa
generar_informe(sesiones)
