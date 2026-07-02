# 🧠 Prompting con IA — Ejercicio Práctico: To-Do List en Python

> Aprendizaje orientado al uso correcto de la Inteligencia Artificial mediante prompts concretos, específicos y bien estructurados.

---

## 🌱 Introducción

Este es un ejercicio de nivel introductorio. No asume experiencia previa con inteligencia artificial, solo curiosidad y ganas de aprender.

Hoy en día cualquier persona puede pedirle a una IA que escriba código, redacte un texto o resuelva un problema. Pero hay una diferencia enorme entre obtener una respuesta mediocre y obtener exactamente lo que necesitas. Esa diferencia casi siempre está en cómo se formula la pregunta, es decir, en el **prompt**.

Un prompt es simplemente la instrucción que le das a la IA. Puede ser una frase corta o un bloque de texto detallado. Lo que este ejercicio busca demostrar es que **la precisión del prompt determina la calidad del resultado**. No es magia ni suerte: es una habilidad que se aprende y se practica.

Para hacerlo concreto, se tomó una tarea real — construir una pequeña aplicación en Python — y se diseñó una secuencia de prompts paso a paso, cada uno añadiendo una capa de información a la anterior. El código que ves en este repositorio no fue escrito a mano: fue generado por la IA siguiendo esas instrucciones.

Este ejercicio es el punto de partida. El primer paso para aprender a trabajar con IA de forma efectiva.

---

## 📌 Descripción del proyecto

Este ejercicio demuestra cómo diseñar una secuencia de prompts efectivos para guiar a una IA (en este caso, **Kiro CLI sobre AWS**) en la construcción de una aplicación real desde cero.

El resultado es una **aplicación de consola en Python** para gestionar una lista de tareas (*to-do list*), desarrollada íntegramente a partir de instrucciones precisas entregadas a la IA.

---

## 🎯 Objetivo de aprendizaje

Comprender que la calidad del output de una IA depende directamente de la calidad del input (el prompt). Este ejercicio enseña a:

- Definir el **rol** del modelo antes de hacer cualquier solicitud.
- Establecer el **contexto** del proyecto de forma clara y acotada.
- Describir la **tarea** con detalle suficiente para no dejar margen a la ambigüedad.
- Imponer **restricciones** que condicionan el resultado al estándar deseado.
- Especificar el **formato de salida** esperado.

---

## 🗂️ Estructura del proyecto

```
ejercicio1/
├── prompts.md     # Secuencia de prompts utilizados con la IA
├── to-do.py       # Código generado como resultado de los prompts
└── README.md      # Este archivo
```

---

## 🔗 Anatomía de los prompts — La técnica de 5 capas

Los prompts están organizados en cinco capas complementarias. Cada una cumple un rol específico y, en conjunto, producen un resultado preciso y reproducible.

| # | Capa | Propósito | Ejemplo aplicado |
|---|------|-----------|-----------------|
| 1 | **Rol** | Define quién "es" la IA para acotar su perspectiva | *Estudiante de primer semestre de programación* |
| 2 | **Contexto** | Sitúa el problema y el entorno de trabajo | *App de consola en Python para gestionar tareas* |
| 3 | **Tarea** | Describe qué debe hacerse con precisión quirúrgica | *6 opciones de menú detalladas con su comportamiento* |
| 4 | **Restricciones** | Fija los límites del código: estilo, librerías, estructura | *Sin POO, sin archivos, mínimo 5 funciones, validación de entradas* |
| 5 | **Formato de salida** | Indica exactamente cómo debe entregarse el resultado | *Archivo `to-do.py` ejecutable con `python to-do.py`* |

---

## 📋 Resumen de los prompts utilizados

### Prompt 1 — Rol
Se le indicó a la IA que adoptara la perspectiva de un estudiante de primer semestre con conocimiento limitado a variables, condicionales, ciclos y funciones simples.

**Por qué importa:** Acotar el rol evita que la IA use patrones avanzados (clases, decoradores, dependencias externas) que no corresponden al nivel del proyecto.

---

### Prompt 2 — Contexto
Se especificó que el proyecto es una aplicación de consola en Python para gestionar tareas, sin ambigüedad sobre el tipo de interfaz ni la plataforma.

**Por qué importa:** Sin contexto, la IA podría haber generado una app web, una API REST o un script de línea de comandos con argparse.

---

### Prompt 3 — Tarea
Se describieron las 6 opciones del menú con su comportamiento exacto: agregar, ver pendientes, marcar como completada, eliminar, ver completadas y salir.

**Por qué importa:** Cuanto más específica es la tarea, menos decisiones toma la IA por su cuenta y más predecible es el resultado.

---

### Prompt 4 — Restricciones
Se impusieron 7 restricciones técnicas: mínimo 5 funciones, sin librerías externas, sin archivos ni bases de datos, código legible con comentarios, validación de entradas, menú en bucle y sin POO.

**Por qué importa:** Las restricciones son el mecanismo de control de calidad del prompt. Sin ellas, la IA optimiza según sus propios criterios, no los del proyecto.

---

### Prompt 5 — Formato de salida
Se indicó que el código debe estar en un archivo llamado `to-do.py`, listo para ejecutarse con `python to-do.py`.

**Por qué importa:** Especificar el formato elimina pasos intermedios (copiar/pegar, renombrar archivos, adaptar estructura) y hace el resultado directamente utilizable.

---

## 🚀 Cómo ejecutar la aplicación

**Requisito:** Python 3.x instalado.

```bash
python to-do.py
```

La aplicación arranca en consola y muestra el menú principal:

```
=============================
     LISTA DE TAREAS
=============================
1. Agregar tarea
2. Ver tareas pendientes
3. Marcar tarea como completada
4. Eliminar tarea
5. Ver tareas completadas
6. Salir
=============================
Elige una opción (1-6):
```

---

## ✅ Funcionalidades implementadas

- [x] Agregar tareas con validación de entrada vacía
- [x] Listar tareas pendientes numeradas
- [x] Marcar una tarea como completada por índice
- [x] Eliminar cualquier tarea (pendiente o completada)
- [x] Listar tareas completadas
- [x] Validación de entradas inválidas en todas las opciones
- [x] Menú en bucle hasta que el usuario elija salir

---

## 💡 Lecciones clave sobre prompting efectivo

1. **Un prompt vago produce código vago.** Cuanto más difusa es la instrucción, más rellena la IA con sus propias suposiciones.

2. **El rol ancla el nivel de complejidad.** Decirle a la IA *qué perfil adoptar* es tan importante como decirle *qué hacer*.

3. **Las restricciones son especificaciones, no limitaciones.** Reducen el espacio de decisión de la IA y aumentan la predictibilidad del resultado.

4. **El formato de salida cierra el ciclo.** Sin él, la IA puede entregar código correcto pero en un formato que requiere trabajo adicional para usar.

5. **Los prompts se diseñan en capas.** Rol → Contexto → Tarea → Restricciones → Formato es una estructura reproducible para cualquier proyecto.

---

## 🛠️ Tecnologías utilizadas

- **Lenguaje:** Python 3.x
- **IA utilizada:** Kiro CLI (AWS)
- **Librerías:** solo librería estándar de Python (`input`, `print`, listas)
- **Interfaz:** consola / terminal

---

## 📚 Referencias y lecturas complementarias

- [Prompt Engineering Guide](https://www.promptingguide.ai/es) — guía de referencia sobre técnicas de prompting
- [OpenAI Best Practices for Prompt Engineering](https://platform.openai.com/docs/guides/prompt-engineering) — principios aplicables a cualquier modelo de lenguaje
- [Kiro IDE Documentation](https://kiro.dev) — entorno utilizado en este ejercicio

---

*Ejercicio desarrollado como parte del aprendizaje en el uso correcto y eficiente de herramientas de Inteligencia Artificial generativa.*
