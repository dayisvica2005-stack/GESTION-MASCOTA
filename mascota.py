
# SISTEMA DE GESTION DE MASCOTAS
# PROGRAMACION ORIENTADA A OBJETOS

# Definicion de la clase Mascota
class Mascota:

    # Constructor: inicializa los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n===== INFORMACION DE LA MASCOTA =====")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau miau!")
        elif self.especie.lower() == "vaca":
            print(self.nombre, "dice: ¡Muuu!")
        else:
            print(self.nombre, "hace un sonido.")
