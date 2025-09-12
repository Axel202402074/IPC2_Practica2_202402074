class Paciente:
    def __init__(self, nombre, edad, especialidad):
        self.nombre = nombre
        self.edad = edad
        self.especialidad = especialidad
        self.tiempo_atencion = self.calcular_tiempo()  # tiempo según especialidad
        self.tiempo_espera = 0  # se actualizará en la cola

    def calcular_tiempo(self):
        # tiempos de atención según especialidad
        tiempos = {
            "Medicina General": 10,
            "Pediatría": 15,
            "Ginecología": 20,
            "Dermatología": 25
        }
        return tiempos.get(self.especialidad, 10)

