class Estudiante:
    def __init__(self, nombre, carrera, nota):
        # Atributos
        self.nombre = nombre
        self.carrera = carrera
        self.nota = nota

    # Método 1
    def presentarse(self):
        print("Soy", self.nombre, "y estudio", self.carrera)

    # Método 2
    def revisar_nota(self):
        if self.nota >= 7:
            print(self.nombre, "aprobó con", self.nota)
        else:
            print(self.nombre, "reprobó con", self.nota)


# Crear dos objetos
estudiante1 = Estudiante("Ana", "Tecnología de la Información", 9)
estudiante2 = Estudiante("Luis", "Tecnología de la Información", 5)

# Usar los objetos
estudiante1.presentarse()
estudiante2.presentarse()

estudiante1.revisar_nota()
estudiante2.revisar_nota()

