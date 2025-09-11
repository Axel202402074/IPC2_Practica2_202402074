import tkinter as tk
from tkinter import ttk, messagebox
from Paciente import Paciente
import Cola

class VentanaTurnos:
    def __init__(self, master, cola):
        self.master = master
        self.master.title("Sistema de Turnos Médicos")
        self.cola = cola

        # --- Entradas ---
        tk.Label(master, text="Nombre:").grid(row=0, column=0)
        self.entry_nombre = tk.Entry(master)
        self.entry_nombre.grid(row=0, column=1)

        tk.Label(master, text="Edad:").grid(row=1, column=0)
        self.entry_edad = tk.Entry(master)
        self.entry_edad.grid(row=1, column=1)

        tk.Label(master, text="Especialidad:").grid(row=2, column=0)
        self.combo_especialidad = ttk.Combobox(master, values=[
            "Medicina General", "Pediatría", "Ginecología", "Dermatología"
        ])
        self.combo_especialidad.grid(row=2, column=1)

        # --- Botones ---
        tk.Button(master, text="Registrar Turno", command=self.registrar_turno).grid(row=3, column=0)
        tk.Button(master, text="Atender Paciente", command=self.atender_paciente).grid(row=3, column=1)
        tk.Button(master, text="Ver Cola", command=self.mostrar_cola).grid(row=3, column=2)

        # --- Área para mostrar imagen de la cola ---
        self.label_imagen = tk.Label(master)
        self.label_imagen.grid(row=4, column=0, columnspan=3)

    def registrar_turno(self):
        nombre = self.entry_nombre.get()
        edad = self.entry_edad.get()
        especialidad = self.combo_especialidad.get()

        if not nombre or not edad or not especialidad:
            messagebox.showwarning("Error", "Complete todos los campos")
            return

        # Crear paciente con tiempo de atención según especialidad
        tiempos = {"Medicina General": 10, "Pediatría": 15, "Ginecología": 20, "Dermatología": 25}
        paciente = Paciente(nombre, int(edad), especialidad)
        self.cola.push(paciente)

        messagebox.showinfo("Turno Registrado", f"Paciente {nombre} agregado a la cola")
        self.actualizar_grafico()

    def atender_paciente(self):
        paciente = self.cola.pop()
        if paciente:
            messagebox.showinfo("Paciente Atendido", f"Se atendió a {paciente.nombre}")
        else:
            messagebox.showinfo("Cola Vacía", "No hay pacientes en espera")
        self.actualizar_grafico()

    def mostrar_cola(self):
        texto = self.cola.calcular_tiempo_total()
        messagebox.showinfo("Cola de Pacientes", texto)
        self.actualizar_grafico()

    def actualizar_grafico(self):
        archivo = Cola.graficar_cola(self.cola)
        self.imagen_tk = tk.PhotoImage(file=archivo)
        self.label_imagen.config(image=self.imagen_tk)