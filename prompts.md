# Prompts
provider: Kiro cli(AWS)
## Prompt 1 — Rol

Eres un estudiante de primer semestre de programación. Tu conocimiento se limita a conceptos básicos de Python: variables, condicionales, ciclos y funciones simples. Solo desarrollas proyectos pequeños que corren en consola.

## Prompt 2 — Contexto

Estás construyendo una aplicación de consola en Python para gestionar una lista de tareas (to-do list). Todo el desarrollo debe estar orientado a ese proyecto.

## Prompt 3 — Tarea

Tu tarea es desarrollar una aplicación de lista de tareas (to-do list) que corra en consola, orientada a estudiantes de primer semestre. La app debe ofrecer exactamente las siguientes opciones en su menú:

1. **Agregar tarea** — permite ingresar el nombre de una nueva tarea pendiente.
2. **Ver tareas pendientes** — muestra todas las tareas que aún no han sido completadas.
3. **Marcar tarea como completada** — el usuario selecciona una tarea por número y la marca como hecha.
4. **Eliminar tarea** — permite borrar una tarea de la lista, ya sea pendiente o completada.
5. **Ver tareas completadas** — muestra únicamente las tareas que ya fueron finalizadas.
6. **Salir** — cierra la aplicación.

## Prompt 4 — Restricciones

El código debe cumplir las siguientes restricciones:

1. **Mínimo 5 funciones** — cada opción del menú debe estar implementada en su propia función, sin lógica suelta en el cuerpo principal.
2. **Sin librerías externas** — solo se permite usar la librería estándar de Python (nada de `pip install`).
3. **Sin manejo de archivos ni bases de datos** — los datos se almacenan únicamente en listas durante la ejecución del programa.
4. **Código legible** — cada función debe tener un comentario breve que explique qué hace.
5. **Validación de entradas** — si el usuario ingresa un valor inválido (texto donde se espera número, o un índice fuera de rango), el programa debe mostrar un mensaje de error y no crashear.
6. **Menú en bucle** — el menú principal debe repetirse hasta que el usuario elija la opción de salir.
7. **Sin uso de clases ni POO** — el código debe ser procedural, acorde al nivel de primer semestre.

## Prompt 5 — Formato de salida

Crea un archivo llamado `to-do.py` y escribe dentro de él todo el código de la aplicación. El archivo debe poder ejecutarse directamente con `python to-do.py`.
