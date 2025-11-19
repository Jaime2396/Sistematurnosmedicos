#   Sistema de Turnos Médicos 

# La cola de pacientes
cola_pacientes = []

def agregar_paciente():
    print("\nAgregar Paciente")
    nombre = input("Nombre del paciente: ")
    edad = input("Edad: ")
    especialidad = input("Especialidad requerida: ")

    paciente = (nombre, edad, especialidad)
    cola_pacientes.append(paciente)

    print(f"\n✔ Paciente {nombre} agregado al sistema.\n")


def atender_paciente():
    print("\n--- Atender Paciente ---")
    if len(cola_pacientes) == 0:
        print("No hay pacientes en espera.\n")
    else:
        paciente = cola_pacientes.pop(0)
        print(f"✔ Paciente atendido: {paciente[0]} - Especialidad: {paciente[2]}\n")


def mostrar_pacientes():
    print("\n--- Pacientes en Espera ---")
    if len(cola_pacientes) == 0:
        print("No hay pacientes en la cola.\n")
    else:
        for i, paciente in enumerate(cola_pacientes, start=1):
            print(f"{i}. Nombre: {paciente[0]}, Edad: {paciente[1]}, Especialidad: {paciente[2]}")
        print()


def menu():
    while True:
        print("===== SISTEMA DE TURNOS MÉDICOS =====")
        print("1. Agregar paciente")
        print("2. Atender paciente")
        print("3. Mostrar pacientes en espera")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_paciente()
        elif opcion == "2":
            atender_paciente()
        elif opcion == "3":
            mostrar_pacientes()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("❌ Opción incorrecta. Intente nuevamente.\n")


# Ejecutar menú
menu()
