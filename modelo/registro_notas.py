from typing import List
from modelo.estudiante import Estudiante
from modelo.asignatura import Asignatura
from modelo.nota import Nota

class RegistroNotas:
    def __init__(self):
        self._estudiantes = {}
        self._asignaturas = {}
        self._notas = []

    def agregar_estudiante(self, matricula: str, nombre: str) -> None:
        if matricula not in self._estudiantes:
            self._estudiantes[matricula] = Estudiante(matricula, nombre)

    def agregar_asignatura(self, codigo: str, nombre: str) -> None:
        if codigo not in self._asignaturas:
            self._asignaturas[codigo] = Asignatura(codigo, nombre)

    def registrar_nota(self, matricula: str, codigo_asignatura: str, calificacion: float) -> None:
        estudiante = self._estudiantes.get(matricula)
        asignatura = self._asignaturas.get(codigo_asignatura)

        if not estudiante:
            raise ValueError(f"Error: Estudiante con matrícula {matricula} no encontrado.")
        if not asignatura:
            raise ValueError(f"Error: Asignatura con código {codigo_asignatura} no encontrada.")

        nueva_nota = Nota(estudiante, asignatura, calificacion)
        self._notas.append(nueva_nota)

    def obtener_notas_estudiante(self, matricula: str) -> List[Nota]:
        return [nota for nota in self._notas if nota.estudiante.matricula == matricula]

    def promedio_estudiante(self, matricula: str) -> float:
        notas_alumno = self.obtener_notas_estudiante(matricula)
        if not notas_alumno:
            return 0.0
        
        total = sum(nota.calificacion for nota in notas_alumno)
        return total / len(notas_alumno)
