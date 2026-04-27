import tkinter as tk
from tkinter import filedialog, messagebox


class EditorNotas(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Editor de Notas")
        self.geometry("600x400")
        self.archivo_actual = None
        self.modificado = False

        # Crear área de texto
        self.text_area = tk.Text(self, wrap=tk.WORD, undo=True)
        self.text_area.pack(expand=True, fill=tk.BOTH)

        # Crear barra de estado
        self.status_bar = tk.Label(self, text="Ln 1, Col 0", anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Crear menú
        self.crear_menu()

        # Vincular eventos
        self.text_area.bind("<<Modified>>", self.on_text_modified)
        self.text_area.bind("<KeyRelease>", self.update_status_bar)
        self.text_area.bind("<ButtonRelease>", self.update_status_bar)

        # Atajos de teclado
        self.bind("<Control-o>", lambda e: self.abrir_archivo())
        self.bind("<Control-s>", lambda e: self.guardar_archivo())
        self.bind("<Control-q>", lambda e: self.quit())

        # Actualizar barra de estado inicialmente
        self.update_status_bar()

    def crear_menu(self):
        menubar = tk.Menu(self)

        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Abrir", command=self.abrir_archivo, accelerator="Ctrl+O")
        filemenu.add_command(label="Guardar", command=self.guardar_archivo, accelerator="Ctrl+S")
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.quit, accelerator="Ctrl+Q")

        menubar.add_cascade(label="Archivo", menu=filemenu)
        self.config(menu=menubar)

    def on_text_modified(self, event=None):
        self.modificado = self.text_area.edit_modified()
        self.text_area.edit_modified(False)  # Reset the modified flag
        self.update_title()

    def update_title(self):
        base = "Editor de Notas"
        if self.archivo_actual:
            base += f" - {self.archivo_actual}"
        if self.modificado:
            base += " *"
        self.title(base)

    def update_status_bar(self, event=None):
        # Obtener posición del cursor
        cursor_pos = self.text_area.index(tk.INSERT)
        line, column = cursor_pos.split('.')
        line = int(line)
        column = int(column) + 1  # Mostrar columna comenzando en 1
        self.status_bar.config(text=f"Ln {line}, Col {column}")

    def abrir_archivo(self):
        if self.modificado:
            if not messagebox.askyesno("Sin guardar", "¿Desea guardar los cambios antes de abrir otro archivo?"):
                return
            else:
                self.guardar_archivo()

        filepath = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )

        if not filepath:
            return

        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()

            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.text_area.edit_modified(False)  # Reset modified flag
            self.modificado = False
            self.archivo_actual = filepath
            self.update_title()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def guardar_archivo(self):
        if not self.archivo_actual:
            filepath = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
            )
            if not filepath:
                return
            self.archivo_actual = filepath

        try:
            contenido = self.text_area.get(1.0, tk.END)
            with open(self.archivo_actual, "w", encoding="utf-8") as file:
                file.write(contenido)
            self.text_area.edit_modified(False)
            self.modificado = False
            self.update_title()
            messagebox.showinfo("Éxito", "Archivo guardado correctamente")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

    def quit(self):
        if self.modificado:
            if messagebox.askyesno("Sin guardar", "¿Desea guardar los cambios antes de salir?"):
                self.guardar_archivo()
            else:
                super().quit()
        else:
            super().quit()


if __name__ == "__main__":
    app = EditorNotas()
    app.mainloop()