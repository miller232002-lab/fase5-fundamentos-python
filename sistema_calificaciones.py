# Fase 5 - Evaluación Final POA
# Asignatura: Fundamentos de Programación
# Autor: Miller Castillo
# Descripción: Sistema básico para calcular promedios y estado de aprobación de estudiantes.

def pedir_nota(numero_nota):
    """Solicita una nota válida entre 0.0 y 5.0."""
    while True:
        try:
            nota = float(input(f"  Ingrese la nota {numero_nota} (0.0 a 5.0): "))
            if 0.0 <= nota <= 5.0:
                return nota
            else:
                print("  Error: La nota debe estar entre 0.0 y 5.0.")
        except ValueError:
            print("  Error: Ingrese un valor numérico válido.")


def main():
    print("=== SISTEMA DE CALIFICACIONES ===")
    
    while True:
        try:
            cantidad = int(input("¿Cuántos estudiantes desea registrar?: "))
            if cantidad > 0:
                break
            print("Ingrese un número mayor a cero.")
        except ValueError:
            print("Error: Ingrese un número entero.")

    estudiantes = []
    aprobados = 0
    reprobados = 0
    suma_promedios = 0.0

    # Registro de datos
    for i in range(1, cantidad + 1):
        print(f"\nEstudiante #{i}")
        nombre = input("  Nombre del estudiante: ").strip()
        n1 = pedir_nota(1)
        n2 = pedir_nota(2)
        n3 = pedir_nota(3)

        promedio = round((n1 + n2 + n3) / 3, 2)
        suma_promedios += promedio

        if promedio >= 3.0:
            estado = "Aprobado"
            aprobados += 1
        else:
            estado = "Reprobado"
            reprobados += 1

        estudiantes.append({
            "nombre": nombre,
            "promedio": promedio,
            "estado": estado
        })

    # Resultados finales
    print("\n=== RESUMEN DE RESULTADOS ===")
    for est in estudiantes:
        print(f"- {est['nombre']}: Promedio = {est['promedio']} | Estado: {est['estado']}")

    promedio_grupo = round(suma_promedios / cantidad, 2)
    print("\n=== ESTADÍSTICAS DEL GRUPO ===")
    print(f"Promedio general del grupo: {promedio_grupo}")
    print(f"Total aprobados: {aprobados}")
    print(f"Total reprobados: {reprobados}")


if __name__ == "__main__":
    main()
