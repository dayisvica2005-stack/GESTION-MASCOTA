

# Sistema de gestion de mascotas
# Programacion tradicional

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    print("\n--- REGISTRO DE MASCOTA ---")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

    return mascota


# Funcion para mostrar la informacion
def mostrar_informacion(mascota):
    print("\n--- INFORMACION DE LA MASCOTA ---")
    print("Nombre:", mascota["nombre"])
    print("Especie:", mascota["especie"])
    print("Edad:", mascota["edad"], "años")


# Programa principal
mascota = registrar_mascota()
mostrar_informacion(mascota)