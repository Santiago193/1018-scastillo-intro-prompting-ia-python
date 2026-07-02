# Aplicación de lista de tareas (to-do list)
# Desarrollada con conceptos básicos de Python: variables, listas, funciones y ciclos.

tareas_pendientes = []
tareas_completadas = []


def agregar_tarea():
    """Solicita al usuario el nombre de una nueva tarea y la agrega a la lista de pendientes."""
    nombre = input("Ingresa el nombre de la tarea: ").strip()
    if nombre == "":
        print("Error: el nombre de la tarea no puede estar vacío.")
    else:
        tareas_pendientes.append(nombre)
        print(f"Tarea '{nombre}' agregada correctamente.")


def ver_pendientes():
    """Muestra todas las tareas que aún no han sido completadas."""
    if len(tareas_pendientes) == 0:
        print("No hay tareas pendientes.")
    else:
        print("\n--- Tareas pendientes ---")
        for i in range(len(tareas_pendientes)):
            print(f"  {i + 1}. {tareas_pendientes[i]}")
        print()


def marcar_completada():
    """Permite al usuario seleccionar una tarea pendiente por número y marcarla como completada."""
    if len(tareas_pendientes) == 0:
        print("No hay tareas pendientes para marcar.")
        return

    ver_pendientes()
    entrada = input("Ingresa el número de la tarea que deseas marcar como completada: ")

    if not entrada.isdigit():
        print("Error: debes ingresar un número válido.")
        return

    indice = int(entrada) - 1

    if indice < 0 or indice >= len(tareas_pendientes):
        print(f"Error: el número debe estar entre 1 y {len(tareas_pendientes)}.")
        return

    tarea = tareas_pendientes.pop(indice)
    tareas_completadas.append(tarea)
    print(f"Tarea '{tarea}' marcada como completada.")


def eliminar_tarea():
    """Permite al usuario borrar una tarea de la lista, ya sea pendiente o completada."""
    total = len(tareas_pendientes) + len(tareas_completadas)

    if total == 0:
        print("No hay tareas para eliminar.")
        return

    print("\n--- Todas las tareas ---")
    todas = []
    for tarea in tareas_pendientes:
        todas.append(("pendiente", tarea))
    for tarea in tareas_completadas:
        todas.append(("completada", tarea))

    for i in range(len(todas)):
        estado, nombre = todas[i]
        print(f"  {i + 1}. [{estado}] {nombre}")
    print()

    entrada = input("Ingresa el número de la tarea que deseas eliminar: ")

    if not entrada.isdigit():
        print("Error: debes ingresar un número válido.")
        return

    indice = int(entrada) - 1

    if indice < 0 or indice >= len(todas):
        print(f"Error: el número debe estar entre 1 y {len(todas)}.")
        return

    estado, nombre = todas[indice]
    if estado == "pendiente":
        tareas_pendientes.remove(nombre)
    else:
        tareas_completadas.remove(nombre)

    print(f"Tarea '{nombre}' eliminada correctamente.")


def ver_completadas():
    """Muestra únicamente las tareas que ya fueron finalizadas."""
    if len(tareas_completadas) == 0:
        print("No hay tareas completadas.")
    else:
        print("\n--- Tareas completadas ---")
        for i in range(len(tareas_completadas)):
            print(f"  {i + 1}. {tareas_completadas[i]}")
        print()


def mostrar_menu():
    """Muestra el menú principal de la aplicación."""
    print("\n=============================")
    print("     LISTA DE TAREAS")
    print("=============================")
    print("1. Agregar tarea")
    print("2. Ver tareas pendientes")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Ver tareas completadas")
    print("6. Salir")
    print("=============================")


# Bucle principal del programa
continuar = True
while continuar:
    mostrar_menu()
    opcion = input("Elige una opción (1-6): ").strip()

    if opcion == "1":
        agregar_tarea()
    elif opcion == "2":
        ver_pendientes()
    elif opcion == "3":
        marcar_completada()
    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        ver_completadas()
    elif opcion == "6":
        print("¡Hasta luego!")
        continuar = False
    else:
        print("Error: opción no válida. Por favor elige un número entre 1 y 6.")
