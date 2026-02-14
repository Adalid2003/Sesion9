class Estudiante:
    def __init__(self, nombres, apellidos, edad):
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__edad = int(edad)

    def mostrar_info(self):
        return f"{self.__nombres} {self.__apellidos} - {self.__edad} años"

def cargar_estudiantes(ruta_archivo):
    lista_estudiantes = []

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.strip().split("|")

            if len(datos) == 3:
                nombres, apellidos, edad = datos
                estudiante = Estudiante(nombres, apellidos, edad)
                lista_estudiantes.append(estudiante)

    return lista_estudiantes

ruta = "Unidad 5/estudiantes_practica.txt"

estudiantes = cargar_estudiantes(ruta)

print("Listado de estudiantes:\n")

for est in estudiantes:
    print(est.mostrar_info())
