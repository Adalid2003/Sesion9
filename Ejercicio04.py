import csv
import os


class Usuario:
    def __init__(self, identificador, nombres, apellidos, facultad):
        self.__identificador = identificador
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__facultad = facultad

    def get_identificador(self):
        return self.__identificador

    def get_nombres(self):
        return self.__nombres

    def get_apellidos(self):
        return self.__apellidos

    def get_facultad(self):
        return self.__facultad

    def to_list(self, tipo):
        return [
            tipo,
            self.__identificador,
            self.__nombres,
            self.__apellidos,
            self.__facultad
        ]


class Estudiante(Usuario):
    pass


class Profesor(Usuario):
    pass


class GestorArchivo:
    archivo = "usuarios.csv"

    @classmethod
    def inicializar(cls):
        if not os.path.exists(cls.archivo):
            with open(cls.archivo, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["tipo", "identificador", "nombres", "apellidos", "facultad"])

    @classmethod
    def guardar_usuario(cls, usuario, tipo):
        with open(cls.archivo, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(usuario.to_list(tipo))


def main():
    GestorArchivo.inicializar()

    print("1. Crear Estudiante")
    print("2. Crear Profesor")
    opcion = input("Seleccione opción: ")

    identificador = input("Usuario/Carnet: ")
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    facultad = input("Facultad: ")

    if opcion == "1":
        usuario = Estudiante(identificador, nombres, apellidos, facultad)
        GestorArchivo.guardar_usuario(usuario, "Estudiante")
        print("Estudiante guardado correctamente.")

    elif opcion == "2":
        usuario = Profesor(identificador, nombres, apellidos, facultad)
        GestorArchivo.guardar_usuario(usuario, "Profesor")
        print("Profesor guardado correctamente.")

    else:
        print("Opción inválida.")


if __name__ == "__main__":
    main()
