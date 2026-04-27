# Editor de Notas

Un sencillo editor de notas creado con Python y Tkinter.

## Características

- Abrir y guardar archivos de texto
- Barra de estado que muestra línea y columna actual
- Indicador de modificaciones no guardadas (*) en el título
- Atajos de teclado:
  - Ctrl+O: Abrir archivo
  - Ctrl+S: Guardar archivo
  - Ctrl+Q: Salir
- Confirmación al salir o abrir otro archivo si hay cambios sin guardar
- Área de texto con deshazo y ajuste de palabra

## Requisitos

- Python 3.x
- Biblioteca Tkinter (generalmente incluida con Python)

## Uso

1. Ejecute el script:
   ```
   python notas.py
   ```

2. Use el menú o los atajos de teclado para abrir, guardar y salir.

## Notas

- El editor guarda archivos en formato de texto plano (.txt) por defecto.
- Al intentar cerrar o abrir otro archivo sin guardar, se le pedirá que guarde los cambios.