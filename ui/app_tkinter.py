import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:
    """
    Interfaz gráfica para el sistema de registro de visitantes.
    """

    def __init__(self, servicio):
        self.servicio = servicio

        self.root = tk.Tk()
        self.root.title("Registro de Visitantes")
        self.root.geometry("500x400")

        # Campos
        tk.Label(self.root, text="Cédula:").grid(row=0, column=0)
        self.entry_cedula = tk.Entry(self.root)
        self.entry_cedula.grid(row=0, column=1)

        tk.Label(self.root, text="Nombre:").grid(row=1, column=0)
        self.entry_nombre = tk.Entry(self.root)
        self.entry_nombre.grid(row=1, column=1)

        tk.Label(self.root, text="Motivo:").grid(row=2, column=0)
        self.entry_motivo = tk.Entry(self.root)
        self.entry_motivo.grid(row=2, column=1)

        # Botones
        tk.Button(self.root, text="Registrar", command=self.registrar).grid(row=3, column=0)
        tk.Button(self.root, text="Eliminar", command=self.eliminar).grid(row=3, column=1)
        tk.Button(self.root, text="Limpiar", command=self.limpiar_campos).grid(row=3, column=2)

        # Tabla
        self.tree = ttk.Treeview(self.root, columns=("cedula", "nombre", "motivo"), show="headings")
        self.tree.heading("cedula", text="Cédula")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("motivo", text="Motivo")
        self.tree.grid(row=4, column=0, columnspan=3)

        self.actualizar_tabla()

    def registrar(self):
        cedula = self.entry_cedula.get()
        nombre = self.entry_nombre.get()
        motivo = self.entry_motivo.get()

        if not cedula or not nombre or not motivo:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        if self.servicio.registrar_visitante(cedula, nombre, motivo):
            messagebox.showinfo("Éxito", "Visitante registrado")
            self.actualizar_tabla()
            self.limpiar_campos()
        else:
            messagebox.showerror("Error", "Cédula ya registrada")

    def eliminar(self):
        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Error", "Seleccione un visitante para eliminar")
            return

        cedula = str(self.tree.item(selected[0])["values"][0])

        if self.servicio.eliminar_visitante(cedula):
            messagebox.showinfo("Éxito", "Visitante eliminado")
            self.actualizar_tabla()
        else:
            messagebox.showerror("Error", "No se pudo eliminar")

    def limpiar_campos(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END)

    def actualizar_tabla(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for visitante in self.servicio.listar_visitantes():
            self.tree.insert("", tk.END, values=(
                visitante.cedula,
                visitante.nombre,
                visitante.motivo
            ))

    def correr(self):
        self.root.mainloop()