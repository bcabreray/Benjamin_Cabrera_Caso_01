from modelo.registro_notas import RegistroNotas

def main():
    # Instanciar el gestor del sistema
    sistema = RegistroNotas()

    # 1. Registrar 2 estudiantes
    sistema.agregar_estudiante("2026-001", "Ana Gómez")
    sistema.agregar_estudiante("2026-002", "Carlos Pérez")

    # 2. Registrar 2 asignaturas
    sistema.agregar_asignatura("POO-01", "Programación Orientada a Objetos")
    sistema.agregar_asignatura("BD-01", "Bases de Datos")

    # 3. Registrar 3 notas
    # Ana Gómez toma ambas materias
    sistema.registrar_nota("2026-001", "POO-01", 9.5)
    sistema.registrar_nota("2026-001", "BD-01", 8.7)
    # Carlos Pérez toma una materia
    sistema.registrar_nota("2026-002", "POO-01", 7.8)

    # 4. Mostrar el promedio de un estudiante
    matricula_consulta = "2026-001"
    promedio_ana = sistema.promedio_estudiante(matricula_consulta)
    
    print("=" * 50)
    print(f"Reporte Académico Académico - Matrícula: {matricula_consulta}")
    print("=" * 50)
    
    # Mostrar el detalle antes del promedio para verificar coherencia
    for nota in sistema.obtener_notas_estudiante(matricula_consulta):
        print(f"Materia: {nota.asignatura.nombre:<35} | Nota: {nota.calificacion}")
        
    print("-" * 50)
    print(f"Promedio Final: {promedio_ana:.2f}")
    print("=" * 50)

if __name__ == "__main__":
    main()